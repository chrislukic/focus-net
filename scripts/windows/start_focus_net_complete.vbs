' Focus Net Complete Launcher
' This script starts both the tray application and the blocked site server

Set objShell = CreateObject("WScript.Shell")
strPath = CreateObject("Scripting.FileSystemObject").GetParentFolderName(WScript.ScriptFullName)

' Start the blocked site server (requires admin privileges)
strServerCommand = "powershell.exe -ExecutionPolicy Bypass -Command ""Start-Process python -ArgumentList 'blocked_site_server.py' -Verb RunAs -WindowStyle Hidden"""
objShell.Run strServerCommand, 0, False

' Wait a moment for the server to start
WScript.Sleep 2000

' Start the tray application
strTrayCommand = "powershell.exe -ExecutionPolicy Bypass -File """ & strPath & "\start_focus_net_tray_admin.ps1"""
objShell.Run strTrayCommand, 0, False
