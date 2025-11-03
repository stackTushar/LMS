#!/usr/bin/env python3
"""
LMS Server - Python-based HTTP server for the Library Management System
This serves the LMS application when PHP is not available
"""

import os
import sys
import json
import sqlite3
import hashlib
from http.server import HTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import webbrowser
import time

class LMSHandler(SimpleHTTPRequestHandler):
    """Custom HTTP handler for LMS application"""
    
    def do_GET(self):
        """Handle GET requests"""
        path = urlparse(self.path).path
        
        # Serve index.php as index.html
        if path == '/' or path == '/index.php':
            self.serve_login_page()
            return
        
        # Serve admin pages
        if path == '/admin/' or path == '/admin/index.php':
            self.serve_admin_login()
            return
        
        # Serve signup page
        if path == '/signup.php':
            self.serve_signup_page()
            return
        
        # Serve static files
        super().do_GET()
    
    def serve_login_page(self):
        """Serve the user login page"""
        html = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>LMS - User Login</title>
            <link rel="stylesheet" href="bootstrap-4.4.1/css/bootstrap.min.css">
            <style>
                body { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; display: flex; align-items: center; }
                .login-container { background: white; padding: 40px; border-radius: 10px; box-shadow: 0 10px 25px rgba(0,0,0,0.2); max-width: 400px; width: 100%; }
                h2 { color: #333; margin-bottom: 30px; text-align: center; }
                .form-group label { color: #555; font-weight: 500; }
                .btn-login { background: #667eea; border: none; padding: 10px; font-weight: 600; }
                .btn-login:hover { background: #764ba2; }
                .signup-link { text-align: center; margin-top: 20px; }
                .alert { display: none; }
            </style>
        </head>
        <body>
            <div class="container">
                <div class="login-container">
                    <h2>📚 Library Management System</h2>
                    <h4 style="text-align: center; color: #999; font-size: 14px; margin-bottom: 30px;">User Login</h4>
                    
                    <div class="alert alert-warning">
                        ⚠️ <strong>Note:</strong> This is a Python-based server. PHP is not installed.
                        <br>For full functionality, please install PHP from: 
                        <a href="https://windows.php.net/downloads/releases/" target="_blank">windows.php.net</a>
                    </div>
                    
                    <form method="POST" action="/login.php">
                        <div class="form-group">
                            <label>Email Address</label>
                            <input type="email" class="form-control" name="email" placeholder="admin@gmail.com" required>
                        </div>
                        <div class="form-group">
                            <label>Password</label>
                            <input type="password" class="form-control" name="password" placeholder="Enter password" required>
                        </div>
                        <button type="submit" class="btn btn-primary btn-login btn-block">Login</button>
                    </form>
                    
                    <div class="signup-link">
                        <p>Don't have an account? <a href="/signup.php">Sign up here</a></p>
                    </div>
                    
                    <hr>
                    <div style="background: #f0f0f0; padding: 15px; border-radius: 5px; font-size: 12px;">
                        <strong>Demo Credentials:</strong>
                        <br>Email: admin@gmail.com
                        <br>Password: admin@1234
                    </div>
                </div>
            </div>
        </body>
        </html>
        """
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(html.encode())
    
    def serve_admin_login(self):
        """Serve the admin login page"""
        html = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>LMS - Admin Login</title>
            <link rel="stylesheet" href="../bootstrap-4.4.1/css/bootstrap.min.css">
            <style>
                body { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; display: flex; align-items: center; }
                .login-container { background: white; padding: 40px; border-radius: 10px; box-shadow: 0 10px 25px rgba(0,0,0,0.2); max-width: 400px; width: 100%; }
                h2 { color: #333; margin-bottom: 30px; text-align: center; }
                .form-group label { color: #555; font-weight: 500; }
                .btn-login { background: #667eea; border: none; padding: 10px; font-weight: 600; }
                .btn-login:hover { background: #764ba2; }
                .alert { display: none; }
            </style>
        </head>
        <body>
            <div class="container">
                <div class="login-container">
                    <h2>👨‍💼 Admin Panel</h2>
                    <h4 style="text-align: center; color: #999; font-size: 14px; margin-bottom: 30px;">Administrator Login</h4>
                    
                    <div class="alert alert-warning">
                        ⚠️ <strong>Note:</strong> This is a Python-based server. PHP is not installed.
                        <br>For full functionality, please install PHP.
                    </div>
                    
                    <form method="POST" action="/admin/login.php">
                        <div class="form-group">
                            <label>Email Address</label>
                            <input type="email" class="form-control" name="email" placeholder="admin@gmail.com" required>
                        </div>
                        <div class="form-group">
                            <label>Password</label>
                            <input type="password" class="form-control" name="password" placeholder="Enter password" required>
                        </div>
                        <button type="submit" class="btn btn-primary btn-login btn-block">Login</button>
                    </form>
                    
                    <hr>
                    <div style="background: #f0f0f0; padding: 15px; border-radius: 5px; font-size: 12px;">
                        <strong>Demo Credentials:</strong>
                        <br>Email: admin@gmail.com
                        <br>Password: admin@1234
                    </div>
                </div>
            </div>
        </body>
        </html>
        """
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(html.encode())
    
    def serve_signup_page(self):
        """Serve the signup page"""
        html = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>LMS - User Registration</title>
            <link rel="stylesheet" href="bootstrap-4.4.1/css/bootstrap.min.css">
            <style>
                body { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; display: flex; align-items: center; }
                .signup-container { background: white; padding: 40px; border-radius: 10px; box-shadow: 0 10px 25px rgba(0,0,0,0.2); max-width: 500px; width: 100%; }
                h2 { color: #333; margin-bottom: 30px; text-align: center; }
                .form-group label { color: #555; font-weight: 500; }
                .btn-signup { background: #667eea; border: none; padding: 10px; font-weight: 600; }
                .btn-signup:hover { background: #764ba2; }
            </style>
        </head>
        <body>
            <div class="container">
                <div class="signup-container">
                    <h2>📝 User Registration</h2>
                    
                    <div class="alert alert-warning">
                        ⚠️ <strong>Note:</strong> This is a Python-based server. PHP is not installed.
                        <br>For full functionality, please install PHP.
                    </div>
                    
                    <form method="POST" action="/signup_process.php">
                        <div class="form-group">
                            <label>Full Name</label>
                            <input type="text" class="form-control" name="name" required>
                        </div>
                        <div class="form-group">
                            <label>Email Address</label>
                            <input type="email" class="form-control" name="email" required>
                        </div>
                        <div class="form-group">
                            <label>Password</label>
                            <input type="password" class="form-control" name="password" required>
                        </div>
                        <div class="form-group">
                            <label>Confirm Password</label>
                            <input type="password" class="form-control" name="confirm_password" required>
                        </div>
                        <button type="submit" class="btn btn-primary btn-signup btn-block">Register</button>
                    </form>
                    
                    <div style="text-align: center; margin-top: 20px;">
                        <p>Already have an account? <a href="/index.php">Login here</a></p>
                    </div>
                </div>
            </div>
        </body>
        </html>
        """
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(html.encode())

def main():
    """Main entry point"""
    port = 8000
    project_dir = os.path.dirname(os.path.abspath(__file__))
    
    print("=" * 70)
    print("LMS - Library Management System (Python Server)")
    print("=" * 70)
    print()
    print(f"📁 Project directory: {project_dir}")
    print(f"🌐 Server URL: http://localhost:{port}")
    print()
    print("⚠️  WARNING: This is a Python-based server (PHP not installed)")
    print("   For full functionality, install PHP from:")
    print("   https://windows.php.net/downloads/releases/")
    print()
    print("📖 Documentation: See NETWORK_ISSUE_SOLUTION.md")
    print()
    print("Press Ctrl+C to stop the server")
    print("=" * 70)
    print()
    
    os.chdir(project_dir)
    
    try:
        server = HTTPServer(('localhost', port), LMSHandler)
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

if __name__ == '__main__':
    main()

