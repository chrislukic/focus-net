' Focus Net Tray Launcher - Admin Version
' This script runs the PowerShell tray script with administrator privileges

Set objShell = CreateObject("WScript.Shell")
strPath = CreateObject("Scripting.FileSystemObject").GetParentFolderName(WScript.ScriptFullName)
strCommand = "powershell.exe -ExecutionPolicy Bypass -File """ & strPath & "\start_focus_net_tray_admin.ps1"""

' Run the command
objShell.Run strCommand, 0, False
