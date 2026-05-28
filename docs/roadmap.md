# Roadmap

## Phase 1 — Offline dashboard

Completed in MVP.

- FastAPI app.
- Static frontend.
- Scenario JSON data.
- REST API.
- C2-style map.
- Scenario buttons.
- Tests.

## Phase 2 — Real validator execution

- Add backend call to `tactical-netdevops-validator`.
- Read generated report.
- Expose result in `/api/run-validator`.

## Phase 3 — Live polling

- Run validator automatically every few seconds.
- Store last known state.
- Show state history.

## Phase 4 — Operator actions

- Simulate link failure.
- Restore primary path.
- Apply OSPF costs.
- Integrate with Netmiko action scripts.

## Phase 5 — Deployment

- Dockerfile.
- GitHub Actions.
- Demo screenshots.
- Optional hosted static preview.
