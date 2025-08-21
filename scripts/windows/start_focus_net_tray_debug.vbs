' Focus Net Tray Launcher - Debug Version
' This script runs the PowerShell tray script with debug information

Set objShell = CreateObject("WScript.Shell")
strPath = CreateObject("Scripting.FileSystemObject").GetParentFolderName(WScript.ScriptFullName)
strCommand = "powershell.exe -ExecutionPolicy Bypass -File """ & strPath & "\..\..\src\tray\focus_net_tray_debug.ps1"""

' Show what command will be executed
WScript.Echo "Executing command: " & strCommand

' Run the command and capture any errors
On Error Resume Next
objShell.Run strCommand, 1, True
If Err.Number <> 0 Then
    WScript.Echo "Error: " & Err.Description
Else
    WScript.Echo "Command executed successfully"
End If
On Error Goto 0
