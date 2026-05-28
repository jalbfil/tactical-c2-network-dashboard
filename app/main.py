from __future__ import annotations

import os
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.scenario_loader import ScenarioNotFoundError, list_scenarios
from app.validator_adapter import DashboardState, scenario_from_action


ROOT_DIR = Path(__file__).resolve().parents[1]
STATIC_DIR = ROOT_DIR / "app" / "static"

DEFAULT_SCENARIO = os.getenv("DASHBOARD_DEFAULT_SCENARIO", "nominal")

app = FastAPI(
    title="Tactical C2 Network Dashboard",
    description="C2-style visual dashboard for an OSPF tactical network validation lab.",
    version="0.1.0",
)

state = DashboardState(default_scenario=DEFAULT_SCENARIO)

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/api/scenarios")
def scenarios() -> dict[str, list[str]]:
    return {"scenarios": list_scenarios()}


@app.get("/api/status")
def get_status():
    return state.get_status().model_dump()


@app.post("/api/scenario/{scenario}")
def set_scenario(scenario: str):
    try:
        return state.set_scenario(scenario).model_dump()
    except ScenarioNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@app.post("/api/simulate/{action}")
def simulate_action(action: str):
    try:
        scenario = scenario_from_action(action)
        return state.set_scenario(scenario).model_dump()
    except (ValueError, ScenarioNotFoundError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/run-validator")
def run_validator():
    # MVP placeholder.
    # Future integration point for executing the real tactical-netdevops-validator.
    return state.get_status().model_dump()
