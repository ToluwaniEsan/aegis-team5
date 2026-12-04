# Integration status

Status as of 2026-11-21, based on the repository's draft [interface sheet](team5-interface-sheet.md) and [integration procedure](06-integration-and-test.md#1-integrating-with-the-other-teams). “Not recorded” means this repository does not establish the result; it is not a statement about conversations outside it. The local tests below exercise stand-ins, not the other teams' software.

| Team | Interface agreed in writing | Real adapter tested | Run together | Current implementation and next dependency |
|---|---|---|---|---|
| 1 — Integration | Not recorded; I9 is assumed and the format of `t1.system_mode` is unknown. | Not recorded; no real Team 1 adapter is present. | Not recorded; Team 1's environment is not specified. | [Team 1 stand-in](../backend/aegis/standins/team1.py), exercised by [stand-in tests](../backend/tests/test_team1.py). Obtain Team 1's transport, message formats and environment; first run our processes there with stand-ins (GEN-003), then adapt and test against recorded real messages. |
| 2 — Navigation | Not recorded; I4–I6 are assumed and `payload.interlock` is proposed. | Not recorded; no real Team 2 adapter is present. | Not recorded. | [Navigation stand-in](../backend/aegis/standins/nav.py), exercised by [stand-in tests](../backend/tests/test_nav_standin.py). Obtain agreement on the interlock, navigation messages, acknowledgement and E-STOP restart. Under [D-19](decisions.md), detour-passed clearing remains open until an agreed signal and both builders approve the contract change. |
| 3 — Communications | Not recorded; I8 is assumed. | Not recorded; no real Team 3 adapter is present. | Not recorded. | [Link stand-in](../backend/aegis/standins/link.py), exercised by [stand-in tests](../backend/tests/test_link_standin.py). Obtain link-health, priority, loss thresholds and relay details; then test recorded messages and the real relay. |
| 4 — Power and Mobility | Not recorded; I5 and I7 are assumed. | Not recorded; no real Team 4 adapter is present. | Not recorded. | [Power stand-in](../backend/aegis/standins/power.py), exercised by [stand-in tests](../backend/tests/test_power_standin.py). Confirm power status, E-STOP behavior and payload mass and energy assumptions; then test real messages. |

For each team, retain the written agreement, sample-message and adapter-test evidence, and the live IRON HAWK report as described in the integration procedure. A stand-in run does not establish a real-team integration result. The [risk register](risk-register.md) tracks the associated open risks.

For the current Operator Screen path, proposed site coordinates, stand-in estimates and issue #59 blockers, see [Operator Screen integration readiness](operator-screen-integration.md).

For the current ground-side command and ACK matrix and issue #56 integration gaps, see [ground command routing investigation](ground-command-routing-56.md).

Update 2026-12-03: Team 1 confirmed it runs on the ground station (D-30), adopted our envelope, and forwards ABORT, CHANGE_DESTINATION and RETURN_TO_ORIGIN to our Payload Controller (D-28). GEN-003 was demonstrated in Team 1's integration build (`docs/evidence/GEN-003-team1-environment.md`).
