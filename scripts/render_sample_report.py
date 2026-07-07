import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from cost_pipeline.analysis import detect_overprovisioned_resources
from cost_pipeline.azure_client import load_costs, load_utilisation
from cost_pipeline.infracost import load_deltas
from cost_pipeline.reporting import render_report, write_report


def main() -> None:
    costs = load_costs("examples/azure-cost-sample.json")
    utilisation = load_utilisation("examples/azure-utilisation-sample.json")
    deltas = load_deltas("examples/infracost.sample.json")
    report = render_report(costs, detect_overprovisioned_resources(costs, utilisation), deltas)
    write_report("examples/sample-report.md", report)


if __name__ == "__main__":
    main()
