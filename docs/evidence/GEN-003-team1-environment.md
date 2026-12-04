# GEN-003 run in Team 1's integration environment

Requirement: our software runs in Team 1's integration environment.

Run on 2026-12-03. Reviewed and accepted by Toluwani Esan on 2026-12-03.

| Item | Observed |
|---|---|
| Environment | Team 1's integration repository, Goodluck07/Project-AEGIS, `main` at `ebb40cd` |
| Team 5 code in that build | `team5/` snapshot of this repository at `0f8610f` (imported Dec 1) |
| Setup | Team 1's README: `pip install ./team5/backend`, Team 3 requirements, `AEGIS_CONFIG=$PWD/team5/config/config.yaml` |
| Machine | Linux, Python 3.13 |

## Tests run (Team 1's own commands)

| Test | Result |
|---|---|
| Team 5 integration tests (`test_*team5*.py`): delivery reaches Team 1, E-STOP command path, radio delivery (4 tests) | 4 / 4 pass |
| `test_iron_hawk_actual_payload.py`: IRON HAWK with the actual Teams 1, 2, 4 and 5 | pass |
| `test_iron_hawk_team3_live.py`: full five-team IRON HAWK over Team 3's real radios (404.9 s) | pass |

During the live run Team 3's link went RECOVERING → NORMAL → DEGRADED → LOST → RECOVERING → NORMAL, and all 18 critical Team 1 frames were delivered in order. See the [run excerpt](GEN-003-run-excerpt.txt).

## Limits

- The integration build carries our Dec 1 snapshot (`0f8610f`), not later merges (#68 to #71).
- The run used Team 1's repository and instructions on a Linux machine, not a Team 1 computer.
- Team 1 labels the build a development assembly, not a five-team approved deployment.
