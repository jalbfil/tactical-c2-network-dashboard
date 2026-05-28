# Tactical C2 Network Dashboard

Lightweight C2-style dashboard for visualizing tactical OSPF network state using FastAPI and a NetDevOps validator.

<p align="center">
  <img src="assets/dashboard-nominal.png" alt="Tactical C2 Network Dashboard showing nominal OSPF network state" width="100%">
</p>

This repository is the visual continuation of two previous projects:

1. [`tactical-ospf-resilience-lab`](https://github.com/jalbfil/tactical-ospf-resilience-lab)  
   Manual design and validation of a resilient OSPF topology.

2. [`tactical-netdevops-validator`](https://github.com/jalbfil/tactical-netdevops-validator)  
   Automated classification of the network state: `GREEN`, `YELLOW`, `RED` and `INFO`.

This project adds the operator-facing layer: a lightweight web dashboard that represents the network state in a C2-inspired view.

> This is not a real military C2 system. It is a controlled technical lab designed to demonstrate networking, validation, automation and visualization concepts applied to a tactical/CIS-inspired scenario.

---

## 1. Purpose

The goal is to transform technical validation outputs into an operational visual view.

Instead of reading raw CLI outputs such as:

```ios
show ip ospf neighbor
show ip route 192.168.3.1
traceroute 192.168.3.1
```

the dashboard shows whether the network is:

| Status | State | Meaning |
|---|---|---|
| `GREEN` | `NOMINAL` | Primary path active via `HELI-ALFA` |
| `YELLOW` | `DEGRADED` | Backup path active via `HELI-CHARLIE` |
| `RED` | `CRITICAL` | No valid route to target |
| `INFO` | `ECMP_DETECTED` | Equal-cost primary and backup paths detected |

---

## 2. Dashboard preview

The MVP includes visual states for nominal, degraded and critical network conditions.

| State | Screenshot | Meaning |
|---|---|---|
| `GREEN / NOMINAL` | [`dashboard-nominal.png`](assets/dashboard-nominal.png) | Primary path active through `HELI-ALFA` |
| `YELLOW / DEGRADED` | [`dashboard-degraded.png`](assets/dashboard-degraded.png) | Backup path active through `HELI-CHARLIE` |
| `RED / CRITICAL` | [`dashboard-critical.png`](assets/dashboard-critical.png) | No valid route to target |

---

## 3. Topology

```text
BASE -------- HELI-ALFA
 |                |
 |                |
HELI-CHARLIE -- HELI-BRAVO
```

Target node:

```text
HELI-BRAVO loopback: 192.168.3.1/32
```

Primary route:

```text
BASE -> HELI-ALFA -> HELI-BRAVO
```

Backup route:

```text
BASE -> HELI-CHARLIE -> HELI-BRAVO
```

---

## 4. Features

Current MVP:

- FastAPI backend.
- Static HTML/CSS/JavaScript frontend.
- C2-style visual network map.
- Scenario buttons:
  - Load Nominal
  - Simulate Failure
  - Load Critical
  - Load ECMP
  - Refresh
- REST API:
  - `GET /api/status`
  - `GET /api/scenarios`
  - `POST /api/scenario/{name}`
  - `POST /api/simulate/{action}`
- JSON reports copied from the NetDevOps Validator.
- Automatic frontend polling every few seconds.
- Basic pytest tests for API and scenario loading.

---

## 5. Installation

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

or:

```bash
pip install -e .[dev]
```

---

## 6. Run the dashboard

```bash
uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000
```

---

## 7. API examples

Current status:

```bash
curl http://127.0.0.1:8000/api/status
```

Load nominal scenario:

```bash
curl -X POST http://127.0.0.1:8000/api/scenario/nominal
```

Simulate primary link failure:

```bash
curl -X POST http://127.0.0.1:8000/api/simulate/failure
```

Restore nominal path:

```bash
curl -X POST http://127.0.0.1:8000/api/simulate/restore
```

Load critical state:

```bash
curl -X POST http://127.0.0.1:8000/api/simulate/critical
```

Load ECMP state:

```bash
curl -X POST http://127.0.0.1:8000/api/simulate/ecmp
```

---

## 8. Run tests

```bash
pytest -q
```

---

## 9. Architecture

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

---

## 10. Repository structure

```text
tactical-c2-network-dashboard/
├── README.md
├── pyproject.toml
├── requirements.txt
├── .env.example
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── scenario_loader.py
│   ├── validator_adapter.py
│   └── static/
│       ├── index.html
│       ├── styles.css
│       └── dashboard.js
├── assets/
│   ├── dashboard-nominal.png
│   ├── dashboard-degraded.png
│   └── dashboard-critical.png
├── data/
│   ├── nominal-report.json
│   ├── degraded-report.json
│   ├── critical-report.json
│   └── ecmp-report.json
├── docs/
│   ├── architecture.md
│   ├── api.md
│   ├── operating-modes.md
│   ├── roadmap.md
│   └── local-mvp-validation.md
├── tests/
│   ├── test_api_status.py
│   └── test_scenario_loader.py
└── linkedin/
    └── linkedin-post-brief.md
```

---

## 11. Professional value

This project demonstrates:

- FastAPI backend development.
- Frontend visualization with HTML/CSS/JavaScript.
- Operational representation of network state.
- Integration of NetDevOps validation outputs.
- C2/CIS-inspired visualization.
- Translation of technical evidence into operator-friendly status.
- Portfolio continuity across networking, automation and visualization.

The practical idea is:

> A technical network state becomes more useful when it is translated into a clear operational view: nominal, degraded, critical or informational.
