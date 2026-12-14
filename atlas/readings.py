"""Per-station reading cache with TTL + single-flight locks."""

from __future__ import annotations

import asyncio
import logging
import time
from collections.abc import Awaitable, Callable
from typing import Any

from .config import Settings
from .stations import STATION_CATALOG

log = logging.getLogger("atlas.readings")

FetchFn = Callable[[str], Awaitable[dict[str, Any]]]


class ReadingStore:
    """Shared reading cache: one GAIA fetch per device under concurrency."""

    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.entries: dict[str, dict[str, Any]] = {}
        self._locks: dict[str, asyncio.Lock] = {}
        self.rev: int = 0
        # Fetches that outran a caller's deadline keep running and land in the
        # cache; we hold references so the loop cannot garbage-collect them
        # mid-flight. Discarded on completion — this never grows unbounded.
        self._detached: set[asyncio.Task[Any]] = set()

    @property
    def in_flight(self) -> int:
        """Fetches still running after their caller gave up waiting."""
        return len(self._detached)

    def lock_for(self, device_id: str) -> asyncio.Lock:
        lock = self._locks.get(device_id)
        if lock is None:
            lock = asyncio.Lock()
            self._locks[device_id] = lock
        return lock

    def age(self, device_id: str) -> float | None:
        """Age of the last reading, never the age of a failed attempt."""
        fetched = self.entries.get(device_id, {}).get("fetched_at")
        return None if fetched is None else time.monotonic() - fetched

    def attempt_age(self, device_id: str) -> float | None:
        """Local cooldown starts at the attempt, even for an old relay cache."""
        attempted = self.entries.get(device_id, {}).get("attempted_at")
        return self.age(device_id) if attempted is None else time.monotonic() - attempted

    def age_ms(self, device_id: str) -> int:
        age = self.age(device_id)
        return -1 if age is None else int(age * 1000)

    def _record_miss(self, device_id: str) -> None:
        prev = self.entries.get(device_id, {})
        station = self.get_station(device_id)
        if station is not None:
            station["stale"] = True
        self.entries[device_id] = {
            "station": station,
            "fetched_at": prev.get("fetched_at"),
            "attempted_at": time.monotonic(),
        }
        self.rev += 1

    def get_station(self, device_id: str) -> dict[str, Any] | None:
        entry = self.entries.get(device_id)
        station = entry.get("station") if entry else None
        return dict(station) if isinstance(station, dict) else None

    @staticmethod
    def _usable(station: dict[str, Any] | None) -> bool:
        """True when the pin has a reading or a non-empty cluster to paint."""
        if not isinstance(station, dict):
            return False
        values = station.get("values")
        if isinstance(values, dict) and values:
            return True
        hotspots = station.get("hotspots")
        return isinstance(hotspots, list) and bool(hotspots)

    def put(self, device_id: str, station: dict[str, Any]) -> None:
        prev = self.entries.get(device_id, {}).get("station")
        merged = dict(station)
        # Authoritative empty cluster (hotspots=[]) clears a season — keep that.
        # A transport miss / timeout fabricates an empty parent with no hotspots
        # key; that must not blank a pin that was already on the map (Surigae
        # vanished from ATLAS while GAIA still answered in <1s).
        authoritative_empty_cluster = (
            "hotspots" in station
            and isinstance(station.get("hotspots"), list)
            and not station["hotspots"]
        )
        if (
            isinstance(prev, dict)
            and self._usable(prev)
            and not self._usable(merged)
            and not authoritative_empty_cluster
        ):
            self._record_miss(device_id)
            return
        # Count-only / failed densify must not wipe a good viewport cluster.
        if (
            isinstance(prev, dict)
            and "hotspots" not in station
            and isinstance(prev.get("hotspots"), list)
            and prev["hotspots"]
        ):
            merged["hotspots"] = prev["hotspots"]
            merged["hotspot_count"] = prev.get("hotspot_count", len(prev["hotspots"]))
        # A transient upstream failure returns an empty parent pin.  Keep the
        # last known aggregate count so the sidebar can label it as stale
        # instead of fabricating a catalog-row count of 1.
        authoritative_count = any(
            key in station
            for key in ("hotspots", "hotspot_count", "hotspot_matched", "inventory_total")
        )
        if isinstance(prev, dict) and not authoritative_count:
            for key in ("hotspot_count", "hotspot_matched", "inventory_total", "inventory_complete"):
                if key in prev:
                    merged[key] = prev[key]
        now = time.monotonic()
        entry = {"station": merged, "fetched_at": now}
        if "cache_age_s" in merged:
            entry["attempted_at"] = now
            if merged["cache_age_s"] is not None:
                entry["fetched_at"] = now - merged["cache_age_s"]
            elif merged.get("stale"):
                entry["fetched_at"] = self.entries.get(device_id, {}).get("fetched_at")
        self.entries[device_id] = entry
        self.rev += 1

    async def ensure(
        self,
        device_ids: list[str],
        *,
        fetch: FetchFn,
        force: bool = False,
        ttl: float | None = None,
        deadline_s: float | None = None,
    ) -> list[dict[str, Any]]:
        """Cached readings for ``device_ids``.

        With ``deadline_s`` this returns whatever is ready when the budget runs
        out instead of waiting for the slowest upstream. Stragglers are NOT
        cancelled — they keep their single-flight lock, finish in the
        background, and land in the cache for the next caller. One cold Argo
        directory therefore costs the next poll, not this user's viewport.
        """
        ttl = self.settings.reading_ttl_s if ttl is None else ttl
        out: list[dict[str, Any]] = []

        async def one(device_id: str) -> dict[str, Any] | None:
            if device_id not in STATION_CATALOG:
                return None
            # A pin may set its own floor (min_ttl_s): an expensive read whose upstream
            # changes slowly (Sentinel-2) is not repeated even by a forced refresh.
            floor = float(STATION_CATALOG[device_id].get("min_ttl_s") or 0.0)
            ceiling = STATION_CATALOG[device_id].get("max_ttl_s")
            reuse_ttl = min(ttl, float(ceiling)) if ceiling is not None else ttl
            age = self.attempt_age(device_id)
            if age is not None and ((not force and age < reuse_ttl) or age < floor):
                return self.get_station(device_id)

            async with self.lock_for(device_id):
                age = self.attempt_age(device_id)
                if age is not None and ((not force and age < reuse_ttl) or age < floor):
                    return self.get_station(device_id)
                try:
                    station = await fetch(device_id)
                except Exception:
                    log.debug("read %s failed", device_id, exc_info=True)
                    # The failure is cached for the TTL too — the last good pin
                    # (marked stale) or no pin at all, never a fabricated empty one.
                    # Not caching it meant every viewport re-asked an upstream that
                    # had just failed, straight into the one GAIA pacer queue that
                    # interactive reads share.
                    self._record_miss(device_id)
                    return self.get_station(device_id)
                self.put(device_id, station)
                cached = self.get_station(device_id)
                return dict(cached) if isinstance(cached, dict) else dict(station)

        if not deadline_s or deadline_s <= 0:
            results = await asyncio.gather(*[one(did) for did in device_ids])
            for item in results:
                if isinstance(item, dict):
                    out.append(item)
            return out

        tasks = {
            asyncio.ensure_future(one(did)): did for did in device_ids
        }
        if not tasks:
            return out
        done, pending = await asyncio.wait(tasks, timeout=deadline_s)
        for task in done:
            try:
                item = task.result()
            except Exception:
                log.debug("read %s failed", tasks[task], exc_info=True)
                item = self.get_station(tasks[task])
            if isinstance(item, dict):
                out.append(item)
        max_detached = max(0, int(getattr(self.settings, "max_detached_reads", 8)))
        # Preserve request order so reads already using the upstream slots
        # take precedence over tasks still queued for the semaphore.
        for task in tasks:
            if task not in pending:
                continue
            # Detach, do not cancel: the work is already paid for upstream and
            # the cache entry it writes is what makes the next request fast.
            #
            # But only up to a cap. GaiaClient paces every request start through
            # one FIFO lock at gaia_requests_per_minute, so detached work sits in
            # the SAME queue as interactive traffic. Unbounded detaching moved the
            # stall out of the response and into the pacer: a viewport answered in
            # 6s and the next one took 199s behind 42 queued strays. Past the cap,
            # cancel and let the fleet poll warm it at its own pace.
            if len(self._detached) < max_detached:
                self._detached.add(task)
                task.add_done_callback(self._detached.discard)
            else:
                task.cancel()
            stale = self.get_station(tasks[task])
            if isinstance(stale, dict):
                # Serve the previous value rather than dropping the pin off the
                # map while its refresh is still in flight.
                stale["stale"] = True
                # Fleet snapshots read the cache directly after this deadline.
                # Leave the attempt clock alone until the fetch really ends.
                if not force:
                    self.entries[tasks[task]]["station"] = dict(stale)
                    self.rev += 1
                out.append(stale)
        if pending:
            log.info(
                "viewport budget %.1fs: served %d, %d still fetching (%s)",
                deadline_s, len(done), len(pending),
                ", ".join(sorted(tasks[t] for t in pending)[:6]),
            )
        return out
