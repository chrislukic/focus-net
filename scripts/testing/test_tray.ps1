# Simple tray icon test
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing

$trayIcon = New-Object System.Windows.Forms.NotifyIcon
$trayIcon.Icon = [System.Drawing.SystemIcons]::Information
$trayIcon.Text = "Focus Net Test"
$trayIcon.Visible = $true

$contextMenu = New-Object System.Windows.Forms.ContextMenuStrip
$testItem = New-Object System.Windows.Forms.ToolStripMenuItem
$testItem.Text = "Test Click"
$testItem.Add_Click({ 
    [System.Windows.Forms.MessageBox]::Show("Tray icon is working!", "Test")
})
$contextMenu.Items.Add($testItem)

$exitItem = New-Object System.Windows.Forms.ToolStripMenuItem
$exitItem.Text = "Exit"
$exitItem.Add_Click({ 
    $trayIcon.Visible = $false
    [System.Windows.Forms.Application]::Exit()
})
$contextMenu.Items.Add($exitItem)

$trayIcon.ContextMenuStrip = $contextMenu

[System.Windows.Forms.MessageBox]::Show("Tray icon test started. Look for the icon in your system tray.", "Test")

[System.Windows.Forms.Application]::Run()
