from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ResourceCost:
    resource_id: str
    resource_group: str
    resource_type: str
    monthly_cost_usd: float
    tags: dict[str, str]


@dataclass
class UtilisationRecord:
    resource_id: str
    avg_cpu_percent: float
    avg_memory_percent: float
    days_idle: int


@dataclass
class InfracostDelta:
    name: str
    monthly_cost: float
    diff: float
