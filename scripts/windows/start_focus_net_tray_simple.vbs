' Focus Net Tray Launcher - Simple Version
' This script runs the PowerShell tray script silently

Set objShell = CreateObject("WScript.Shell")
strPath = CreateObject("Scripting.FileSystemObject").GetParentFolderName(WScript.ScriptFullName)
strCommand = "powershell.exe -ExecutionPolicy Bypass -WindowStyle Hidden -File """ & strPath & "\..\..\src\tray\focus_net_tray_simple.ps1"""
objShell.Run strCommand, 0, False
