# Azure FinOps, Governance & Automation

![Azure Policy](https://img.shields.io/badge/Azure_Policy-Governance-0089D6?style=for-the-badge&logo=microsoft-azure&logoColor=white)
![PowerShell](https://img.shields.io/badge/PowerShell-7+-5391FE?style=for-the-badge&logo=powershell&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)

Production-ready **FinOps, Governance, Backup, and Automation** toolkit for the Azure Hub-and-Spoke Architecture — covering **Azure Policy**, **Cost Management**, **Azure Monitor & Log Analytics**, **Recovery Services Backup**, and **Automation Account Runbooks**.

---

## Governance & Observability Flow

```mermaid
flowchart LR
    Sub["Azure Subscription (Hub & Spokes)"] --> Policy["Azure Policy (Tagging & Compliance)"]
    Sub --> Monitor["Azure Monitor & Log Analytics"]
    Sub --> Backup["Recovery Services (Backup)"]
    Monitor --> Auto["Automation Account (Runbooks)"]
    Policy --> FinOps["Azure Cost Management & Budgets"]
```

---

## Repository Structure

```text
azure-finops-governance-automation/
├── .gitignore
├── README.md
├── policies/
│   └── require-tagging-policy.json
├── runbooks/
│   └── cleanup-orphaned-resources.ps1
└── scripts/
    ├── backup-compliance-audit.ps1
    └── cost-anomaly-alert.py
```

---

## Quick Start

```powershell
# Audit Recovery Services Backup compliance
./scripts/backup-compliance-audit.ps1 -VaultName "rsv-hub-prod"

# Check FinOps budget thresholds
python ./scripts/cost-anomaly-alert.py
```
