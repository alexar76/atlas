"""Public-edge guards: cache-bypass budget, operator token, AI budget.

ATLAS is unauthenticated on purpose, but ``force`` / ``fresh`` / ``/refresh``
bypass the reading cache (N GAIA invokes per call) and ``/api/ai/ask`` spends
provider tokens, so those paths get their own tight per-IP budgets.
"""

from __future__ import annotations

import pytest

import atlas.main as main_mod
from atlas.config import Settings
from atlas.main import RateLimiter


@pytest.mark.asyncio
async def test_normal_and_guard_responses_work_without_orjson(client, monkeypatch):
    # A developer's FastAPI extras may provide an encoder absent from the image.
    monkeypatch.setattr("fastapi.responses.orjson", None, raising=False)
    monkeypatch.setattr(main_mod, "limiter", RateLimiter(1))

    health = await client.get("/health")
    assert health.status_code == 200 and health.json()["service"] == "atlas"
    refused = await client.get("/api/v1/watchboxes")
    assert refused.status_code == 401 and refused.json()["detail"]
    assert refused.headers["www-authenticate"] == 'X-Atlas-Token realm="atlas"'
    limited = await client.get("/api/v1/watchboxes")
    assert limited.status_code == 429
    assert limited.json() == {"ok": False, "error": "rate_limited"}


@pytest.mark.asyncio
async def test_force_viewport_is_budgeted(client, monkeypatch):
    monkeypatch.setattr(main_mod, "force_limiter", RateLimiter(2))
    body = {"west": 12.0, "south": 52.0, "east": 14.0, "north": 53.0, "force": True}

    first = await client.post("/api/v1/viewport", json=body)
    second = await client.post("/api/v1/viewport", json=body)
    third = await client.post("/api/v1/viewport", json=body)

    assert first.status_code == 200
    assert second.status_code == 200
    assert third.status_code == 429
    assert "budget" in third.json()["detail"]


@pytest.mark.asyncio
async def test_unforced_viewport_is_not_budgeted(client, monkeypatch):
    monkeypatch.setattr(main_mod, "force_limiter", RateLimiter(1))
    body = {"west": 12.0, "south": 52.0, "east": 14.0, "north": 53.0}
    for _ in range(3):
        r = await client.post("/api/v1/viewport", json=body)
        assert r.status_code == 200


@pytest.mark.asyncio
async def test_fresh_station_is_budgeted(client, monkeypatch):
    monkeypatch.setattr(main_mod, "force_limiter", RateLimiter(1))
    ok = await client.get("/api/v1/stations/om-wx-01?fresh=1")
    blocked = await client.get("/api/v1/stations/om-wx-01?fresh=1")
    assert ok.status_code == 200
    assert blocked.status_code == 429


@pytest.mark.asyncio
async def test_full_refresh_is_operator_only_not_merely_budgeted(client, monkeypatch):
    """One call re-reads the whole catalog through GAIA's pacer, so a per-IP
    budget would still let an anonymous caller queue minutes of upstream work in
    front of every interactive viewport."""
    monkeypatch.setattr(main_mod, "force_limiter", RateLimiter(50))
    monkeypatch.setattr(main_mod, "settings", Settings(operator_token="s3cret"))

    anonymous = await client.post("/api/v1/refresh")
    assert anonymous.status_code == 401
    assert "operator token" in anonymous.json()["detail"]

    wrong = await client.post("/api/v1/refresh", headers={"X-ATLAS-Token": "nope"})
    assert wrong.status_code == 401


@pytest.mark.asyncio
async def test_full_refresh_fails_closed_with_no_token_configured(client, monkeypatch):
    monkeypatch.setattr(main_mod, "force_limiter", RateLimiter(50))
    monkeypatch.setattr(main_mod, "settings", Settings(operator_token=""))
    blocked = await client.post("/api/v1/refresh", headers={"X-ATLAS-Token": "anything"})
    assert blocked.status_code == 401


@pytest.mark.asyncio
async def test_cached_station_read_is_free(client, monkeypatch):
    monkeypatch.setattr(main_mod, "force_limiter", RateLimiter(1))
    for _ in range(3):
        r = await client.get("/api/v1/stations/om-wx-01")
        assert r.status_code == 200


@pytest.mark.asyncio
async def test_operator_token_skips_the_budget(client, monkeypatch):
    monkeypatch.setattr(main_mod, "force_limiter", RateLimiter(1))
    monkeypatch.setattr(main_mod, "settings", Settings(operator_token="s3cret"))
    body = {"west": 12.0, "south": 52.0, "east": 14.0, "north": 53.0, "force": True}
    for _ in range(3):
        r = await client.post(
            "/api/v1/viewport", json=body, headers={"X-ATLAS-Token": "s3cret"}
        )
        assert r.status_code == 200
    # A wrong token is simply not an operator: it falls back to the per-IP
    # budget instead of being trusted. The operator's three calls never touched
    # that budget, so the first anonymous force still gets its single allowance.
    wrong = await client.post("/api/v1/viewport", json=body, headers={"X-ATLAS-Token": "nope"})
    again = await client.post("/api/v1/viewport", json=body, headers={"X-ATLAS-Token": "nope"})
    assert wrong.status_code == 200
    assert again.status_code == 429

    # …and the operator path itself still opens the refresh route.
    ok = await client.post("/api/v1/refresh", headers={"X-ATLAS-Token": "s3cret"})
    assert ok.status_code == 200


@pytest.mark.asyncio
async def test_ai_ask_has_its_own_budget(client, monkeypatch):
    monkeypatch.setattr(main_mod, "ai_limiter", RateLimiter(1))
    first = await client.post("/api/ai/ask", json={"question": "temperature in Berlin?"})
    second = await client.post("/api/ai/ask", json={"question": "temperature in Berlin?"})
    assert first.status_code == 200
    assert second.status_code == 429
    assert second.json()["scope"] == "ai"


@pytest.mark.asyncio
async def test_ai_providers_get_is_not_ai_budgeted(client, monkeypatch):
    monkeypatch.setattr(main_mod, "ai_limiter", RateLimiter(1))
    for _ in range(3):
        r = await client.get("/api/ai/providers")
        assert r.status_code == 200


@pytest.mark.asyncio
async def test_version_header_tracks_package_version(client):
    from atlas import __version__

    r = await client.get("/api/v1/snapshot")
    assert r.headers["X-ATLAS-Version"] == __version__


@pytest.mark.asyncio
async def test_monitor_payload_ranks_and_caps_stations(client, monkeypatch):
    monkeypatch.setattr(main_mod.aggregator.settings, "monitor_station_limit", 5)
    r = await client.get("/api/v1/monitor")
    body = r.json()
    assert r.status_code == 200
    assert body["station_count"] > 5  # 50+ station fleet
    assert body["stations_shown"] == 5
    assert len(body["stations"]) == 5
    # Stations with a reading come first — never a dict-order slice.
    assert all(s["has_reading"] for s in body["stations"])


# ── review follow-ups ────────────────────────────────────────────────────────


@pytest.mark.asyncio
async def test_budget_cannot_be_reset_by_spoofing_x_forwarded_for(client, monkeypatch):
    """Only the hop nginx appends (rightmost) may key a budget.

    nginx sends ``$proxy_add_x_forwarded_for``: whatever the caller sent, plus the
    real peer. Reading the leftmost entry let a client rotate a fake IP per
    request and walk straight through the AI / cache-bypass caps.
    """
    monkeypatch.setattr(main_mod, "force_limiter", RateLimiter(1))
    body = {"west": 12.0, "south": 52.0, "east": 14.0, "north": 53.0, "force": True}
    first = await client.post(
        "/api/v1/viewport", json=body, headers={"X-Forwarded-For": "1.2.3.4, 203.0.113.9"}
    )
    spoofed = await client.post(
        "/api/v1/viewport", json=body, headers={"X-Forwarded-For": "5.6.7.8, 203.0.113.9"}
    )
    assert first.status_code == 200
    assert spoofed.status_code == 429


def test_client_ip_reads_the_trusted_hop():
    from starlette.datastructures import Headers

    def _req(headers, peer="127.0.0.1"):
        return type(
            "R",
            (),
            {"headers": Headers(headers), "client": type("C", (), {"host": peer})()},
        )()

    # Behind our own nginx (loopback peer): X-Real-IP wins, else the last XFF hop.
    assert main_mod._client_ip(_req({"x-real-ip": "203.0.113.9"})) == "203.0.113.9"
    assert (
        main_mod._client_ip(_req({"x-forwarded-for": "1.2.3.4, 203.0.113.9"}))
        == "203.0.113.9"
    )
    assert main_mod._client_ip(_req({})) == "127.0.0.1"

    # Exposed directly (public peer — note ipaddress treats TEST-NET ranges as
    # private, so this uses a really public address): proxy headers are
    # attacker-controlled and must be ignored entirely.
    assert (
        main_mod._client_ip(
            _req({"x-real-ip": "10.0.0.1", "x-forwarded-for": "10.0.0.2"}, peer="8.8.8.8")
        )
        == "8.8.8.8"
    )


def test_operator_token_survives_a_non_ascii_header():
    """compare_digest() raises TypeError on non-ASCII str → would be a 500.

    Latin-1 is the wire encoding Starlette decodes headers with, so "pärol" is a
    value a real client can actually send.
    """
    from starlette.datastructures import Headers

    class _Req:
        def __init__(self, token):
            self.headers = Headers({"x-atlas-token": token})
            self.client = type("C", (), {"host": "10.0.0.1"})()

    original = main_mod.settings
    try:
        main_mod.settings = Settings(operator_token="s3cret")
        assert main_mod._operator_ok(_Req("pärol")) is False
        assert main_mod._operator_ok(_Req("s3cret")) is True
    finally:
        main_mod.settings = original


@pytest.mark.asyncio
async def test_ai_ask_has_a_global_hourly_budget_that_new_addresses_do_not_reset(client, monkeypatch):
    """A per-address limit is not a budget: a /64 or a proxy pool has as many addresses
    as the caller wants, and every answer is paid on the operator's provider key."""
    from collections import deque

    monkeypatch.setattr(main_mod, "ai_limiter", RateLimiter(1000))
    monkeypatch.setattr(main_mod, "_AI_MAX_PER_HOUR", 2, raising=False)
    monkeypatch.setattr(main_mod, "_ai_hour", deque(), raising=False)
    codes = []
    for i in range(3):
        r = await client.post("/api/ai/ask", json={"question": "temperature in Berlin?"},
                              headers={"X-Real-IP": f"198.51.100.{i + 1}",
                                       "X-Forwarded-For": f"198.51.100.{i + 1}"})
        codes.append(r.status_code)
    assert codes == [200, 200, 429]


def test_ipv6_ai_callers_share_one_bucket_per_64():
    key = getattr(main_mod, "_ai_rate_key", lambda ip: ip)
    assert key("2001:db8:1:2::1") == key("2001:db8:1:2:ffff::9")
    assert key("2001:db8:1:2::1") != key("2001:db8:1:3::1")
    assert key("203.0.113.7") == "203.0.113.7"


def test_trusted_proxies_are_loopback_unless_named(monkeypatch, tmp_path):
    # the class of Vulnetix GCVE-110-VULN-PYPI-2026-000636: X-Real-IP / X-Forwarded-For were taken from any
    # private peer, so a neighbour on the same docker network or LAN named its own address.
    import ipaddress
    import sys
    import atlas.main as trust

    monkeypatch.delenv("ATLAS_TRUSTED_PROXIES", raising=False)
    assert trust._peer_is_trusted_proxy("127.0.0.1") and trust._peer_is_trusted_proxy("::1")
    for neighbour in ("172.18.0.7", "10.0.0.5", "192.168.1.20", "fe80::1", "not-an-address", ""):
        assert not trust._peer_is_trusted_proxy(neighbour), neighbour
    monkeypatch.setenv("ATLAS_TRUSTED_PROXIES", "10.1.0.0/16, 172.18.0.9")
    assert trust._peer_is_trusted_proxy("10.1.2.3") and trust._peer_is_trusted_proxy("172.18.0.9")
    assert not trust._peer_is_trusted_proxy("127.0.0.1")  # the list replaces the default
    route = tmp_path / "route"
    gateway_hex = "010012AC" if sys.byteorder == "little" else "AC120001"  # 172.18.0.1
    route.write_text("Iface\tDestination\tGateway\tFlags\n"
                     "eth0\t00000000\t" + gateway_hex + "\t0003\n")
    monkeypatch.setattr(trust, "_PROC_NET_ROUTE", str(route))
    monkeypatch.setenv("ATLAS_TRUSTED_PROXIES", "gateway")
    assert trust._peer_is_trusted_proxy("172.18.0.1") and not trust._peer_is_trusted_proxy("172.18.0.2")
    named = {"frontend": (ipaddress.ip_address("172.18.0.5"),)}
    monkeypatch.setattr(trust, "_proxy_name_addresses", lambda name: named.get(name, ()))
    monkeypatch.setenv("ATLAS_TRUSTED_PROXIES", "127.0.0.1, frontend")
    assert trust._peer_is_trusted_proxy("172.18.0.5") and not trust._peer_is_trusted_proxy("172.18.0.6")


def test_the_cli_binds_loopback_by_default(monkeypatch):
    import uvicorn

    from atlas import serve

    seen = {}
    monkeypatch.setattr(uvicorn, "run", lambda app, **kw: seen.update(kw))
    monkeypatch.delenv("ATLAS_HOST", raising=False)
    serve.main([])
    assert seen["host"] == "127.0.0.1"
    monkeypatch.setenv("ATLAS_HOST", "0.0.0.0")
    serve.main([])
    assert seen["host"] == "0.0.0.0"


@pytest.mark.asyncio
async def test_only_an_anonymous_read_is_marked_for_shared_caches(client):
    """Audit 2026-12-02: every successful /api/ answer was `Cache-Control: public` with no Vary by token."""
    body = {"west": 12.0, "south": 52.0, "east": 14.0, "north": 53.0}
    wrote = await client.post("/api/v1/viewport", json=body)
    assert wrote.status_code == 200 and wrote.headers["Cache-Control"] == "private, no-store"

    path = "/api/v1/monitor"
    anonymous = await client.get(path)
    if anonymous.status_code != 200:
        pytest.skip("no plain read to test with")
    assert anonymous.headers["Cache-Control"].startswith("public")
    assert {"authorization", "x-atlas-token"} <= {v.strip().lower() for v in anonymous.headers["Vary"].split(",")}
    for headers, params in (({"Authorization": "Bearer t"}, {}), ({"X-Atlas-Token": "t"}, {}),
                            ({"X-Atlas-Watchbox-Token": "t"}, {}), ({}, {"token": "t"})):
        r = await client.get(path, headers=headers, params=params)
        assert r.status_code == 200 and r.headers["Cache-Control"] == "private, no-store", (headers, params)
