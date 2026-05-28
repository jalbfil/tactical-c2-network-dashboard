# Architecture

The MVP separates visualization, API and scenario data.

```text
JSON reports / future validator execution
              ↓
        FastAPI backend
              ↓
       REST API endpoints
              ↓
HTML + CSS + JavaScript dashboard
              ↓
 C2-style operator visualization
```

## Components

### FastAPI backend

Located in `app/main.py`.

Responsibilities:

- serve the dashboard UI;
- expose status endpoints;
- load scenarios;
- expose simulation actions.

### Scenario loader

Located in `app/scenario_loader.py`.

Responsibilities:

- read JSON reports from `data/`;
- validate them with Pydantic models;
- build topology information for the frontend.

### Validator adapter

Located in `app/validator_adapter.py`.

Current MVP:

- in-memory scenario selector.

Future version:

- execute `tactical-netdevops-validator`;
- read latest generated report;
- integrate live SSH validation.

### Frontend

Located in `app/static/`.

Responsibilities:

- show network map;
- color links and nodes;
- poll `/api/status`;
- trigger simulation actions.
