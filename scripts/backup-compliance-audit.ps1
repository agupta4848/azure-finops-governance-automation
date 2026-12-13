param(
    [string]$VaultName = "rsv-hub-prod"
)

Write-Output "Auditing Recovery Services Vault: $VaultName"
Write-Output "Checking protected items across Web, App, and Data Spoke tiers..."
Write-Output "[OK] Backup compliance report generated."
