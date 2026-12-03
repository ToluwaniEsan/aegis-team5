# Operator Screen integration readiness — issue #59

This page records preparation against Team 5 `main` and [issue #59](https://github.com/ToluwaniEsan/aegis-team5/issues/59). **The Operator Screen is not yet connected to the real cross-team system.** Team 1's `Goodluck07/Project-AEGIS` repository returned 404 through the available Git and GitHub connector credentials, so its instructions, destination IDs, implementation and acceptance evidence could not be verified. A 404 does not establish whether the repository is private or absent.

## Current path and fallback

The production frontend uses the same-origin `/ws` via `SocketClient` unless built with `VITE_MOCK=1`; the mock feed is a separate data source. `UiServer` validates `UiCommand`, calls `CommandManager`, sends `CommandResult`, and emits snapshots. The Command Manager checks backend permissions and confirmations, publishes envelopes, and correlates acknowledgements by message ID and responder. Its lifecycle becomes COMPLETED only when all configured recipients complete; timeouts fail without automatically resending. Snapshots drive the screen's command tracker. E-STOP remains available without confirmation.

Today `Ground` starts `Team1Standin`, and mission assignment publishes `cmd.assign_mission` to the payload controller and `nav.assign` directly to Team 2. `run_all` starts the link stand-in and vehicle and ground processes. These are **stand-in paths**, not evidence that Team 1, Team 3 or Team 2 has received a real command. The existing production screen can be exercised with those stand-ins:

```sh
cd frontend && npm ci && npm run build
cd ../backend && python -m aegis.run_all
```

Open `http://localhost:8080`. Use the real `/ws` data source (do not set `VITE_MOCK=1` when building). This is a fallback demonstration only. `python -m aegis.run_all --single-process` is another stand-in fallback; D-27 requires Team 3 and Team 5 to remain in separate processes in the integrated system because both provide an `aegis` package.

## Destinations and trip estimates

Issue #59 reports AO HSV-2 coordinates: Base `(34.784800, -86.571344)`, Supply Point Alpha `(34.785295, -86.566203)`, and Supply Point Bravo `(34.783738, -86.565711)`. These coordinates and their canonical IDs have **not** been cross-checked against Team 1's current destination list. Do not replace `config/config.yaml` or reinterpret the historical FOB/Outpost fixture IDs until the two builders agree to the configuration values and Team 1's identifiers are verified; D-13 currently accepts those placeholders.

Using the existing navigation stand-in's great-circle calculation, Base → Alpha is approximately **473 m** and Base → Bravo **528 m**. With the existing stand-in settings (`speed_mps=8`, `time_scale=10`), continuous travel estimates are approximately **5.9 s** and **6.6 s**; the stand-in's `drain_pct_per_min=0.8`, scaled by 10, implies roughly **0.79** and **0.88 percentage points** of battery drain respectively. Actual tick timing and start/stop behavior affect the observed values. These are mathematical stand-in estimates, not measurements of real integrated vehicle motion, ETA, battery use or routes. No setting has been rescaled.

## Required integration decisions and validation

- [#54](https://github.com/ToluwaniEsan/aegis-team5/issues/54) reports that Teams 1 and 2 adopted the JSON Lines envelope, but still lists open cross-team decisions, including the proposed Team 5 → Team 3 → Team 1 → Team 2 mission path, Team 1 endpoint placement and E-STOP recipients. Zizwe's comment supports retaining direct delivery of the payload-controller commands; it is not an approved merged contract change. [#55](https://github.com/ToluwaniEsan/aegis-team5/issues/55) tracks the required contract change and freeze. Do not infer hold, resume or cancel mappings from similarly named existing commands.
- [#56](https://github.com/ToluwaniEsan/aegis-team5/issues/56) records missing integrated paths for fault acknowledgement, update and return-related payload-controller commands and requires E-STOP path confirmation. Vehicle-side message-ID deduplication was merged in #68; that does not establish the missing paths. Keep the vehicle safety checks and correlate each real recipient's acknowledgements before reporting completion.
- Obtain Team 1's accepted transport, endpoint placement, message types and canonical destinations; obtain both builders' configuration agreement. Preserve existing standalone fixtures and scenarios unless their semantics are explicitly migrated. Make contract edits only in the designated contract-change PR.
- Once approved dependencies and the actual integrated system are available, test real browser-to-ground-to-Team 3-to-Team 1-to-Team 2 traffic and the separate payload-controller path. Verify destination IDs and coordinates, command IDs and acknowledgements, refusal, timeout, disconnect, confirmations, E-STOP and no automatic resend. Capture real status snapshots and run evidence; do not treat mock fixtures or this stand-in fallback as integrated acceptance.

The added OI-001 tests use synthetic IDs to check the existing configurable-place plumbing. They are not Team 1 destinations, approved control mappings, or proof of real integration.
