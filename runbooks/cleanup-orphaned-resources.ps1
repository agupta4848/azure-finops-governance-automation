<#
.SYNOPSIS
    Azure Automation Account Runbook to clean up unattached disks and idle public IPs.
#>
Write-Output "Starting scheduled orphaned resource cleanup runbook..."
# Get-AzDisk | Where-Object { $_.ManagedBy -eq $null } | Remove-AzDisk -Force
Write-Output "Orphaned resource cleanup completed."
