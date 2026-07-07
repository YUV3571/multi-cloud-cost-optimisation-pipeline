from __future__ import annotations

from pathlib import Path

from cost_pipeline.analysis import Recommendation, summarise_pr_cost_impact
from cost_pipeline.models import InfracostDelta, ResourceCost


def render_report(
    costs: list[ResourceCost],
    recommendations: list[Recommendation],
    deltas: list[InfracostDelta],
) -> str:
    total_spend = sum(item.monthly_cost_usd for item in costs)
    top_costs = sorted(costs, key=lambda item: item.monthly_cost_usd, reverse=True)[:5]
    lines = [
        "# Multi-Cloud Cost Optimisation Report",
        "",
        f"- Analysed monthly spend: {total_spend:.2f} USD",
        f"- Rightsizing findings: {len(recommendations)}",
        f"- Infracost summary: {summarise_pr_cost_impact(deltas)}",
        "",
        "## Highest Cost Resources",
        "",
    ]
    lines.extend(
        [
            f"- `{item.resource_id}` ({item.resource_type}) in `{item.resource_group}`: {item.monthly_cost_usd:.2f} USD/month"
            for item in top_costs
        ]
    )
    lines.extend(["", "## Recommendations", ""])
    if recommendations:
        lines.extend(
            [
                f"- `{item.resource_id}`: {item.recommendation} Estimated savings {item.estimated_monthly_savings_usd:.2f} USD/month."
                for item in recommendations
            ]
        )
    else:
        lines.append("- No clear over-provisioned resources detected in the supplied sample.")
    return "\n".join(lines) + "\n"


def write_report(path: str, content: str) -> None:
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(content)
