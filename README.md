# Focus Net

A command-line tool for blocking/unblocking websites by editing the hosts file. Perfect for staying focused during work sessions or study time.

## 🗂️ Project Structure

```
focus-net/
├── src/                    # Source code
│   ├── core/              # Core functionality
│   │   ├── focus_net.py   # Main application
│   │   ├── dns_proxy.py   # DNS proxy functionality
│   │   └── test_focus_net.py
│   ├── servers/           # Blocking servers
│   │   ├── blocked_site_server.py
│   │   ├── blocked_site_server_https.py
│   │   └── check_server_port.py
│   ├── gui/               # GUI components
│   │   └── focus_net_gui.bat
│   └── tray/              # System tray functionality
│       ├── focus_net_tray.ps1
│       ├── focus_net_tray_simple.ps1
│       └── focus_net_tray_debug.ps1
├── scripts/               # Automation scripts
│   ├── windows/           # Windows-specific scripts
│   │   ├── *.vbs         # VBS launchers
│   │   └── start_focus_net_tray_admin.ps1
│   └── testing/          # Testing scripts
│       └── test_*.ps1
├── config/               # Configuration files
│   ├── focus_net.toml    # Main configuration
│   └── blocked_server_port.txt
├── docs/                 # Documentation
│   ├── README.md
│   ├── WINDOWS_SETUP.md
│   ├── examples.md
│   └── SOLUTIONS_COMPARISON.md
├── browser_extension/    # Browser extension (if any)
├── focus_net.py         # Main entry point
├── requirements.txt     # Python dependencies
├── setup.py            # Installation script
├── install.bat         # Windows installer
└── install.sh          # Linux/macOS installer
```

## Features

- ✅ **Idempotent hosts file editing** - Uses clearly marked BEGIN/END sections
- ✅ **Timed sessions** - Auto-unblock after specified duration (e.g., `--duration 25m`)
- ✅ **Cross-platform DNS cache flushing** - Works on Windows, macOS, and Linux
- ✅ **TOML configuration** - Organize sites into lists with optional wildcard expansion
- ✅ **Permission detection** - Helpful hints when admin privileges are needed
- ✅ **Safe operation** - Won't trample other custom hosts entries

## Installation

1. **Clone or download** this repository
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Make executable** (Linux/macOS):
   ```bash
   chmod +x focus_net.py
   ```

## Quick Start

### First Run
On first run, Focus Net will create a default configuration file (`config/focus_net.toml`) with predefined site lists.

### Basic Usage

**Block social media for 25 minutes:**
```bash
python focus_net.py block --list social --duration 25
```

**Block specific sites:**
```bash
python focus_net.py block --sites facebook.com --sites twitter.com --duration 30
```

**Unblock all sites:**
```bash
python focus_net.py unblock
```

**Check status:**
```bash
python focus_net.py status
```

## Commands

### `block`
Block websites with various options:

```bash
python focus_net.py block [OPTIONS]
```

**Options:**
- `--list, -l TEXT` - Block sites from a predefined list
- `--sites, -s TEXT` - Block specific sites (can be used multiple times)
- `--duration, -d INTEGER` - Block for specified minutes
- `--config, -c TEXT` - Use custom configuration file (default: config/focus_net.toml)

**Examples:**
```bash
# Block social sites for 25 minutes
python focus_net.py block --list social --duration 25

# Block gaming sites indefinitely
python focus_net.py block --list gaming

# Block specific sites for 1 hour
python focus_net.py block --sites youtube.com --sites netflix.com --duration 60
```

### `unblock`
Remove all Focus Net blocks:

```bash
python focus_net.py unblock
```

### `status`
Check if sites are currently blocked:

```bash
python focus_net.py status
```

### `lists`
Show available site lists and their contents:

```bash
python focus_net.py lists
```

### `edit`
Open the configuration file in your default editor:

```bash
python focus_net.py edit
```

## Advanced Usage

### System Tray (Windows)
For persistent blocking with system tray access:

```bash
# Run the tray version
scripts/windows/start_focus_net_tray.vbs

# Or use PowerShell directly
powershell.exe -ExecutionPolicy Bypass -File src/tray/focus_net_tray.ps1
```

### GUI Version (Windows)
For a graphical interface:

```bash
src/gui/focus_net_gui.bat
```

### Testing
Run tests to verify functionality:

```bash
# Test blocking functionality
scripts/testing/test_blocking.ps1

# Test simple blocking
scripts/testing/test_blocking_simple.ps1
```

## Configuration

The configuration file (`config/focus_net.toml`) allows you to organize sites into lists and configure wildcard expansion:

```toml
[sites]
social = [
    "facebook.com",
    "twitter.com",
    "instagram.com",
    "tiktok.com",
    "youtube.com",
    "reddit.com"
]
news = [
    "news.ycombinator.com",
    "techcrunch.com",
    "theverge.com"
]
gaming = [
    "steam.com",
    "epicgames.com",
    "roblox.com"
]

[wildcards]
enabled = true
common_subdomains = [
    "www",
    "m",
    "mobile",
    "app",
    "api"
]
```

### Wildcard Expansion

When enabled, Focus Net automatically expands domains with common subdomains. For example, blocking `facebook.com` will also block:
- `www.facebook.com`
- `m.facebook.com`
- `mobile.facebook.com`
- `app.facebook.com`
- `api.facebook.com`

## How It Works

1. **Hosts File Editing**: Focus Net adds entries to your system's hosts file within clearly marked sections:
   ```
   # FOCUS_NET_BEGIN
   # Focus Net blocked sites - 2024-01-15 14:30:00
   127.0.0.1 facebook.com
   ::1 facebook.com
   127.0.0.1 twitter.com
   ::1 twitter.com
   # FOCUS_NET_END
   ```

2. **DNS Cache Flushing**: After blocking/unblocking, it flushes the DNS cache to ensure changes take effect immediately.

3. **Timed Sessions**: Uses background threads to automatically unblock sites after the specified duration.

## Platform Support

### Windows
- Hosts file: `C:\Windows\System32\drivers\etc\hosts`
- DNS flush: `ipconfig /flushdns`
- **Note**: Run as Administrator for hosts file access

### macOS
- Hosts file: `/etc/hosts`
- DNS flush: `dscacheutil -flushcache` + `killall -HUP mDNSResponder`
- **Note**: May need `sudo` for hosts file access

### Linux
- Hosts file: `/etc/hosts`
- DNS flush: Multiple methods attempted (`systemd-resolved`, `network-manager`, `nscd`)
- **Note**: May need `sudo` for hosts file access

## Troubleshooting

### Permission Denied
If you get permission errors, run with administrator privileges:

**Windows:**
- Right-click Command Prompt/PowerShell → "Run as administrator"

**macOS/Linux:**
```bash
sudo python focus_net.py block --list social --duration 25
```

### Sites Still Accessible
1. Check if DNS cache was flushed: `python focus_net.py status`
2. Try manually flushing DNS cache for your OS
3. Restart your browser
4. Check if the site is using a different domain or CDN

### Timer Not Working
- Ensure you're not closing the terminal while a timer is running
- For long sessions, consider using `nohup` or running in a screen/tmux session

## Safety Features

- **Idempotent operations**: Running the same command multiple times is safe
- **Preserves existing hosts entries**: Only modifies the Focus Net section
- **Clear markers**: Easy to identify and remove Focus Net entries manually if needed
- **Permission checks**: Helpful error messages when admin access is required

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve Focus Net!

## License

This project is open source. Feel free to use and modify as needed.
