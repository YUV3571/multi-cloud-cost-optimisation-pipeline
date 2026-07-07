from __future__ import annotations

import json
from pathlib import Path

from cost_pipeline.models import InfracostDelta


def load_deltas(path: str) -> list[InfracostDelta]:
    payload = json.loads(Path(path).read_text())
    deltas: list[InfracostDelta] = []
    for project in payload.get("projects", []):
      for resource in project.get("breakdown", {}).get("resources", []):
        deltas.append(
            InfracostDelta(
                name=resource.get("name", "unknown"),
                monthly_cost=float(resource.get("monthlyCost", 0.0) or 0.0),
                diff=float(resource.get("diff", 0.0) or 0.0),
            )
        )
    return sorted(deltas, key=lambda item: abs(item.diff), reverse=True)
