# Project AEGIS · Team 5: Payload and Operator Interface

Team 5's payload controller, ground station, and Operator Screen for Project AEGIS. The default run uses stand-ins for Teams 1–4; it is not a real-team integration run.

## Prerequisites

- Git, Python **3.11 or newer**, and Node.js **22.12 or newer** with npm. CI uses Python 3.11 and Node 22; the locked Vite version requires Node 22.12+ on that release line.
- A terminal and a browser. Playwright browser binaries are needed only for browser checks.

## First-time setup and quick start

From the directory where you want the clone:

```sh
git clone https://github.com/ToluwaniEsan/aegis-team5.git
cd aegis-team5
```

From the repository root, install and build the screen. Do not set `VITE_MOCK=1` for this build: the backend serves these built files.

```sh
cd frontend
npm ci
npm run build
cd ..
```

From the repository root, set up the backend and start the system:

```sh
cd backend
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
python -m aegis.run_all
```

On Windows, activate the virtual environment with `.venv\Scripts\activate` in Command Prompt or `.venv\Scripts\Activate.ps1` in PowerShell; use the Python command available on your system.

Open **http://localhost:8080** at 1366 × 768 and click **Start operator console**. The launcher starts the ground, vehicle, and link processes, including the Team 1–4 stand-ins. Press **Ctrl+C** in the launcher terminal to stop them. The screen and `/ws` are served by the ground process on port 8080; the link uses ports 7101 and 7102 by default.

Settings live in [`config/config.yaml`](config/config.yaml), including ports, places, limits, stand-in behavior, and `test_mode`. No environment variables or secrets are required for the default run. Optionally set `AEGIS_CONFIG` to the absolute path of another valid settings file. Changes to agreed configuration values follow [`docs/decisions.md`](docs/decisions.md).

## Run a mission with stand-ins

1. On the screen, click **New mission**, select different origin and destination places, enter a priority, weight and dimensions within the displayed limits, then click **Assign mission**. Wait for the payload to become SECURED.
2. Open **http://localhost:8080/test** in another window and click **Depart**. The navigation stand-in waits for this action by default (`standins.nav.auto_depart: false`). Wait for arrival.
3. On the screen, click **Release payload**, review the confirmation, and confirm. The payload progresses to DELIVERED and the delivery confirmation appears.

The `/test` page and `POST /api/test/inject` are available only when `test_mode: true`; the checked-in configuration enables them. It also provides fault and link injection controls. A payload shift produces an unsecured warning; it does not by itself put the payload in HELD. See the [integration readiness notes](docs/operator-screen-integration.md) for the stand-in limitations.

To run an **automated** scenario instead of operating the screen, stop the running launcher first so its ports are free. From `backend/` with the virtual environment active:

```sh
python -m aegis.testing.scenario_runner scenarios/iron_hawk_short.yaml --fast
python -m aegis.testing.scenario_runner scenarios/iron_hawk.yaml --fast
```

The first is the short smoke scenario; the second is full IRON HAWK. Each starts and stops its own single-process stand-in system with a controlled clock. For `--live`, start a separate system with an explicit `--run-id`, then pass the same ID to the scenario runner; see [integration and testing](docs/06-integration-and-test.md).

## Other modes

- **Frontend development with the backend:** start `python -m aegis.run_all` from `backend/` in one terminal. In a second terminal, from `frontend/`, run `AEGIS_GROUND_URL=http://127.0.0.1:8080 npm run dev` and open the URL Vite prints (normally http://localhost:5173). Vite proxies `/ws` and `/api` to the ground server. Leave `VITE_MOCK` unset.
- **Mock screen:** from `frontend/`, run `VITE_MOCK=1 npm run dev` and open Vite's URL. The development fixture selector and rotating snapshots need no backend; they do not exercise real commands or integration. Stop Vite with Ctrl+C.
- **Single-process stand-ins:** from `backend/` with the virtual environment active, run `python -m aegis.run_all --single-process`. The screen is still at http://localhost:8080. Stop it with Ctrl+C.
- **Real external teams:** an integrated-system mode is not yet implemented. Team 1/3 transport, approved command paths, and real-system validation remain open; see [integration status](docs/integration-status.md) and [Operator Screen readiness](docs/operator-screen-integration.md).

## Verification and evidence

From `backend/` with the virtual environment active:

```sh
python -m pytest
python -m ruff check .
python -m ruff format --check .
```

From `frontend/`:

```sh
npm run test
npm run lint
npm run build
npx playwright install chromium
npm run test:layout
```

On Linux, Playwright may also require system packages: `npx playwright install --with-deps chromium`. The layout suite starts its own Vite server on port 4173. To retain Playwright JSON for the verification report, run `PLAYWRIGHT_JSON_OUTPUT_NAME=reports/playwright.json npm run test:layout -- --reporter=line,json` from `frontend/`.

Runtime JSON Lines logs go to `logs/` at the repository root by default. Pytest and scenario reports go to `backend/reports/`; Playwright output goes to `frontend/test-results/`, and grayscale captures go to `reports/grayscale/`. From the repository root, `python tools/verification_report.py` writes `reports/verification.md` and `.csv` using the available inputs. See [`tools/README.md`](tools/README.md) for inputs and limitations; automated results do not replace human acceptance.

## Troubleshooting

- **Import or command not found:** activate `backend/.venv` in the current terminal and run backend commands from `backend/`. Reinstall with `python -m pip install -e ".[dev]"` there if needed.
- **Screen missing at port 8080:** run `npm ci` and `npm run build` from `frontend/`, then restart the backend. The backend serves `frontend/dist`.
- **Port already in use:** stop the other launcher, scenario runner, or Vite instance; check `network` ports in `config/config.yaml`. Fast scenarios start their own server.
- **Screen disconnected from ground:** check the backend is running and that the browser uses port 8080, or set `AEGIS_GROUND_URL` when using Vite. The screen's WebSocket disconnection is separate from a simulated Team 3 link outage.
- **Playwright browser missing:** run `npx playwright install chromium` from `frontend/` and, on Linux if needed, install its system dependencies as above.

## Project documents

- [System overview](docs/01-system-overview.md), [contracts](docs/02-contracts.md), and [build plan guide](docs/00-build-plan-guide.md)
- Builder handoffs: [Emmanuel](HANDOFF-EMMANUEL.md) and [Zizwe](HANDOFF-ZIZWE.md); agent rules: [AGENTS.md](AGENTS.md)
- Workstreams: [vehicle](docs/03-workstream-A-vehicle.md), [ground integration](docs/04-workstream-B-ground-integration.md), and [Operator Screen](docs/05-workstream-C-operator-screen.md)
- [Integration and test](docs/06-integration-and-test.md), [interface sheet](docs/team5-interface-sheet.md), [decisions](docs/decisions.md), [risk register](docs/risk-register.md), and [Sprint 5–6 plan](docs/sprint-5-6-plan.md)
- [Design reference](design/) and [scenario files](backend/scenarios/)
- Sprint 3 background: [architecture](docs/architecture.md), [requirements](docs/requirements.md), [interfaces](docs/interfaces.md), and [design decisions](docs/design-decisions.md)
- [Team 5 design document](https://docs.google.com/document/d/1AkvFVlgxawBSdeIX2vr46VWBIyyHWSFhRqhPwL4LBxo/edit) (sharing access required)
