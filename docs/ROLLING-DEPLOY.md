# Rolling ATLAS on the production web host

The live service has one writable Docker volume and one canonical port (9330).
A cold restart can return a successful HTTP health response before the first
fleet poll completes. Use the staged handoff for a live update.

## Prepare a single-use release

1. Compare the entire running source and installed package with the intended
   main commit. Build the image, verify its wheel, run the tests and smoke it
   offline without production credentials or mounts.
2. Stage a private, root-owned directory (0700) under /root/atlas-handoff-RELEASE.
   Use the previous host release kit as the template for the release-specific
   plan, checks and switch script. Refresh every digest and full container ID.
   Keep the templates with site-specific data and the backups on the host.
   Never reuse a previous release's completion markers.
3. Record the incumbent ID, image, Compose hash, nginx site digest, settings,
   volume, signing identities, capabilities and station inventory. Verify the
   SQLite backups and the stopped rollback copy without Compose labels.
   Confirm no outstanding credit holds or stream subscribers.
4. Stage two containers from the same tested image with identical settings,
   data volume and signing key. Only the final candidate has Compose labels.
   Bind the temporary listener to 127.0.0.1:19330 with no restart policy or
   shared DNS aliases. The final candidate binds 127.0.0.1:9330. Check the
   actual file hashes and settings on both before starting either.

## Install request routing once

Use the ATLAS site template in deploy/nginx. Preserve host-specific includes.
Back up the active site, test the candidate with nginx -t, reload once and
verify the primary route. A reload can close idle persistent connections.
Subsequent handoffs use the two configured upstream groups and do not reload
nginx. Check the real site digest against the reviewed template plus includes.
The host selector /run/nginx-pq/atlas-handoff.bridge appears inside nginx-pq
as /run/atlas-handoff.bridge. The driver checks that the two directories have
the same device and inode before starting the standby. Keep the host directory
root-owned and non-writable to other users. A selector left by
another invocation blocks a new handoff.

## Transfer

Put the reviewed atlas_handoff.py and gaia_handoff.py beside switch.py.
Run the probe from the kit directory and record its JSON lines separately.
Start a second HTTPS probe outside the host. Run the following as root.

```sh
bash scripts/deploy_atlas.sh --handoff /root/atlas-handoff-RELEASE
```

The kit's switch.py verifies its inputs and calls
`atlas_handoff.promote(old, bridge, new, directory, site, expected, stations)`.
Use full IDs, the host path of the data volume, the resolved nginx site,
its verified original bytes and the incumbent count. Only the first migration
from a release without a directory lock uses `legacy=True`.

For a rolling restart with the same verified image and a stopped bridge,
pass the same ID as old and new and set `restart=True`. The driver records
`warm_s`, `route_s` and `drain_and_activate_s` for each step. Pin the driver
digest in the kit. Do not copy timing field names or the site digest from an
older reload-based kit.

Each standby warms while its predecessor continues serving. A successful
/ready, matching map inventory and populated GNSS and USDM clusters are
required. After each routing change, the exact standby marker must be
visible over TLS before stopping the predecessor. Read-only map traffic can use the standby
immediately. Requests requiring the writer wait for the volume lock. Existing
event streams can reconnect on shutdown. Only the owner runs background
delivery, sampling and credit cleanup.

## Verify and recover

Confirm both transfers, the byte-identical nginx site, one active volume
owner, the final Compose pin, signatures, database integrity, fresh polls and
both probe logs. Check nginx errors for the whole interval. Retire only the
approved stopped original after verifying its rollback copy again.

If warmup fails, keep serving the last healthy source. A failed second hop
can leave the bridge serving on 19330 with automatic restart disabled. Check
the actual route, listener, lock and readiness before recovery. Keep the
bridge running until a verified primary can take over. Do not run Compose
against overlapping containers or blindly replay a partially used kit.
