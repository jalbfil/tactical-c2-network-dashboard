# Local MVP validation

This document records the first successful local validation of the Tactical Radio Cognitive Gateway MVP.

## 1. Local environment

The project was executed locally from a Python virtual environment on Windows PowerShell.

The package was installed in editable mode to make the `src/tactical_radio_gateway/` package available to the FastAPI application:

```powershell
pip install -e ".[dev]"
```

This step is required because the application uses a `src/` layout.

## 2. Unit tests

Command executed:

```bash
pytest -q
```

Observed result:

```text
.........                                                                                                                      [100%]
9 passed, 1 warning in 10.76s
```

A non-blocking dependency warning was observed from the FastAPI/Starlette test client stack. The warning did not affect the result of the tests.

Interpretation:

The MVP test suite passed successfully. This validates the main functional blocks:

- synthetic radio metric generation;
- feature window processing;
- local ML classification;
- gateway policy logic;
- FastAPI API endpoints.

## 3. Initial execution issue and resolution

When running the dashboard directly with Uvicorn after only installing `requirements.txt`, the following import error appeared:

```text
ModuleNotFoundError: No module named 'tactical_radio_gateway'
```

Cause:

The project uses a `src/` layout. Python could not find the local package unless the project was installed in editable mode or the `PYTHONPATH` was explicitly configured.

Resolution:

```powershell
pip install -e ".[dev]"
uvicorn app.main:app --reload
```

Alternative temporary workaround:

```powershell
$env:PYTHONPATH="src"
uvicorn app.main:app --reload
```

Recommended approach:

```powershell
pip install -e ".[dev]"
```

## 4. Dashboard execution

Command executed:

```bash
uvicorn app.main:app --reload
```

Local URL:

```text
http://127.0.0.1:8000
```

Observed result:

The dashboard started correctly and was accessible from the local browser.

## 5. Validated MVP capabilities

The current MVP validates the following end-to-end flow:

```text
Synthetic radio metrics
        ↓
Feature extraction over a metric window
        ↓
Local ML classifier
        ↓
Gateway policy engine
        ↓
FastAPI backend
        ↓
HTML/CSS/JavaScript dashboard
```

The following capabilities are considered validated locally:

- generation of synthetic RSSI, SNR, packet loss, RTT, jitter and channel occupancy metrics;
- classification of the radio-link state;
- differentiation between natural degradation and synthetic jamming-like behavior;
- gateway decision generation;
- UHF primary mode;
- UHF compressed mode;
- SATCOM fallback mode;
- EW alarm visualization;
- local FastAPI dashboard execution.

## 6. Supported scenarios

| Scenario | Classifier state | Gateway decision | Meaning |
|---|---|---|---|
| `nominal` | `NOMINAL` | `UHF_PRIMARY` | UHF link healthy, normal mission data flow allowed |
| `degraded_climate` | `DEGRADED_CLIMATE` | `UHF_COMPRESSED` | Attenuation-like degradation, UHF remains active with compression/rate control |
| `jammed_attack` | `JAMMED_ATTACK` | `SATCOM_FALLBACK` | Synthetic jamming-like pattern detected, critical traffic routed through SATCOM fallback |

## 7. Safety and scope note

This project is a controlled educational and portfolio lab.

It does not implement:

- real electronic warfare capabilities;
- jamming techniques;
- RF transmission control;
- operational frequencies;
- deployable military communications;
- real-world attack guidance.

The project uses synthetic metrics to demonstrate defensive communications resilience, local ML classification and operator-facing visualization.

## 8. Result

The MVP is functional and ready for the next development phase.

The current version demonstrates a complete synthetic pipeline:

```text
radio-link evidence → ML classification → gateway decision → C2-style visualization
```

## 9. Next recommended phases

Recommended next phases:

1. Add dashboard screenshots to `assets/` and reference them from the README.
2. Add JSON report export for each scenario.
3. Add metric history and simple timeline charts.
4. Add scenario playback: `NOMINAL → DEGRADED_CLIMATE → JAMMED_ATTACK → SATCOM_FALLBACK`.
5. Add a stronger explanation of the ML logic and safety boundaries in the README.
6. Prepare a LinkedIn post once visual evidence is available.
