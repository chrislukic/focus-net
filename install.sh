#!/bin/bash

echo "Installing Focus Net..."
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed or not in PATH"
    echo "Please install Python 3.7+ from https://python.org"
    exit 1
fi

echo "Python found. Installing dependencies..."
pip3 install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "Error: Failed to install dependencies"
    exit 1
fi

# Make the script executable
chmod +x focus_net.py

echo
echo "Installation complete!"
echo
echo "To use Focus Net:"
echo "  python3 focus_net.py --help"
echo "  python3 focus_net.py block --list social --duration 25"
echo
echo "Note: You may need to run with sudo to modify the hosts file."
echo "  sudo python3 focus_net.py block --list social --duration 25"
echo
