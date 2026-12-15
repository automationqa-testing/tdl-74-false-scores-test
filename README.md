# TDL-74 Test Repo

Test data for TDL-74 — false 100/clean scores verification.

## What this repo covers

| Case | Tool | Description |
|------|------|-------------|
| A | semgrep-pii | TypeScript files with no PII log patterns → triggers false 100% score |
| B | checkov CIS | Minimal Terraform with no CIS checks → triggers false 100% score |
| C | presidio multi-lane | Python + TypeScript → multi-language presidio compliance lanes |
| D | IaC leaf status | Terraform (checkov) + Kubernetes YAML (kics) → checkov skip + kics complete |

## Structure

```
src/           TypeScript source (primary language)
python/        Python source (secondary language — compliance lane C)
infra/         IaC files: Terraform (.tf) + Kubernetes (.yaml)
```
