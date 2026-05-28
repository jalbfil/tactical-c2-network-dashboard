from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, Field


Status = Literal["GREEN", "YELLOW", "RED", "INFO"]
NetworkState = Literal["NOMINAL", "DEGRADED", "CRITICAL", "ECMP_DETECTED"]


class Target(BaseModel):
    node: str
    loopback: str


class OspfNeighbor(BaseModel):
    router_id: str
    node: str
    state: str
    address: str | None = None
    interface: str | None = None
    is_full: bool | None = None


class CheckResult(BaseModel):
    name: str
    result: str
    detail: str


class NetworkReport(BaseModel):
    validator: str = "tactical-netdevops-validator"
    timestamp: str
    status: Status
    state: NetworkState
    target: Target
    active_path: list[str] | None = None
    next_hops: list[str] = Field(default_factory=list)
    ospf_neighbors: list[OspfNeighbor] = Field(default_factory=list)
    checks: list[CheckResult] = Field(default_factory=list)
    summary: str


class DashboardStatus(BaseModel):
    scenario: str
    report: NetworkReport
    topology: dict[str, Any]
