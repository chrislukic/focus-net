#!/usr/bin/env python3
"""
HTTPS server that displays a "Site Blocked" message
This version uses SSL to avoid browser certificate warnings
"""

import http.server
import socketserver
import ssl
import os
import socket
from pathlib import Path
from datetime import datetime

def get_blocked_html(domain, time_str, port):
    """Generate the HTML content for the blocked site page"""
    return f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Site Blocked - Focus Net</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            margin: 0;
            padding: 0;
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
        }}
        .container {{
            text-align: center;
            background: rgba(255, 255, 255, 0.1);
            padding: 3rem;
            border-radius: 20px;
            backdrop-filter: blur(10px);
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
            max-width: 500px;
            margin: 20px;
        }}
        .icon {{
            font-size: 4rem;
            margin-bottom: 1rem;
        }}
        h1 {{
            margin: 0 0 1rem 0;
            font-size: 2.5rem;
            font-weight: 300;
        }}
        p {{
            margin: 0 0 2rem 0;
            font-size: 1.2rem;
            opacity: 0.9;
            line-height: 1.6;
        }}
        .status {{
            background: rgba(255, 255, 255, 0.2);
            padding: 1rem;
            border-radius: 10px;
            margin: 1rem 0;
            font-family: monospace;
            font-size: 0.9rem;
        }}
        .button {{
            background: rgba(255, 255, 255, 0.2);
            color: white;
            border: 2px solid rgba(255, 255, 255, 0.3);
            padding: 12px 24px;
            border-radius: 25px;
            text-decoration: none;
            display: inline-block;
            margin: 10px;
            transition: all 0.3s ease;
            cursor: pointer;
        }}
        .button:hover {{
            background: rgba(255, 255, 255, 0.3);
            transform: translateY(-2px);
        }}
        .footer {{
            margin-top: 2rem;
            font-size: 0.9rem;
            opacity: 0.7;
        }}
        .success {{
            background: rgba(40, 167, 69, 0.2);
            border: 1px solid rgba(40, 167, 69, 0.3);
            padding: 1rem;
            border-radius: 10px;
            margin: 1rem 0;
            font-size: 0.9rem;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="icon">🔒</div>
        <h1>Site Blocked</h1>
        <p>This site has been blocked by Focus Net to help you stay focused and productive.</p>
        
        <div class="status">
            <strong>Blocked Domain:</strong> {domain}<br>
            <strong>Time:</strong> {time_str}<br>
            <strong>Status:</strong> Focus Mode Active
        </div>
        
        <div class="success">
            <strong>✅ Success!</strong> This is a secure HTTPS connection. 
            No more "connection not private" warnings!
        </div>
        
        <p>To unblock sites, use the Focus Net tray icon or run: <code>python focus_net.py</code></p>
        
        <a href="https://localhost:{port}" class="button">Refresh</a>
        <a href="https://localhost:{port}/status" class="button">Check Status</a>
        
        <div class="footer">
            Focus Net - Stay focused, stay productive
        </div>
    </div>
</body>
</html>
"""

class BlockedSiteHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        self.server_port = kwargs.pop('server_port', 8443)
        super().__init__(*args, **kwargs)
    
    def do_GET(self):
        if self.path == '/':
            # Show the main blocked page
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            
            domain = self.headers.get('Host', 'unknown')
            time_str = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
            html = get_blocked_html(domain, time_str, self.server_port)
            self.wfile.write(html.encode())
            
        elif self.path == '/status':
            # Show current blocking status
            self.send_response(200)
            self.send_header('Content-type', 'text/plain')
            self.end_headers()
            
            try:
                import subprocess
                result = subprocess.run(['python', 'focus_net.py', 'status'], 
                                      capture_output=True, text=True, timeout=5)
                status = result.stdout.strip()
                self.wfile.write(f"Focus Net Status:\n{status}".encode())
            except:
                self.wfile.write(b"Could not check status")
                
        else:
            # For any other path, redirect to the main blocked page
            self.send_response(302)
            self.send_header('Location', '/')
            self.end_headers()

def create_self_signed_cert():
    """Create a self-signed certificate for HTTPS"""
    cert_file = "focus_net_cert.pem"
    key_file = "focus_net_key.pem"
    
    if os.path.exists(cert_file) and os.path.exists(key_file):
        return cert_file, key_file
    
    print("🔐 Creating self-signed certificate...")
    
    # Create certificate using OpenSSL
    try:
        import subprocess
        
        # Generate private key
        subprocess.run([
            "openssl", "genrsa", "-out", key_file, "2048"
        ], check=True, capture_output=True)
        
        # Generate certificate
        subprocess.run([
            "openssl", "req", "-new", "-x509", "-key", key_file,
            "-out", cert_file, "-days", "365", "-subj",
            "/C=US/ST=State/L=City/O=Focus Net/CN=localhost"
        ], check=True, capture_output=True)
        
        print("✅ Certificate created successfully")
        return cert_file, key_file
        
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ OpenSSL not found. Creating basic certificate...")
        
        # Fallback: Create a basic certificate using Python
        from cryptography import x509
        from cryptography.x509.oid import NameOID
        from cryptography.hazmat.primitives import hashes, serialization
        from cryptography.hazmat.primitives.asymmetric import rsa
        from datetime import datetime, timedelta
        
        # Generate private key
        private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048,
        )
        
        # Create certificate
        subject = issuer = x509.Name([
            x509.NameAttribute(NameOID.COUNTRY_NAME, "US"),
            x509.NameAttribute(NameOID.STATE_OR_PROVINCE_NAME, "State"),
            x509.NameAttribute(NameOID.LOCALITY_NAME, "City"),
            x509.NameAttribute(NameOID.ORGANIZATION_NAME, "Focus Net"),
            x509.NameAttribute(NameOID.COMMON_NAME, "localhost"),
        ])
        
        cert = x509.CertificateBuilder().subject_name(
            subject
        ).issuer_name(
            issuer
        ).public_key(
            private_key.public_key()
        ).serial_number(
            x509.random_serial_number()
        ).not_valid_before(
            datetime.utcnow()
        ).not_valid_after(
            datetime.utcnow() + timedelta(days=365)
        ).add_extension(
            x509.SubjectAlternativeName([
                x509.DNSName("localhost"),
                x509.IPAddress("127.0.0.1"),
            ]),
            critical=False,
        ).sign(private_key, hashes.SHA256())
        
        # Save certificate and key
        with open(cert_file, "wb") as f:
            f.write(cert.public_bytes(serialization.Encoding.PEM))
        
        with open(key_file, "wb") as f:
            f.write(private_key.private_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PrivateFormat.PKCS8,
                encryption_algorithm=serialization.NoEncryption()
            ))
        
        print("✅ Certificate created successfully")
        return cert_file, key_file

def find_available_port(start_port=8443, max_attempts=10):
    """Find an available port starting from start_port"""
    for port in range(start_port, start_port + max_attempts):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.bind(('localhost', port))
                return port
        except OSError:
            continue
    return None

def start_https_server(port=None):
    """Start the HTTPS blocked site server"""
    if port is None:
        port = find_available_port()
        if port is None:
            print("❌ Could not find an available port")
            return None
    
    try:
        # Create certificate
        cert_file, key_file = create_self_signed_cert()
        
        # Create a custom handler class with the port
        class PortSpecificHandler(BlockedSiteHandler):
            def __init__(self, *args, **kwargs):
                kwargs['server_port'] = port
                super().__init__(*args, **kwargs)
        
        # Create HTTP server
        with socketserver.TCPServer(("", port), PortSpecificHandler) as httpd:
            # Wrap with SSL
            context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
            context.load_cert_chain(cert_file, key_file)
            httpd.socket = context.wrap_socket(httpd.socket, server_side=True)
            
            print(f"🔒 HTTPS blocked site server running on port {port}")
            print(f"🔐 Using SSL certificate for secure connections")
            print(f"🌐 You can test it by visiting: https://localhost:{port}")
            print(f"💡 First visit may show a certificate warning - click 'Advanced' then 'Proceed'")
            print(f"💡 This port won't interfere with common development ports")
            print(f"⏹️  Press Ctrl+C to stop the server")
            
            # Save the port to a file so other scripts can find it
            with open('config/blocked_server_port.txt', 'w') as f:
                f.write(str(port))
            
            httpd.serve_forever()
            
    except OSError as e:
        if e.errno == 13:  # Permission denied
            print(f"❌ Error: Port {port} requires administrator privileges")
            print(f"💡 Try running with admin privileges or use a different port")
        else:
            print(f"❌ Error starting server: {e}")
    except KeyboardInterrupt:
        print(f"\n🛑 Server stopped")
        # Clean up the port file
        try:
            os.remove('config/blocked_server_port.txt')
        except:
            pass

if __name__ == "__main__":
    import sys
    
    # Default to auto-find port, but allow override
    port = None
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except ValueError:
            print("Invalid port number")
            sys.exit(1)
    
    start_https_server(port)
