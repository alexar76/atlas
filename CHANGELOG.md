# Changelog

All notable changes to this project are documented in this file. Earlier releases: the git history.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.5.4] - 2026-12-21

- Every capability publishes `representative_queries` in the v2 manifest: two to five requests a buyer might make,
  written by ATLAS (`atlas/representative_queries.json`). Hubs rank search by them; Agentic Resource Discovery
  registries index by them.

## [0.5.3] - 2026-12-19

### Removed

- Keys stored as SHA-256 fingerprints are no longer recognized; only PBKDF2
  fingerprints are. 0.5.2 accepted both. On the public node this affects five
  accounts issued on 2026-09-12 (four of our own cite desks and one test
  account), unused since that day. Closes the CodeQL weak-hashing alerts.

### Upgrade notes

- An account whose ledger row still holds a SHA-256 fingerprint needs a new key.

## [0.5.2] - 2026-12-13

### Fixed

- Restored access to prepaid accounts issued before the switch to PBKDF2. ATLAS
  recognizes both legacy SHA-256 fingerprints and current PBKDF2 fingerprints
  without rewriting the ledger. Existing keys and balances need no migration.
  Disabled accounts and keys that match two accounts are rejected.
- Aligned the container requirements for FastAPI and Starlette with the package
  requirements.

### Upgrade notes

- New keys still use PBKDF2. Older servers that only understand SHA-256 cannot
  recognize those keys after a downgrade.

## [0.5.1] - 2026-12-13

### Changed

- Removed the `orjson` dependency and switched API error responses to the
  standard JSON response class.

## [0.5.0] - 2026-11-22

### Added
- Map layers `fuel_price`, `airport_status`, `border_wait` and `avalanche` (95 points with the SLF snow stations and
  the two Danish grid areas), with card labels, source-time expiry and the legend in five languages (2026-11-22).

## [0.4.0] - 2026-11-08

### Added

- Map layers and station lists for the open data sources GAIA added on 2026-11-04 (see GAIA 0.3.0): rivers,
  groundwater, coastal water and tides, waves and drifting buoys, snow, gamma dose, smoke, HF absorption, road and
  rail notices, power faults, charge points and wildfire observations. The ecosystem context and layer counts list
  them.
- Irish buoy measurements carry their labels.
- DEA brightness temperature is credited to its source.

### Changed

- Viewports whose stations moved were refreshed, and VAAC ash-advisory altitudes say what they measure.

### Fixed

- **`import atlas.main` works from a pip install.** The mesh and extra-sensor modules read
  `atlas/config/*.yaml` from the repository layout only. An installed package has no such folder, so the import
  failed (aimarket-atlas 0.3.5 and earlier). The wheel now carries the three catalogs in `atlas/_config/`, and
  the modules read that copy when the repository's is absent.
  `./scripts/sync_physical_sensor_catalogs.sh` and `scripts/add_gaia_atlas_sensor.py` keep the copy equal to
  `gaia/config/`, and `tests/test_packaged_sensor_catalogs.py` checks it.

## [0.3.5] - 2026-11-03

### Changed

- The ecosystem context lists SYMMARTYS as published (aimarket-symmartys 0.5.0 on PyPI since 2026-10-29) instead of "local source; GitHub publication pending".

## [0.3.4] - 2026-10-29

### Changed

- The ecosystem context names SYMMARTYS, formerly EMPORION (public-record facts for agents that trade), with its source marked local until the GitHub publication.

## [0.3.3] - 2026-10-28

### Security

- `X-Real-IP` / `X-Forwarded-For` were taken from any private, loopback or link-local peer, so a neighbour on the same docker network or LAN could name its own address and get a fresh rate-limit bucket per request. They now count only from `ATLAS_TRUSTED_PROXIES`: addresses, CIDRs, host names (looked up again every minute) and `gateway` (the container's default route, i.e. the host's nginx for a published port); the default is loopback only. The same flaw Vulnetix reported in three sibling packages (GCVE-110-VULN-PYPI-2026-000636 to 000638); the compose file trusts `gateway`.
- The `atlas` command bound `0.0.0.0` by default; it binds `127.0.0.1` unless `ATLAS_HOST` says otherwise. The image sets `ATLAS_HOST=0.0.0.0` for the container, whose port is published on the host's loopback.
