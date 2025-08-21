# Focus Net - Windows Setup Guide

## 🖱️ **Easy Mouse-Click Access**

### **Option 1: GUI Interface (Recommended)**
Double-click `focus_net_gui.bat` for a full menu interface:

- **Shows current status** (blocked/unblocked)
- **One-click toggle** between focus and normal mode
- **Timer options** (25min, 1hr, 2hr, 4hr, custom)
- **View site lists** and edit configuration
- **Color-coded status** display

### **Option 2: System Tray Icon**
Double-click `start_focus_net_tray.vbs` for a system tray icon:

- **Always visible** in system tray
- **Double-click to toggle** blocking
- **Right-click menu** for options
- **Status indicator** (different icons for blocked/unblocked)
- **Runs silently** in background

### **Option 3: Simple Desktop Shortcut**
Double-click `Focus Net.bat` for quick access to the GUI.

## 🚀 **Quick Start**

1. **Install dependencies** (if not done already):
   ```cmd
   pip install -r requirements.txt
   ```

2. **Run as Administrator** (required for hosts file access):
   - Right-click any of the .bat files
   - Select "Run as administrator"

3. **Choose your preferred method**:
   - **GUI**: `focus_net_gui.bat` - Full menu interface
   - **Tray**: `start_focus_net_tray.vbs` - System tray icon
   - **Simple**: `Focus Net.bat` - Quick access

## 🎯 **Usage Examples**

### **GUI Interface**
```
┌─────────────────────────────────────────────────────────────┐
│                        FOCUS NET                            │
│                 Website Blocker & Focus Tool                │
└─────────────────────────────────────────────────────────────┘

🔒 STATUS: SITES ARE CURRENTLY BLOCKED
═══════════════════════════════════════════════════════════════
You are in FOCUS MODE - Distracting websites are blocked

[1] 🔓 UNBLOCK ALL SITES (Exit focus mode)
[2] 📊 Show blocked site lists
[3] ⏰ Block with timer
[4] 🔧 Edit configuration
[5] ❌ Exit

Enter your choice (1-5): _
```

### **System Tray**
- **Double-click** the tray icon to toggle blocking
- **Right-click** for menu options:
  - Toggle Block/Unblock
  - Show Status
  - Show Site Lists
  - Exit

## ⚙️ **Setup for Auto-Start**

### **Add to Startup (Optional)**
1. Press `Win + R`, type `shell:startup`, press Enter
2. Copy `start_focus_net_tray.vbs` to the startup folder
3. Focus Net will now start automatically with Windows

### **Create Desktop Shortcut**
1. Right-click `Focus Net.bat`
2. Select "Create shortcut"
3. Move shortcut to desktop
4. Right-click shortcut → Properties → Advanced → "Run as administrator"

## 🔧 **Troubleshooting**

### **Permission Errors**
- **Always run as Administrator** for the first time
- Right-click → "Run as administrator"

### **PowerShell Execution Policy**
If tray icon doesn't work:
```cmd
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### **Python Not Found**
- Ensure Python is installed and in PATH
- Run `python --version` to verify

## 📱 **Status Indicators**

### **GUI Interface**
- 🔒 **BLOCKED**: Sites are currently blocked (focus mode)
- 🔓 **UNBLOCKED**: Sites are accessible (normal mode)

### **System Tray**
- **⚠️ Exclamation Icon**: Sites are blocked
- **ℹ️ Information Icon**: Sites are unblocked
- **Hover text**: Shows current status

## 🎮 **Quick Commands**

### **One-Click Toggle**
```cmd
python focus_net.py
```

### **Check Status**
```cmd
python focus_net.py status
```

### **Block with Timer**
```cmd
python focus_net.py block --list all --duration 25
```

## 📁 **File Descriptions**

- `focus_net_gui.bat` - Full GUI interface
- `start_focus_net_tray.vbs` - Silent tray launcher
- `focus_net_tray.ps1` - PowerShell tray script
- `Focus Net.bat` - Simple desktop shortcut
- `install.bat` - Dependency installer

## 🎉 **Enjoy Your Focus Time!**

With these tools, you can easily:
- ✅ **See status at a glance**
- ✅ **Toggle with one click**
- ✅ **Set timers easily**
- ✅ **Access from system tray**
- ✅ **Run automatically on startup**

Stay focused and productive! 🚀
