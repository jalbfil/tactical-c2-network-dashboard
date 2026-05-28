# API

## GET `/`

Returns the dashboard UI.

## GET `/api/status`

Returns the currently loaded scenario as dashboard state.

## GET `/api/scenarios`

Returns available scenarios.

## POST `/api/scenario/{name}`

Loads a scenario by name.

Available scenarios:

- `nominal`
- `degraded`
- `critical`
- `ecmp`

## POST `/api/simulate/{action}`

Simulation action endpoint.

Supported actions:

| Action | Scenario |
|---|---|
| `nominal` | `nominal` |
| `restore` | `nominal` |
| `failure` | `degraded` |
| `degraded` | `degraded` |
| `critical` | `critical` |
| `ecmp` | `ecmp` |
| `apply-costs` | `nominal` |

## POST `/api/run-validator`

MVP placeholder.

Currently returns the loaded state. In a future version, this endpoint will execute or import the real `tactical-netdevops-validator`.
