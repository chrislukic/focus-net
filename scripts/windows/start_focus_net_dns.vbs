' Focus Net with DNS Proxy
' This script starts the tray application and a DNS proxy server

Set objShell = CreateObject("WScript.Shell")
strPath = CreateObject("Scripting.FileSystemObject").GetParentFolderName(WScript.ScriptFullName)

' Start the DNS proxy server (requires admin privileges)
strDnsCommand = "powershell.exe -ExecutionPolicy Bypass -Command ""Start-Process python -ArgumentList 'dns_proxy.py' -Verb RunAs -WindowStyle Hidden"""
objShell.Run strDnsCommand, 0, False

' Wait a moment for the DNS proxy to start
WScript.Sleep 3000

' Start the blocked site server
strServerCommand = "powershell.exe -ExecutionPolicy Bypass -Command ""Start-Process python -ArgumentList 'blocked_site_server.py' -WindowStyle Hidden"""
objShell.Run strServerCommand, 0, False

' Wait a moment for the server to start
WScript.Sleep 3000

' Start the tray application
strTrayCommand = "powershell.exe -ExecutionPolicy Bypass -File """ & strPath & "\start_focus_net_tray_admin.ps1"""
objShell.Run strTrayCommand, 0, False

' Show instructions
MsgBox "Focus Net DNS Proxy started!" & vbCrLf & vbCrLf & _
       "IMPORTANT: You need to set your DNS to 127.0.0.1" & vbCrLf & vbCrLf & _
       "To do this:" & vbCrLf & _
       "1. Open Network Settings" & vbCrLf & _
       "2. Change adapter options" & vbCrLf & _
       "3. Right-click your connection" & vbCrLf & _
       "4. Properties → IPv4 → Properties" & vbCrLf & _
       "5. Set DNS to: 127.0.0.1" & vbCrLf & vbCrLf & _
       "This will redirect blocked sites to show friendly messages!", _
       vbInformation, "Focus Net DNS Proxy"

