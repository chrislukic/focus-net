# Focus Net Examples

Here are some common usage patterns and scenarios for Focus Net.

## Quick Start Examples

### Block Social Media for 25 Minutes (Pomodoro Technique)
```bash
python focus_net.py block --list social --duration 25
```

### Block Gaming Sites Indefinitely
```bash
python focus_net.py block --list gaming
```

### Block Specific Sites for 1 Hour
```bash
python focus_net.py block --sites youtube.com --sites netflix.com --duration 60
```

### Block News Sites During Work Hours
```bash
python focus_net.py block --list news --duration 480  # 8 hours
```

## Advanced Usage

### Block Multiple Lists
```bash
# Block both social and gaming sites
python focus_net.py block --list social --list gaming --duration 120
```

### Custom Duration Formats
```bash
# 25 minutes
python focus_net.py block --list social --duration 25

# 2 hours (120 minutes)
python focus_net.py block --list news --duration 120

# 4 hours (240 minutes)
python focus_net.py block --list shopping --duration 240
```

### Block During Study Sessions
```bash
# Block everything except essential work sites
python focus_net.py block --list social --list gaming --list news --list shopping --duration 180
```

## Workflow Examples

### Morning Focus Session
```bash
# Block social media and news for 3 hours
python focus_net.py block --list social --list news --duration 180
```

### Deep Work Session
```bash
# Block all distractions for 4 hours
python focus_net.py block --list social --list gaming --list news --list shopping --duration 240
```

### Evening Relaxation
```bash
# Unblock everything
python focus_net.py unblock
```

## Configuration Examples

### Custom Site Lists
Edit `focus_net.toml` to add your own lists:

```toml
[sites]
work_distractions = [
    "slack.com",
    "teams.microsoft.com",
    "discord.com"
]

study_distractions = [
    "youtube.com",
    "reddit.com",
    "twitter.com",
    "instagram.com"
]

# Use your custom lists
python focus_net.py block --list work_distractions --duration 120
python focus_net.py block --list study_distractions --duration 180
```

### Disable Wildcard Expansion
```toml
[wildcards]
enabled = false
```

### Custom Subdomains
```toml
[wildcards]
enabled = true
common_subdomains = [
    "www",
    "m",
    "mobile",
    "app",
    "api",
    "cdn",
    "static"
]
```

## Platform-Specific Examples

### Windows (Run as Administrator)
```cmd
# Open Command Prompt as Administrator, then:
python focus_net.py block --list social --duration 25
```

### macOS/Linux (with sudo)
```bash
sudo python3 focus_net.py block --list social --duration 25
```

## Troubleshooting Examples

### Check Current Status
```bash
python focus_net.py status
```

### View Available Lists
```bash
python focus_net.py lists
```

### Edit Configuration
```bash
python focus_net.py edit
```

### Force Unblock
```bash
python focus_net.py unblock
```

## Integration Examples

### With Task Scheduler (Windows)
Create a batch file `focus_session.bat`:
```batch
@echo off
python focus_net.py block --list social --duration 25
```

### With Cron (Linux/macOS)
Add to crontab for automatic blocking:
```bash
# Block social media every weekday at 9 AM
0 9 * * 1-5 /usr/bin/python3 /path/to/focus_net.py block --list social --duration 480
```

### With Systemd Timer (Linux)
Create a service file for automatic unblocking:
```ini
[Unit]
Description=Unblock Focus Net sites
After=network.target

[Service]
Type=oneshot
ExecStart=/usr/bin/python3 /path/to/focus_net.py unblock
User=root

[Install]
WantedBy=multi-user.target
```

## Safety Examples

### Test Without Duration
```bash
# Block for a very short time to test
python focus_net.py block --list social --duration 1
```

### Manual Hosts File Check
```bash
# Check if Focus Net section exists
python focus_net.py status

# If needed, manually edit hosts file
# Windows: C:\Windows\System32\drivers\etc\hosts
# macOS/Linux: /etc/hosts
```

### Backup Hosts File
```bash
# Before making changes, backup your hosts file
# Windows:
copy C:\Windows\System32\drivers\etc\hosts C:\Windows\System32\drivers\etc\hosts.backup

# macOS/Linux:
sudo cp /etc/hosts /etc/hosts.backup
```
