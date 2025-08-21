' Focus Net Startup Installer
' This script adds Focus Net system tray to Windows startup

Option Explicit

Dim objShell, strPath, strStartupPath, strShortcutPath, objShortcut

' Get the current script directory
strPath = CreateObject("Scripting.FileSystemObject").GetParentFolderName(WScript.ScriptFullName)
strPath = CreateObject("Scripting.FileSystemObject").GetParentFolderName(strPath)
strPath = CreateObject("Scripting.FileSystemObject").GetParentFolderName(strPath)

' Create shortcut in startup folder
Set objShell = CreateObject("WScript.Shell")
strStartupPath = objShell.SpecialFolders("Startup")
strShortcutPath = strStartupPath & "\Focus Net System Tray.lnk"

' Create the shortcut
Set objShortcut = objShell.CreateShortcut(strShortcutPath)
objShortcut.TargetPath = "wscript.exe"
objShortcut.Arguments = """" & strPath & "\scripts\windows\start_focus_net_tray.vbs"""
objShortcut.WorkingDirectory = strPath
objShortcut.Description = "Focus Net System Tray - Website Blocker"
objShortcut.IconLocation = "shell32.dll,21"  ' Lock icon
objShortcut.Save

WScript.Echo "Focus Net system tray has been added to Windows startup!"
WScript.Echo "Shortcut created at: " & strShortcutPath
WScript.Echo ""
WScript.Echo "To remove from startup:"
WScript.Echo "1. Press Win+R, type 'shell:startup', press Enter"
WScript.Echo "2. Delete 'Focus Net System Tray.lnk'"
WScript.Echo ""
WScript.Echo "Press any key to exit..."
WScript.StdIn.Read(1)
