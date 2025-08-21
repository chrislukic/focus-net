' Focus Net Startup Remover
' This script removes Focus Net system tray from Windows startup

Option Explicit

Dim objShell, strStartupPath, strShortcutPath, objFSO

' Get startup folder path
Set objShell = CreateObject("WScript.Shell")
strStartupPath = objShell.SpecialFolders("Startup")
strShortcutPath = strStartupPath & "\Focus Net System Tray.lnk"

' Check if shortcut exists and remove it
Set objFSO = CreateObject("Scripting.FileSystemObject")
If objFSO.FileExists(strShortcutPath) Then
    objFSO.DeleteFile(strShortcutPath)
    WScript.Echo "Focus Net system tray has been removed from Windows startup!"
    WScript.Echo "Shortcut deleted: " & strShortcutPath
Else
    WScript.Echo "Focus Net system tray was not found in startup folder."
    WScript.Echo "Checked: " & strShortcutPath
End If

WScript.Echo ""
WScript.Echo "Press any key to exit..."
WScript.StdIn.Read(1)
