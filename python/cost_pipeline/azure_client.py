from __future__ import annotations

import json
from pathlib import Path

from cost_pipeline.models import ResourceCost, UtilisationRecord


def load_costs(path: str) -> list[ResourceCost]:
    payload = json.loads(Path(path).read_text())
    return [
        ResourceCost(
            resource_id=item["resourceId"],
            resource_group=item["resourceGroup"],
            resource_type=item["resourceType"],
            monthly_cost_usd=float(item["monthlyCostUsd"]),
            tags=item.get("tags", {}),
        )
        for item in payload["resources"]
    ]


def load_utilisation(path: str) -> list[UtilisationRecord]:
    payload = json.loads(Path(path).read_text())
    return [
        UtilisationRecord(
            resource_id=item["resourceId"],
            avg_cpu_percent=float(item["avgCpuPercent"]),
            avg_memory_percent=float(item["avgMemoryPercent"]),
            days_idle=int(item["daysIdle"]),
        )
        for item in payload["resources"]
    ]
