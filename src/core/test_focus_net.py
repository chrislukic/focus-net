#!/usr/bin/env python3
"""
Test script for Focus Net functionality.
This script tests the core components without actually modifying the hosts file.
"""

import sys
import os
from pathlib import Path

# Add the current directory to Python path to import focus_net
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from focus_net import HostsFileManager, ConfigManager, DNSCacheManager


def test_config_manager():
    """Test the configuration manager functionality."""
    print("🧪 Testing ConfigManager...")
    
    config_manager = ConfigManager("test_config.toml")
    
    # Test loading default config
    config = config_manager.load_config()
    assert "sites" in config, "Default config should have 'sites' section"
    assert "wildcards" in config, "Default config should have 'wildcards' section"
    
    # Test wildcard expansion
    domains = ["facebook.com", "twitter.com"]
    expanded = config_manager.expand_wildcards(domains, config)
    
    # Should have original domains plus subdomains
    assert len(expanded) > len(domains), "Wildcard expansion should add more domains"
    assert "www.facebook.com" in expanded, "Should include www subdomain"
    
    print("✅ ConfigManager tests passed")
    
    # Clean up test file
    if Path("test_config.toml").exists():
        Path("test_config.toml").unlink()


def test_hosts_file_manager():
    """Test the hosts file manager functionality."""
    print("🧪 Testing HostsFileManager...")
    
    hosts_manager = HostsFileManager()
    
    # Test hosts file path detection
    hosts_path = hosts_manager.hosts_path
    assert hosts_path.exists() or str(hosts_path).startswith("C:\\"), "Hosts path should be valid"
    
    # Test section finding (without modifying file)
    test_lines = [
        "127.0.0.1 localhost\n",
        "# FOCUS_NET_BEGIN\n",
        "127.0.0.1 test.com\n",
        "# FOCUS_NET_END\n",
        "192.168.1.1 router\n"
    ]
    
    start_idx, end_idx = hosts_manager._find_focus_net_section(test_lines)
    assert start_idx == 1, "Should find begin marker at index 1"
    assert end_idx == 3, "Should find end marker at index 3"
    
    # Test with no section
    test_lines_no_section = [
        "127.0.0.1 localhost\n",
        "192.168.1.1 router\n"
    ]
    
    start_idx, end_idx = hosts_manager._find_focus_net_section(test_lines_no_section)
    assert start_idx == -1, "Should not find begin marker"
    assert end_idx == -1, "Should not find end marker"
    
    print("✅ HostsFileManager tests passed")


def test_dns_cache_manager():
    """Test the DNS cache manager functionality."""
    print("🧪 Testing DNSCacheManager...")
    
    dns_manager = DNSCacheManager()
    
    # Just test that the class can be instantiated
    # Actual flushing requires admin privileges
    print("✅ DNSCacheManager instantiation successful")


def run_all_tests():
    """Run all tests."""
    print("🚀 Running Focus Net tests...\n")
    
    try:
        test_config_manager()
        test_hosts_file_manager()
        test_dns_cache_manager()
        
        print("\n🎉 All tests passed!")
        print("\n📝 To use Focus Net:")
        print("   python focus_net.py --help")
        print("   python focus_net.py block --list social --duration 25")
        
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    run_all_tests()
