from __future__ import annotations

from dataclasses import dataclass

from cost_pipeline.models import InfracostDelta, ResourceCost, UtilisationRecord


@dataclass
class Recommendation:
    resource_id: str
    issue: str
    estimated_monthly_savings_usd: float
    recommendation: str


def detect_overprovisioned_resources(
    costs: list[ResourceCost],
    utilisation: list[UtilisationRecord],
) -> list[Recommendation]:
    util_by_resource = {item.resource_id: item for item in utilisation}
    findings: list[Recommendation] = []

    for cost in costs:
        util = util_by_resource.get(cost.resource_id)
        if util is None:
            continue
        if util.avg_cpu_percent < 20 and util.avg_memory_percent < 35:
            findings.append(
                Recommendation(
                    resource_id=cost.resource_id,
                    issue="low_utilisation",
                    estimated_monthly_savings_usd=round(cost.monthly_cost_usd * 0.35, 2),
                    recommendation="Consider rightsizing or moving to a smaller SKU.",
                )
            )
        elif util.days_idle >= 14:
            findings.append(
                Recommendation(
                    resource_id=cost.resource_id,
                    issue="idle_resource",
                    estimated_monthly_savings_usd=round(cost.monthly_cost_usd * 0.9, 2),
                    recommendation="Resource appears idle; decommission or schedule shutdown outside business hours.",
                )
            )
    return findings


def summarise_pr_cost_impact(deltas: list[InfracostDelta]) -> str:
    if not deltas:
        return "No Terraform cost deltas detected."
    top = deltas[0]
    direction = "increase" if top.diff >= 0 else "decrease"
    return f"Top monthly cost {direction}: {top.name} ({top.diff:.2f} USD/month)."
