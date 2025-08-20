#!/usr/bin/env python3
"""
Setup script for Focus Net
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="focus-net",
    version="1.0.0",
    author="Focus Net Team",
    description="A command-line tool for blocking/unblocking websites by editing the hosts file",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/chrislukic/focus-net",
    py_modules=["focus_net"],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Internet :: WWW/HTTP",
        "Topic :: System :: Networking",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.7",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "focus-net=focus_net:cli",
        ],
    },
    keywords="productivity, focus, website-blocker, hosts-file, distraction-free",
    project_urls={
        "Bug Reports": "https://github.com/chrislukic/focus-net/issues",
        "Source": "https://github.com/chrislukic/focus-net",
    },
)
