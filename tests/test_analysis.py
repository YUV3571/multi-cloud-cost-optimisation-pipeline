from cost_pipeline.analysis import detect_overprovisioned_resources
from cost_pipeline.azure_client import load_costs, load_utilisation


def test_detect_overprovisioned_resources() -> None:
    costs = load_costs("examples/azure-cost-sample.json")
    utilisation = load_utilisation("examples/azure-utilisation-sample.json")

    findings = detect_overprovisioned_resources(costs, utilisation)

    assert findings
    assert any(item.issue == "low_utilisation" for item in findings)
