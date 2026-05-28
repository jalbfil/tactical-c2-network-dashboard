from __future__ import annotations

import json
from pathlib import Path

from app.models import NetworkReport


ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"

SCENARIOS = {
    "nominal": "nominal-report.json",
    "degraded": "degraded-report.json",
    "critical": "critical-report.json",
    "ecmp": "ecmp-report.json",
}


class ScenarioNotFoundError(ValueError):
    pass


def list_scenarios() -> list[str]:
    return list(SCENARIOS.keys())


def load_scenario(name: str) -> NetworkReport:
    normalized = name.lower().strip()

    if normalized not in SCENARIOS:
        raise ScenarioNotFoundError(f"Unknown scenario: {name}")

    path = DATA_DIR / SCENARIOS[normalized]
    data = json.loads(path.read_text(encoding="utf-8"))
    return NetworkReport.model_validate(data)


def build_topology_for_report(report: NetworkReport) -> dict:
    active_path = report.active_path or []

    nodes = [
        {"id": "BASE", "label": "BASE", "role": "Command Post"},
        {"id": "HELI-ALFA", "label": "ALFA", "role": "Primary relay"},
        {"id": "HELI-BRAVO", "label": "BRAVO", "role": "Target node"},
        {"id": "HELI-CHARLIE", "label": "CHARLIE", "role": "Backup relay"},
    ]

    links = [
        {"id": "BASE-ALFA", "source": "BASE", "target": "HELI-ALFA"},
        {"id": "ALFA-BRAVO", "source": "HELI-ALFA", "target": "HELI-BRAVO"},
        {"id": "BASE-CHARLIE", "source": "BASE", "target": "HELI-CHARLIE"},
        {"id": "CHARLIE-BRAVO", "source": "HELI-CHARLIE", "target": "HELI-BRAVO"},
    ]

    active_edges = set()
    for left, right in zip(active_path, active_path[1:]):
        active_edges.add(f"{left}-{right}")
        active_edges.add(f"{right}-{left}")

    if report.state == "ECMP_DETECTED":
        active_edges.update({
            "BASE-HELI-ALFA",
            "HELI-ALFA-HELI-BRAVO",
            "BASE-HELI-CHARLIE",
            "HELI-CHARLIE-HELI-BRAVO",
        })

    rendered_links = []
    for link in links:
        key = f"{link['source']}-{link['target']}"
        status = "standby"

        if report.status == "RED":
            status = "down"
        elif key in active_edges:
            status = report.status.lower()
        elif report.status == "YELLOW" and link["id"] in {"BASE-ALFA", "ALFA-BRAVO"}:
            status = "degraded"
        elif report.status == "INFO":
            status = "info"

        rendered_links.append({**link, "status": status})

    return {"nodes": nodes, "links": rendered_links}
