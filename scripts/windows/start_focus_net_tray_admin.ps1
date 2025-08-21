# Focus Net Tray Launcher - Admin Version
# This script elevates to admin privileges and runs the tray script

# Check if running as administrator
if (-NOT ([Security.Principal.WindowsPrincipal] [Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole] "Administrator")) {
    # Not running as administrator, so restart with admin privileges
    Start-Process powershell.exe "-ExecutionPolicy Bypass -File `"$PSCommandPath`"" -Verb RunAs
    Exit
}

# Running as administrator, now run the tray script
$scriptPath = Split-Path -Parent $PSCommandPath
$trayScript = Join-Path $scriptPath "focus_net_tray_simple.ps1"

# Run the tray script
& $trayScript
