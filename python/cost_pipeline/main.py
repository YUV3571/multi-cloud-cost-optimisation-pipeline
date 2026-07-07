from __future__ import annotations

import argparse

from cost_pipeline.analysis import detect_overprovisioned_resources
from cost_pipeline.azure_client import load_costs, load_utilisation
from cost_pipeline.infracost import load_deltas
from cost_pipeline.reporting import render_report, write_report


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--azure-cost", required=True)
    parser.add_argument("--utilisation", required=True)
    parser.add_argument("--infracost", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    costs = load_costs(args.azure_cost)
    utilisation = load_utilisation(args.utilisation)
    deltas = load_deltas(args.infracost)
    recommendations = detect_overprovisioned_resources(costs, utilisation)
    report = render_report(costs, recommendations, deltas)
    write_report(args.output, report)


if __name__ == "__main__":
    main()
