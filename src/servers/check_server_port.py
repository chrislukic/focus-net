#!/usr/bin/env python3
"""
Check what port the blocked site server is using
"""

import os

def get_server_port():
    """Get the port number from the saved file"""
    try:
        with open('config/blocked_server_port.txt', 'r') as f:
            port = f.read().strip()
            return int(port)
    except (FileNotFoundError, ValueError):
        return None

if __name__ == "__main__":
    port = get_server_port()
    if port:
        print(f"🔒 Blocked site server is running on port {port}")
        print(f"🌐 Test URL: http://localhost:{port}")
    else:
        print("❌ Blocked site server is not running")
        print("💡 Start it with: python blocked_site_server.py")
