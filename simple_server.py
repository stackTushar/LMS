#!/usr/bin/env python3
"""
Simple LMS Server - Minimal HTTP server for the Library Management System
"""

import os
import sys
from http.server import HTTPServer, SimpleHTTPRequestHandler
import webbrowser
import time

class SimpleHandler(SimpleHTTPRequestHandler):
    """Simple HTTP handler"""
    
    def do_GET(self):
        """Handle GET requests"""
        # Serve index.php as index.html
        if self.path == '/' or self.path == '/index.php':
            self.path = '/index.html'
        
        # Serve admin pages
        if self.path == '/admin/' or self.path == '/admin/index.php':
            self.path = '/admin/index.html'
        
        # Serve signup page
        if self.path == '/signup.php':
            self.path = '/signup.html'
        
        # Serve static files
        try:
            super().do_GET()
        except Exception as e:
            print(f"Error: {e}")
    
    def log_message(self, format, *args):
        """Log messages"""
        print(f"[{self.log_date_time_string()}] {format % args}")

def main():
    """Main entry point"""
    port = 8000
    project_dir = os.path.dirname(os.path.abspath(__file__))
    
    print("=" * 70)
    print("LMS - Library Management System (Simple Python Server)")
    print("=" * 70)
    print()
    print(f"📁 Project directory: {project_dir}")
    print(f"🌐 Server URL: http://localhost:{port}")
    print()
    print("Press Ctrl+C to stop the server")
    print("=" * 70)
    print()
    
    os.chdir(project_dir)
    
    try:
        server = HTTPServer(('localhost', port), SimpleHandler)
        print(f"✓ Server started on http://localhost:{port}")
        print()
        
        # Open browser
        time.sleep(1)
        try:
            webbrowser.open(f'http://localhost:{port}')
        except:
            pass
        
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n✓ Server stopped")
    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    main()

