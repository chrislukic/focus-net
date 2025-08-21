' Focus Net with HTTPS Blocked Site Messages
' This script starts the tray application and an HTTPS blocked site server

Set objShell = CreateObject("WScript.Shell")
strPath = CreateObject("Scripting.FileSystemObject").GetParentFolderName(WScript.ScriptFullName)

' Start the HTTPS blocked site server (auto-finds available port)
strServerCommand = "powershell.exe -ExecutionPolicy Bypass -Command ""Start-Process python -ArgumentList 'blocked_site_server_https.py' -WindowStyle Hidden"""
objShell.Run strServerCommand, 0, False

' Wait a moment for the server to start and find a port
WScript.Sleep 3000

' Start the tray application
strTrayCommand = "powershell.exe -ExecutionPolicy Bypass -File """ & strPath & "\start_focus_net_tray_admin.ps1"""
objShell.Run strTrayCommand, 0, False
