' Focus Net Tray Launcher
' This script runs the PowerShell tray script silently

Set objShell = CreateObject("WScript.Shell")
strPath = CreateObject("Scripting.FileSystemObject").GetParentFolderName(WScript.ScriptFullName)
strCommand = "powershell.exe -ExecutionPolicy Bypass -File """ & strPath & "\..\..\src\tray\focus_net_tray.ps1"""
objShell.Run strCommand, 0, False
