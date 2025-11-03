#!/usr/bin/env python3
"""
PHP Wrapper - Runs PHP files using Python's built-in HTTP server
This is a workaround for systems where PHP cannot be downloaded
"""

import sys
import os
import subprocess
import webbrowser
import time
from http.server import HTTPServer, CGIHTTPRequestHandler
from pathlib import Path

class PHPHandler(CGIHTTPRequestHandler):
    """Handler for PHP files using CGI"""
    
    def do_GET(self):
        """Handle GET requests"""
        if self.path.endswith('.php'):
            self.run_php()
        else:
            super().do_GET()
    
    def do_POST(self):
        """Handle POST requests"""
        if self.path.endswith('.php'):
            self.run_php()
        else:
            super().do_POST()
    
    def run_php(self):
        """Execute PHP file"""
        # This is a placeholder - actual PHP execution would require PHP binary
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(b"<h1>PHP Support Not Available</h1>")
        self.wfile.write(b"<p>PHP binary is not installed on this system.</p>")

def main():
    """Main entry point"""
    port = 8000
    project_dir = os.path.dirname(os.path.abspath(__file__))
    
    print("=" * 60)
    print("PHP Wrapper - Python-based PHP Server")
    print("=" * 60)
    print()
    print(f"Project directory: {project_dir}")
    print(f"Server will run on: http://localhost:{port}")
    print()
    print("Note: This is a workaround. For full functionality,")
    print("please install PHP from: https://windows.php.net/downloads/releases/")
    print()
    print("Press Ctrl+C to stop the server")
    print("=" * 60)
    print()
    
    os.chdir(project_dir)
    
    try:
        server = HTTPServer(('localhost', port), PHPHandler)
        print(f"✓ Server started on http://localhost:{port}")
        print()
        
        # Open browser
        time.sleep(1)
        webbrowser.open(f'http://localhost:{port}')
        
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n✓ Server stopped")
    except Exception as e:
        print(f"✗ Error: {e}")

if __name__ == '__main__':
    main()

