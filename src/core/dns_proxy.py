#!/usr/bin/env python3
"""
DNS Proxy for Focus Net
Redirects blocked domains to our local server
"""

import socket
import threading
import struct
import time
from pathlib import Path

class DNSProxy:
    def __init__(self, port=53, server_port=8081):
        self.port = port
        self.server_port = server_port
        self.blocked_domains = set()
        self.load_blocked_domains()
    
    def load_blocked_domains(self):
        """Load blocked domains from Focus Net configuration"""
        try:
            import toml
            config = toml.load('config/focus_net.toml')
            for category, domains in config.get('sites', {}).items():
                self.blocked_domains.update(domains)
        except:
            # Fallback to common social sites
            self.blocked_domains = {
                'facebook.com', 'twitter.com', 'instagram.com',
                'tiktok.com', 'youtube.com', 'reddit.com'
            }
    
    def is_blocked(self, domain):
        """Check if a domain is blocked"""
        return any(domain.endswith('.' + blocked) or domain == blocked 
                  for blocked in self.blocked_domains)
    
    def create_dns_response(self, query_data, ip_address):
        """Create a DNS response packet"""
        # Extract the query from the request
        query_section = query_data[12:]
        
        # Create response header
        response = struct.pack('!HHHHHH', 
            query_data[0:2],  # ID
            0x8180,           # Flags (response, no error)
            1,                # Questions
            1,                # Answers
            0,                # Authority
            0                 # Additional
        )
        
        # Add query section
        response += query_section
        
        # Add answer section
        response += struct.pack('!B', 0xC0)  # Name pointer
        response += struct.pack('!B', 0x0C)  # Offset to query name
        response += struct.pack('!HH', 1, 1)  # Type A, Class IN
        response += struct.pack('!I', 300)    # TTL (5 minutes)
        response += struct.pack('!H', 4)      # Data length
        response += socket.inet_aton(ip_address)  # IP address
        
        return response
    
    def handle_dns_request(self, data, addr):
        """Handle a DNS request"""
        try:
            # Parse the query
            if len(data) < 12:
                return
            
            # Extract domain name
            domain = ""
            pos = 12
            while pos < len(data) and data[pos] != 0:
                length = data[pos]
                pos += 1
                if pos + length <= len(data):
                    domain += data[pos:pos + length].decode('ascii') + "."
                    pos += length
            
            domain = domain.rstrip('.')
            
            if self.is_blocked(domain):
                # Return localhost for blocked domains
                response = self.create_dns_response(data, "127.0.0.1")
                return response
            else:
                # Forward to real DNS server
                return self.forward_to_dns(data)
                
        except Exception as e:
            print(f"Error handling DNS request: {e}")
            return None
    
    def forward_to_dns(self, data):
        """Forward request to real DNS server"""
        try:
            # Use Google DNS
            dns_server = "8.8.8.8"
            dns_port = 53
            
            sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            sock.settimeout(5)
            sock.sendto(data, (dns_server, dns_port))
            response, _ = sock.recvfrom(512)
            sock.close()
            return response
        except:
            return None
    
    def start(self):
        """Start the DNS proxy server"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            sock.bind(('127.0.0.1', self.port))
            
            print(f"🔒 DNS Proxy running on port {self.port}")
            print(f"🌐 Blocked domains will resolve to localhost")
            print(f"📝 Make sure to set your DNS to 127.0.0.1")
            print(f"⏹️  Press Ctrl+C to stop")
            
            while True:
                data, addr = sock.recvfrom(512)
                response = self.handle_dns_request(data, addr)
                if response:
                    sock.sendto(response, addr)
                    
        except PermissionError:
            print(f"❌ Error: Port {self.port} requires administrator privileges")
            print(f"💡 Try running with admin privileges")
        except KeyboardInterrupt:
            print(f"\n🛑 DNS Proxy stopped")
        finally:
            sock.close()

if __name__ == "__main__":
    import sys
    
    port = 53
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except ValueError:
            print("Invalid port number")
            sys.exit(1)
    
    proxy = DNSProxy(port)
    proxy.start()
