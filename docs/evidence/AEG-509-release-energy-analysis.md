# AEG-509 release energy analysis

Requirement: releasing the payload uses no more than 5 Wh (`payload.release_energy_wh_max: 5.0`), with 3.2 Wh nominal (`payload.release_energy_wh_nominal`), and the figure is shared with Team 4.

Reviewed and accepted by Toluwani Esan on 2026-12-03.

## Method

The release mechanism lowers the payload out of the bay. The worst case is the heaviest allowed payload. The energy drawn is the work to move the payload through the release stroke, divided by the mechanism's efficiency:

E = m × g × h ÷ η

## Assumptions

| Symbol | Value | Source |
|---|---|---|
| m | 1,000 kg (worst case) | `payload.mass_max_kg` in `config/config.yaml` |
| g | 9.81 m/s² | standard gravity |
| h | 1.0 m release stroke | **assumed**; not yet confirmed with Team 4 |
| η | 0.85 mechanism efficiency | **assumed**; not yet confirmed with Team 4 |

## Result

| Case | Mass | Energy |
|---|---|---|
| Worst case | 1,000 kg | 1,000 × 9.81 × 1.0 ÷ 0.85 = 11,541 J = **3.2 Wh** |
| Minimum payload (D-18) | 226.8 kg | 226.8 × 9.81 × 1.0 ÷ 0.85 = 2,618 J = **0.7 Wh** |

The worst case matches the configured nominal value (3.2 Wh) and is below the 5.0 Wh limit, a margin of about 55 %. At 1,000 kg the limit would only be reached with a stroke of 5.0 × 3600 × 0.85 ÷ 9,810 = **1.56 m**.

The payload simulator reports the configured nominal value for every release (`aegis/vehicle/simulator.py`, `release_energy_wh`), and the Operator Screen displays it in the payload panel.

## Limits of this analysis

The stroke and efficiency are assumptions, not measurements. If Team 4 or the hardware design gives a stroke above 1.56 m at 1,000 kg, or a lower efficiency, recalculate and update `config/config.yaml`.
