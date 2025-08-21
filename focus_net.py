#!/usr/bin/env python3
"""
Focus Net - Main Entry Point
A command-line tool for blocking/unblocking websites by editing the hosts file.
"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# Import the main focus_net module
from src.core.focus_net import cli

if __name__ == "__main__":
    cli()
