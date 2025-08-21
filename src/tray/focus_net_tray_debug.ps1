# Focus Net System Tray Icon - Debug Version
# Run this script to get a system tray icon for quick access

Write-Host "Starting Focus Net Tray Debug Version..."

Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing

Write-Host "Windows Forms assemblies loaded successfully"

# Create the tray icon
$trayIcon = New-Object System.Windows.Forms.NotifyIcon
$trayIcon.Icon = [System.Drawing.SystemIcons]::Information
$trayIcon.Text = "Focus Net - Website Blocker"
$trayIcon.Visible = $true

Write-Host "Tray icon created successfully"

# Function to check status
function Get-FocusNetStatus {
    Write-Host "Checking Focus Net status..."
    $status = python focus_net.py status 2>&1
    Write-Host "Status output: '$status'"
    if ($status -like "*blocked*") {
        Write-Host "Status detected as BLOCKED"
        return "[BLOCKED]"
    } else {
        Write-Host "Status detected as UNBLOCKED"
        return "[UNBLOCKED]"
    }
}

# Function to toggle blocking
function Switch-FocusNet {
    Write-Host "Switching Focus Net..."
    python focus_net.py
    Update-Status
}

# Function to update status
function Update-Status {
    Write-Host "Updating status..."
    $status = Get-FocusNetStatus
    $trayIcon.Text = "Focus Net - $status"
    
    if ($status -like "*BLOCKED*") {
        $trayIcon.Icon = [System.Drawing.SystemIcons]::Exclamation
    } else {
        $trayIcon.Icon = [System.Drawing.SystemIcons]::Information
    }
    Write-Host "Status updated to: $status"
}

Write-Host "Creating context menu..."

# Create context menu
$contextMenu = New-Object System.Windows.Forms.ContextMenuStrip

# Toggle menu item
$toggleItem = New-Object System.Windows.Forms.ToolStripMenuItem
$toggleItem.Text = "Toggle Block/Unblock"
$toggleItem.Add_Click({ Switch-FocusNet })
$contextMenu.Items.Add($toggleItem)

# Separator
$contextMenu.Items.Add((New-Object System.Windows.Forms.ToolStripSeparator))

# Status menu item
$statusItem = New-Object System.Windows.Forms.ToolStripMenuItem
$statusItem.Text = "Show Status"
$statusItem.Add_Click({ 
    $status = Get-FocusNetStatus
    [System.Windows.Forms.MessageBox]::Show("Focus Net Status: $status", "Focus Net Status")
})
$contextMenu.Items.Add($statusItem)

# Lists menu item
$listsItem = New-Object System.Windows.Forms.ToolStripMenuItem
$listsItem.Text = "Show Site Lists"
$listsItem.Add_Click({ 
    Start-Process cmd -ArgumentList "/k python focus_net.py lists && pause"
})
$contextMenu.Items.Add($listsItem)

# Separator
$contextMenu.Items.Add((New-Object System.Windows.Forms.ToolStripSeparator))

# Exit menu item
$exitItem = New-Object System.Windows.Forms.ToolStripMenuItem
$exitItem.Text = "Exit"
$exitItem.Add_Click({ 
    Write-Host "Exiting Focus Net Tray..."
    $trayIcon.Visible = $false
    [System.Windows.Forms.Application]::Exit()
})
$contextMenu.Items.Add($exitItem)

# Assign context menu to tray icon
$trayIcon.ContextMenuStrip = $contextMenu

# Add double-click event to toggle
$trayIcon.Add_DoubleClick({ Switch-FocusNet })

Write-Host "Context menu created successfully"

# Initial status update
Write-Host "Performing initial status update..."
Update-Status

# Show startup message
$status = Get-FocusNetStatus
Write-Host "Showing startup message..."
[System.Windows.Forms.MessageBox]::Show("Focus Net is now running in the system tray!`n`nCurrent Status: $status`n`nDouble-click the tray icon to toggle blocking.`nRight-click for more options.", "Focus Net Started")

Write-Host "Starting application loop..."
# Keep the script running
[System.Windows.Forms.Application]::Run()
