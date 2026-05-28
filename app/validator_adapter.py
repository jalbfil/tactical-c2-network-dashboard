from __future__ import annotations

from app.models import DashboardStatus
from app.scenario_loader import build_topology_for_report, load_scenario


class DashboardState:
    """In-memory state manager for the MVP.

    Future versions can replace this with a real adapter that runs the
    tactical-netdevops-validator CLI or imports its Python modules directly.
    """

    def __init__(self, default_scenario: str = "nominal") -> None:
        self.current_scenario = default_scenario

    def set_scenario(self, scenario: str) -> DashboardStatus:
        report = load_scenario(scenario)
        self.current_scenario = scenario
        return DashboardStatus(
            scenario=scenario,
            report=report,
            topology=build_topology_for_report(report),
        )

    def get_status(self) -> DashboardStatus:
        report = load_scenario(self.current_scenario)
        return DashboardStatus(
            scenario=self.current_scenario,
            report=report,
            topology=build_topology_for_report(report),
        )


def scenario_from_action(action: str) -> str:
    mapping = {
        "failure": "degraded",
        "degraded": "degraded",
        "restore": "nominal",
        "nominal": "nominal",
        "critical": "critical",
        "ecmp": "ecmp",
        "apply-costs": "nominal",
    }
    normalized = action.lower().strip()
    if normalized not in mapping:
        raise ValueError(f"Unknown simulation action: {action}")
    return mapping[normalized]
