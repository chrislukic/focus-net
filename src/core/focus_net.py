#!/usr/bin/env python3
"""
Focus Net - A command-line tool for blocking/unblocking websites by editing the hosts file.
Supports timed sessions, DNS cache flushing, and TOML configuration.
"""

import os
import sys
import time
import subprocess
import platform
import threading
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Optional, Set
import click
import toml
import psutil


class HostsFileManager:
    """Manages the system hosts file with focus net sections."""
    
    def __init__(self):
        self.hosts_path = self._get_hosts_path()
        self.begin_marker = "# FOCUS_NET_BEGIN"
        self.end_marker = "# FOCUS_NET_END"
    
    def _get_hosts_path(self) -> Path:
        """Get the hosts file path for the current OS."""
        system = platform.system().lower()
        if system == "windows":
            return Path(r"C:\Windows\System32\drivers\etc\hosts")
        elif system == "darwin":  # macOS
            return Path("/etc/hosts")
        else:  # Linux and others
            return Path("/etc/hosts")
    
    def _read_hosts_file(self) -> List[str]:
        """Read the hosts file and return lines as a list."""
        try:
            with open(self.hosts_path, 'r', encoding='utf-8') as f:
                return f.readlines()
        except PermissionError:
            click.echo(f"❌ Permission denied reading {self.hosts_path}")
            click.echo("💡 Try running with administrator/sudo privileges")
            sys.exit(1)
        except FileNotFoundError:
            click.echo(f"❌ Hosts file not found at {self.hosts_path}")
            sys.exit(1)
    
    def _write_hosts_file(self, lines: List[str]):
        """Write lines to the hosts file."""
        try:
            with open(self.hosts_path, 'w', encoding='utf-8') as f:
                f.writelines(lines)
        except PermissionError:
            click.echo(f"❌ Permission denied writing to {self.hosts_path}")
            click.echo("💡 Try running with administrator/sudo privileges")
            sys.exit(1)
    
    def _find_focus_net_section(self, lines: List[str]) -> tuple[int, int]:
        """Find the start and end indices of the focus net section."""
        start_idx = -1
        end_idx = -1
        
        for i, line in enumerate(lines):
            if line.strip() == self.begin_marker:
                start_idx = i
            elif line.strip() == self.end_marker:
                end_idx = i
                break
        
        return start_idx, end_idx
    
    def block_sites(self, domains: List[str], server_port: int = 8081):
        """Block the specified domains by adding them to the hosts file."""
        lines = self._read_hosts_file()
        start_idx, end_idx = self._find_focus_net_section(lines)
        
        # Create the new focus net section
        new_section = [self.begin_marker + "\n"]
        new_section.append(f"# Focus Net blocked sites - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        new_section.append(f"# Server port: {server_port}\n")
        for domain in domains:
            # Redirect to localhost with specific port for friendly blocking message
            new_section.append(f"127.0.0.1 {domain}\n")
            new_section.append(f"::1 {domain}\n")
        new_section.append(self.end_marker + "\n")
        
        if start_idx != -1 and end_idx != -1:
            # Replace existing section
            lines[start_idx:end_idx + 1] = new_section
        else:
            # Add new section at the end
            lines.extend(new_section)
        
        self._write_hosts_file(lines)
        click.echo(f"✅ Blocked {len(domains)} domains")
        click.echo(f"🌐 Sites will redirect to http://localhost:{server_port} for friendly blocking message")
    
    def unblock_sites(self):
        """Remove the focus net section from the hosts file."""
        lines = self._read_hosts_file()
        start_idx, end_idx = self._find_focus_net_section(lines)
        
        if start_idx != -1 and end_idx != -1:
            lines[start_idx:end_idx + 1] = []
            self._write_hosts_file(lines)
            click.echo("✅ Unblocked all focus net sites")
        else:
            click.echo("ℹ️  No focus net section found in hosts file")
    
    def is_blocked(self) -> bool:
        """Check if sites are currently blocked."""
        lines = self._read_hosts_file()
        start_idx, end_idx = self._find_focus_net_section(lines)
        return start_idx != -1 and end_idx != -1


class DNSCacheManager:
    """Manages DNS cache flushing for different operating systems."""
    
    def flush_dns_cache(self):
        """Flush DNS cache for the current operating system."""
        system = platform.system().lower()
        
        try:
            if system == "windows":
                subprocess.run(["ipconfig", "/flushdns"], 
                             capture_output=True, check=True, shell=True)
                click.echo("✅ Flushed Windows DNS cache")
            elif system == "darwin":  # macOS
                subprocess.run(["sudo", "dscacheutil", "-flushcache"], 
                             capture_output=True, check=True)
                subprocess.run(["sudo", "killall", "-HUP", "mDNSResponder"], 
                             capture_output=True, check=True)
                click.echo("✅ Flushed macOS DNS cache")
            else:  # Linux
                # Try different methods for different Linux distributions
                methods = [
                    ["sudo", "systemctl", "restart", "systemd-resolved"],
                    ["sudo", "service", "network-manager", "restart"],
                    ["sudo", "nscd", "-i", "hosts"]
                ]
                
                for method in methods:
                    try:
                        subprocess.run(method, capture_output=True, check=True)
                        click.echo(f"✅ Flushed DNS cache using {' '.join(method)}")
                        break
                    except (subprocess.CalledProcessError, FileNotFoundError):
                        continue
                else:
                    click.echo("⚠️  Could not flush DNS cache automatically")
        except subprocess.CalledProcessError:
            click.echo("⚠️  Failed to flush DNS cache (may need admin privileges)")


class ConfigManager:
    """Manages TOML configuration file for site lists."""
    
    def __init__(self, config_path: str = "config/focus_net.toml"):
        self.config_path = Path(config_path)
    
    def load_config(self) -> dict:
        """Load configuration from TOML file."""
        if not self.config_path.exists():
            return self._create_default_config()
        
        try:
            with open(self.config_path, 'r') as f:
                return toml.load(f)
        except Exception as e:
            click.echo(f"❌ Error loading config: {e}")
            return self._create_default_config()
    
    def _create_default_config(self) -> dict:
        """Create a default configuration."""
        config = {
            "sites": {
                "social": [
                    "facebook.com",
                    "twitter.com",
                    "instagram.com",
                    "tiktok.com",
                    "youtube.com",
                    "reddit.com"
                ],
                "news": [
                    "news.ycombinator.com",
                    "techcrunch.com",
                    "theverge.com"
                ],
                "gaming": [
                    "steam.com",
                    "epicgames.com",
                    "roblox.com"
                ]
            },
            "wildcards": {
                "enabled": True,
                "common_subdomains": [
                    "www",
                    "m",
                    "mobile",
                    "app",
                    "api"
                ]
            }
        }
        
        self.save_config(config)
        return config
    
    def save_config(self, config: dict):
        """Save configuration to TOML file."""
        try:
            with open(self.config_path, 'w') as f:
                toml.dump(config, f)
        except Exception as e:
            click.echo(f"❌ Error saving config: {e}")
    
    def expand_wildcards(self, domains: List[str], config: dict) -> List[str]:
        """Expand domains with wildcards if enabled."""
        if not config.get("wildcards", {}).get("enabled", False):
            return domains
        
        expanded = []
        common_subdomains = config["wildcards"]["common_subdomains"]
        
        for domain in domains:
            expanded.append(domain)
            for subdomain in common_subdomains:
                expanded.append(f"{subdomain}.{domain}")
        
        return list(set(expanded))  # Remove duplicates


class Timer:
    """Manages timed blocking sessions."""
    
    def __init__(self, duration_minutes: int, callback):
        self.duration = duration_minutes * 60  # Convert to seconds
        self.callback = callback
        self.timer_thread = None
        self.start_time = None
    
    def start(self):
        """Start the timer."""
        self.start_time = time.time()
        self.timer_thread = threading.Timer(self.duration, self.callback)
        self.timer_thread.start()
        
        end_time = datetime.now() + timedelta(seconds=self.duration)
        click.echo(f"⏰ Timer started - will unblock at {end_time.strftime('%H:%M:%S')}")
    
    def stop(self):
        """Stop the timer."""
        if self.timer_thread:
            self.timer_thread.cancel()
            self.timer_thread = None
            click.echo("⏹️  Timer stopped")


# Global timer instance
current_timer: Optional[Timer] = None


def unblock_and_stop_timer():
    """Callback function for timer to unblock sites."""
    global current_timer
    hosts_manager = HostsFileManager()
    dns_manager = DNSCacheManager()
    
    hosts_manager.unblock_sites()
    dns_manager.flush_dns_cache()
    click.echo("⏰ Timer finished - sites unblocked")
    current_timer = None


@click.group(invoke_without_command=True)
@click.pass_context
def cli(ctx):
    """Focus Net - Block distracting websites to stay focused."""
    if ctx.invoked_subcommand is None:
        # No subcommand provided, toggle block/unblock for all sites
        toggle_all_sites()


def toggle_all_sites():
    """Toggle between blocking and unblocking all sites."""
    hosts_manager = HostsFileManager()
    dns_manager = DNSCacheManager()
    
    if hosts_manager.is_blocked():
        # Currently blocked, so unblock
        hosts_manager.unblock_sites()
        dns_manager.flush_dns_cache()
        click.echo("🔓 Unblocked all sites")
    else:
        # Currently unblocked, so block all sites
        config_manager = ConfigManager()
        config_data = config_manager.load_config()
        
        # Get all sites from the 'all' category
        if 'all' in config_data.get('sites', {}):
            domains_to_block = config_data['sites']['all']
            # Expand wildcards
            domains_to_block = config_manager.expand_wildcards(domains_to_block, config_data)
            
            # Get server port from file if available, otherwise use default
            server_port = 8081
            try:
                port_file = Path("blocked_server_port.txt")
                if port_file.exists():
                    with open(port_file, 'r') as f:
                        server_port = int(f.read().strip())
            except (ValueError, FileNotFoundError):
                pass  # Use default port
            
            hosts_manager.block_sites(domains_to_block, server_port)
            dns_manager.flush_dns_cache()
            click.echo(f"🔒 Blocked all {len(domains_to_block)} sites")
        else:
            click.echo("❌ No 'all' category found in configuration")
            sys.exit(1)


@cli.command()
@click.option('--list', '-l', 'list_name', help='Block sites from a specific list')
@click.option('--sites', '-s', multiple=True, help='Block specific sites')
@click.option('--duration', '-d', type=int, help='Block for specified minutes')
@click.option('--config', '-c', default='config/focus_net.toml', help='Configuration file path')
def block(list_name, sites, duration, config):
    """Block websites."""
    global current_timer
    
    config_manager = ConfigManager(config)
    hosts_manager = HostsFileManager()
    dns_manager = DNSCacheManager()
    
    # Load configuration
    config_data = config_manager.load_config()
    
    # Determine which sites to block
    domains_to_block = []
    
    if sites:
        domains_to_block.extend(sites)
    
    if list_name:
        if list_name in config_data.get("sites", {}):
            domains_to_block.extend(config_data["sites"][list_name])
        else:
            available_lists = list(config_data.get("sites", {}).keys())
            click.echo(f"❌ List '{list_name}' not found. Available lists: {', '.join(available_lists)}")
            sys.exit(1)
    
    if not domains_to_block:
        click.echo("❌ No sites specified. Use --list or --sites options.")
        sys.exit(1)
    
    # Expand wildcards
    domains_to_block = config_manager.expand_wildcards(domains_to_block, config_data)
    
    # Get server port from file if available, otherwise use default
    server_port = 8081
    try:
        port_file = Path("config/blocked_server_port.txt")
        if port_file.exists():
            with open(port_file, 'r') as f:
                server_port = int(f.read().strip())
    except (ValueError, FileNotFoundError):
        pass  # Use default port
    
    # Block sites
    hosts_manager.block_sites(domains_to_block, server_port)
    dns_manager.flush_dns_cache()
    
    # Start timer if duration specified
    if duration:
        current_timer = Timer(duration, unblock_and_stop_timer)
        current_timer.start()


@cli.command()
def unblock():
    """Unblock all websites."""
    global current_timer
    
    hosts_manager = HostsFileManager()
    dns_manager = DNSCacheManager()
    
    # Stop timer if running
    if current_timer:
        current_timer.stop()
        current_timer = None
    
    hosts_manager.unblock_sites()
    dns_manager.flush_dns_cache()


@cli.command()
def status():
    """Show current blocking status."""
    hosts_manager = HostsFileManager()
    
    if hosts_manager.is_blocked():
        click.echo("🔒 Sites are currently blocked")
    else:
        click.echo("🔓 Sites are not blocked")


@cli.command()
@click.option('--config', '-c', default='config/focus_net.toml', help='Configuration file path')
def lists(config):
    """Show available site lists."""
    config_manager = ConfigManager(config)
    config_data = config_manager.load_config()
    
    click.echo("Available site lists:")
    for list_name, sites in config_data.get("sites", {}).items():
        click.echo(f"  {list_name}: {len(sites)} sites")
        for site in sites:
            click.echo(f"    - {site}")


@cli.command()
@click.option('--config', '-c', default='config/focus_net.toml', help='Configuration file path')
def edit(config):
    """Edit the configuration file."""
    config_manager = ConfigManager(config)
    
    # Ensure config exists
    config_manager.load_config()
    
    # Open config file in default editor
    try:
        if platform.system().lower() == "windows":
            os.startfile(config_manager.config_path)
        else:
            subprocess.run([os.environ.get('EDITOR', 'nano'), str(config_manager.config_path)])
    except Exception as e:
        click.echo(f"❌ Could not open editor: {e}")
        click.echo(f"📝 Edit the file manually: {config_manager.config_path}")


if __name__ == '__main__':
    cli()
