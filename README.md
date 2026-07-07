# multi-cloud-cost-optimisation-pipeline

[![CI](https://github.com/YUV3571/multi-cloud-cost-optimisation-pipeline/actions/workflows/ci.yml/badge.svg)](https://github.com/YUV3571/multi-cloud-cost-optimisation-pipeline/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Production-style FinOps pipeline that combines Terraform, Azure infrastructure, Infracost, and Python cost analysis to detect over-provisioned resources, generate markdown reports, and publish pull request cost context.

## Overview

This repository implements an Azure-focused cost optimisation pipeline with a multi-cloud-ready structure. Terraform provisions the Azure control plane resources for report storage and GitHub OIDC access. GitHub Actions validates IaC, runs static checks, executes the Python analysis pipeline, optionally generates Infracost pull request deltas, and can publish a PR cost comment.

## Architecture Diagram

```mermaid
flowchart LR
  PR[Pull Request] --> GHA[GitHub Actions]
  GHA --> TF[Terraform Validate]
  GHA --> IC[Infracost]
  GHA --> PY[Python Analysis]
  GHA --> Comment[PR Cost Comment]
  TF --> Azure[Azure RG / Storage / LAW / OIDC]
  AzureCost[Azure Cost Management API] --> PY
  Util[Utilisation Metrics Export] --> PY
  IC --> PY
  PY --> Report[Markdown Reports]
```

Detailed view: [docs/architecture.md](/Users/yuv/Documents/Codex/2026-07-07/you-have-full-access-to-my/multi-cloud-cost-optimisation-pipeline/docs/architecture.md)

## Workflow Diagram

```mermaid
sequenceDiagram
  participant Dev as Developer
  participant CI as GitHub Actions
  participant TF as Terraform
  participant IC as Infracost
  participant PY as Python analysis
  participant GH as GitHub PR

  Dev->>CI: push / pull_request
  CI->>TF: fmt + init -backend=false + validate
  CI->>IC: generate infra cost diff
  CI->>PY: load Azure spend + utilisation + Infracost
  PY-->>CI: markdown report
  CI->>GH: post PR cost comment
```

## Features

- Terraform-managed Azure resource group, storage account, Log Analytics workspace, and GitHub OIDC identity.
- Python cost-analysis pipeline with Azure spend ingestion, utilisation heuristics, and rightsizing recommendations.
- Infracost integration for infrastructure change deltas.
- Pull request cost comment workflow.
- Sample reports and example input payloads for offline development.
- Ruff, mypy, pytest, and Terraform validation in CI.

## Repository Structure

```text
.
├── .github/workflows/
├── terraform/
├── python/cost_pipeline/
├── scripts/
├── docs/
├── examples/
├── tests/
└── README.md
```

## Getting Started

```bash
cp .env.example .env
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
terraform -chdir=terraform init -backend=false
terraform -chdir=terraform fmt -check -recursive
terraform -chdir=terraform validate
pytest -q
python scripts/render_sample_report.py
```

## CI/CD Pipeline

- `terraform` job: `fmt`, `init -backend=false`, `validate`
- `python` job: `ruff`, `mypy`, `pytest`, sample report rendering
- `infracost` job: optional PR cost breakdown and comment publishing

## Technologies

- Terraform
- Azure
- GitHub Actions
- Infracost
- Python
- Azure Cost Management API-compatible data model
- FinOps
- Infrastructure as Code

## Sample Outputs

- Example report: [examples/sample-report.md](/Users/yuv/Documents/Codex/2026-07-07/you-have-full-access-to-my/multi-cloud-cost-optimisation-pipeline/examples/sample-report.md)
- Example Azure spend payload: [examples/azure-cost-sample.json](/Users/yuv/Documents/Codex/2026-07-07/you-have-full-access-to-my/multi-cloud-cost-optimisation-pipeline/examples/azure-cost-sample.json)
- Example utilisation payload: [examples/azure-utilisation-sample.json](/Users/yuv/Documents/Codex/2026-07-07/you-have-full-access-to-my/multi-cloud-cost-optimisation-pipeline/examples/azure-utilisation-sample.json)

## Future Improvements

- Replace sample JSON ingestion with direct Azure Cost Management API and Azure Monitor queries using federated credentials.
- Add dashboard publishing to Power BI or Grafana.
- Introduce policy thresholds by environment and business unit.
- Extend the same analysis engine to AWS Cost Explorer and GCP Billing Export inputs.
