#!/usr/bin/env python3
"""
LMS PHP-like Server - Simulates PHP functionality for the Library Management System
"""

import os
import sys
from http.server import HTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import json
import base64

class PHPLikeHandler(SimpleHTTPRequestHandler):
    """HTTP handler that simulates PHP functionality"""

    # Demo credentials
    ADMIN_EMAIL = "admin@gmail.com"
    ADMIN_PASSWORD = "admin@1234"

    # Store registered users
    registered_users = {
        "admin@gmail.com": "admin@1234"
    }

    # MIME types mapping
    extensions_map = {
        '.html': 'text/html',
        '.htm': 'text/html',
        '.css': 'text/css',
        '.js': 'application/javascript',
        '.json': 'application/json',
        '.png': 'image/png',
        '.jpg': 'image/jpeg',
        '.jpeg': 'image/jpeg',
        '.gif': 'image/gif',
        '.svg': 'image/svg+xml',
        '.ico': 'image/x-icon',
    }
    
    def guess_type(self, path):
        """Override to correctly guess MIME types"""
        mimetype = 'application/octet-stream'
        for ext, mime_type in self.extensions_map.items():
            if path.endswith(ext):
                mimetype = mime_type
                break
        print(f"[MIME] {path} -> {mimetype}")
        return mimetype

    def send_response(self, code, message=None):
        """Override to log responses"""
        print(f"[RESPONSE] {code} for {self.path}")
        super().send_response(code, message)

    def end_headers(self):
        """Override to add cache-busting headers"""
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate, max-age=0')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

    def do_GET(self):
        """Handle GET requests"""
        path = urlparse(self.path).path

        # Serve index.html as default
        if path == '/':
            self.path = '/index.html'

        # Convert .php requests to .html
        if path.endswith('.php'):
            html_path = path.replace('.php', '.html')
            self.path = html_path
            print(f"Redirecting {path} to {html_path}")

        # Serve static files
        try:
            super().do_GET()
        except Exception as e:
            print(f"Error: {e}")
    
    def do_POST(self):
        """Handle POST requests (form submissions)"""
        path = urlparse(self.path).path
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length).decode('utf-8')

        # Parse form data
        params = parse_qs(body)

        print(f"POST request to: {path}")
        print(f"Body: {body}")

        # Handle login
        if path == '/index.php' or path == '/login':
            self.handle_user_login(params)
        elif path == '/admin/index.php' or path == '/admin/login':
            self.handle_admin_login(params)
        elif path == '/signup.php' or path == '/register':
            self.handle_signup(params)
        elif path == '/update_profile':
            self.handle_update_profile(params)
        elif path == '/change_password':
            self.handle_change_password(params)
        else:
            print(f"Unknown path: {path}")
            self.send_error(404)
    
    def handle_user_login(self, params):
        """Handle user login"""
        email = params.get('email', [''])[0]
        password = params.get('password', [''])[0]

        # Check if user exists and password matches
        if email in self.registered_users and self.registered_users[email] == password:
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.send_header('Set-Cookie', f'user_email={email}; Path=/')
            self.end_headers()
            
            html = """
            <!DOCTYPE html>
            <html>
            <head>
                <title>User Dashboard</title>
                <link rel="stylesheet" href="bootstrap-4.4.1/css/bootstrap.min.css">
                <style>
                    body { background: #f5f5f5; padding: 20px; }
                    .container { max-width: 1000px; margin-top: 30px; }
                    .card { box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
                    .header { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 5px; margin-bottom: 20px; }
                </style>
            </head>
            <body>
                <div class="container">
                    <div class="header">
                        <h1>📚 User Dashboard</h1>
                        <p>Welcome, """ + email + """</p>
                    </div>
                    
                    <div class="row">
                        <div class="col-md-3">
                            <div class="card">
                                <div class="card-body text-center">
                                    <h5>📖 Books Issued</h5>
                                    <h2>5</h2>
                                </div>
                            </div>
                        </div>
                        <div class="col-md-3">
                            <div class="card">
                                <div class="card-body text-center">
                                    <h5>📅 Due Books</h5>
                                    <h2>2</h2>
                                </div>
                            </div>
                        </div>
                        <div class="col-md-3">
                            <div class="card">
                                <div class="card-body text-center">
                                    <h5>✅ Returned</h5>
                                    <h2>10</h2>
                                </div>
                            </div>
                        </div>
                        <div class="col-md-3">
                            <div class="card">
                                <div class="card-body text-center">
                                    <h5>⚠️ Overdue</h5>
                                    <h2>1</h2>
                                </div>
                            </div>
                        </div>
                    </div>
                    
                    <div class="card mt-4">
                        <div class="card-header">
                            <h5>Quick Links</h5>
                        </div>
                        <div class="card-body">
                            <a href="user_dashboard.html" class="btn btn-primary">Dashboard</a>
                            <a href="view_profile.html" class="btn btn-info">View Profile</a>
                            <a href="edit_profile.html" class="btn btn-warning">Edit Profile</a>
                            <a href="view_issued_book.html" class="btn btn-success">View Issued Books</a>
                            <a href="change_password.html" class="btn btn-danger">Change Password</a>
                            <a href="index.html" class="btn btn-secondary">Logout</a>
                        </div>
                    </div>
                </div>
            </body>
            </html>
            """
            self.wfile.write(html.encode())
        else:
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            
            html = """
            <!DOCTYPE html>
            <html>
            <head>
                <title>Login Failed</title>
                <link rel="stylesheet" href="bootstrap-4.4.1/css/bootstrap.min.css">
                <style>
                    body { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; display: flex; align-items: center; justify-content: center; }
                    .container { background: white; padding: 40px; border-radius: 10px; box-shadow: 0 10px 40px rgba(0,0,0,0.2); max-width: 500px; }
                </style>
            </head>
            <body>
                <div class="container">
                    <div class="alert alert-danger">
                        <h4>❌ Login Failed</h4>
                        <p>Invalid email or password!</p>
                        <p><strong>Demo Credentials:</strong></p>
                        <p>Email: admin@gmail.com<br>Password: admin@1234</p>
                    </div>
                    <a href="index.php" class="btn btn-primary">Back to Login</a>
                </div>
            </body>
            </html>
            """
            self.wfile.write(html.encode())
    
    def handle_admin_login(self, params):
        """Handle admin login"""
        email = params.get('email', [''])[0]
        password = params.get('password', [''])[0]
        
        # Demo: Accept admin credentials
        if email == self.ADMIN_EMAIL and password == self.ADMIN_PASSWORD:
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.send_header('Set-Cookie', f'admin_email={email}; Path=/')
            self.end_headers()
            
            html = """
            <!DOCTYPE html>
            <html>
            <head>
                <title>Admin Dashboard</title>
                <link rel="stylesheet" href="../bootstrap-4.4.1/css/bootstrap.min.css">
                <style>
                    body { background: #f5f5f5; padding: 20px; }
                    .container { max-width: 1200px; margin-top: 30px; }
                    .card { box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
                    .header { background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); color: white; padding: 20px; border-radius: 5px; margin-bottom: 20px; }
                </style>
            </head>
            <body>
                <div class="container">
                    <div class="header">
                        <h1>🔐 Admin Dashboard</h1>
                        <p>Welcome, """ + email + """</p>
                    </div>
                    
                    <div class="row">
                        <div class="col-md-3">
                            <div class="card">
                                <div class="card-body text-center">
                                    <h5>📚 Total Books</h5>
                                    <h2>150</h2>
                                </div>
                            </div>
                        </div>
                        <div class="col-md-3">
                            <div class="card">
                                <div class="card-body text-center">
                                    <h5>👥 Total Users</h5>
                                    <h2>45</h2>
                                </div>
                            </div>
                        </div>
                        <div class="col-md-3">
                            <div class="card">
                                <div class="card-body text-center">
                                    <h5>✍️ Authors</h5>
                                    <h2>80</h2>
                                </div>
                            </div>
                        </div>
                        <div class="col-md-3">
                            <div class="card">
                                <div class="card-body text-center">
                                    <h5>📂 Categories</h5>
                                    <h2>25</h2>
                                </div>
                            </div>
                        </div>
                    </div>
                    
                    <div class="card mt-4">
                        <div class="card-header">
                            <h5>Admin Functions</h5>
                        </div>
                        <div class="card-body">
                            <a href="manage_book.html" class="btn btn-primary">Manage Books</a>
                            <a href="manage_author.html" class="btn btn-info">Manage Authors</a>
                            <a href="manage_category.html" class="btn btn-warning">Manage Categories</a>
                            <a href="manage_user.html" class="btn btn-success">Manage Users</a>
                            <a href="add_book.html" class="btn btn-danger">Add Book</a>
                            <a href="admin_dashboard.html" class="btn btn-secondary">Dashboard</a>
                            <a href="../index.html" class="btn btn-dark">Logout</a>
                        </div>
                    </div>
                </div>
            </body>
            </html>
            """
            self.wfile.write(html.encode())
        else:
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            
            html = """
            <!DOCTYPE html>
            <html>
            <head>
                <title>Admin Login Failed</title>
                <link rel="stylesheet" href="../bootstrap-4.4.1/css/bootstrap.min.css">
                <style>
                    body { background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); min-height: 100vh; display: flex; align-items: center; justify-content: center; }
                    .container { background: white; padding: 40px; border-radius: 10px; box-shadow: 0 10px 40px rgba(0,0,0,0.2); max-width: 500px; }
                </style>
            </head>
            <body>
                <div class="container">
                    <div class="alert alert-danger">
                        <h4>❌ Admin Login Failed</h4>
                        <p>Invalid email or password!</p>
                        <p><strong>Demo Credentials:</strong></p>
                        <p>Email: admin@gmail.com<br>Password: admin@1234</p>
                    </div>
                    <a href="index.php" class="btn btn-primary">Back to Login</a>
                </div>
            </body>
            </html>
            """
            self.wfile.write(html.encode())
    
    def handle_signup(self, params):
        """Handle signup"""
        name = params.get('name', [''])[0]
        email = params.get('email', [''])[0]
        password = params.get('password', [''])[0]
        confirm_password = params.get('confirm_password', [''])[0]

        # Validate inputs
        if not email or not password or not confirm_password:
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            html = """
            <!DOCTYPE html>
            <html>
            <head>
                <title>Signup Error</title>
                <link rel="stylesheet" href="bootstrap-4.4.1/css/bootstrap.min.css">
                <style>
                    body { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; display: flex; align-items: center; justify-content: center; }
                    .container { background: white; padding: 40px; border-radius: 10px; box-shadow: 0 10px 40px rgba(0,0,0,0.2); max-width: 500px; }
                </style>
            </head>
            <body>
                <div class="container">
                    <div class="alert alert-danger">
                        <h4>❌ Signup Failed</h4>
                        <p>Please fill in all fields!</p>
                    </div>
                    <a href="signup.html" class="btn btn-primary">Back to Signup</a>
                </div>
            </body>
            </html>
            """
            self.wfile.write(html.encode())
            return

        # Check if passwords match
        if password != confirm_password:
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            html = """
            <!DOCTYPE html>
            <html>
            <head>
                <title>Signup Error</title>
                <link rel="stylesheet" href="bootstrap-4.4.1/css/bootstrap.min.css">
                <style>
                    body { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; display: flex; align-items: center; justify-content: center; }
                    .container { background: white; padding: 40px; border-radius: 10px; box-shadow: 0 10px 40px rgba(0,0,0,0.2); max-width: 500px; }
                </style>
            </head>
            <body>
                <div class="container">
                    <div class="alert alert-danger">
                        <h4>❌ Signup Failed</h4>
                        <p>Passwords do not match!</p>
                    </div>
                    <a href="signup.html" class="btn btn-primary">Back to Signup</a>
                </div>
            </body>
            </html>
            """
            self.wfile.write(html.encode())
            return

        # Check if email already exists
        if email in self.registered_users:
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            html = """
            <!DOCTYPE html>
            <html>
            <head>
                <title>Signup Error</title>
                <link rel="stylesheet" href="bootstrap-4.4.1/css/bootstrap.min.css">
                <style>
                    body { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; display: flex; align-items: center; justify-content: center; }
                    .container { background: white; padding: 40px; border-radius: 10px; box-shadow: 0 10px 40px rgba(0,0,0,0.2); max-width: 500px; }
                </style>
            </head>
            <body>
                <div class="container">
                    <div class="alert alert-danger">
                        <h4>❌ Signup Failed</h4>
                        <p>Email already registered!</p>
                    </div>
                    <a href="signup.html" class="btn btn-primary">Back to Signup</a>
                </div>
            </body>
            </html>
            """
            self.wfile.write(html.encode())
            return

        # Register the new user
        self.registered_users[email] = password
        print(f"✅ New user registered: {email}")
        print(f"📋 Registered users: {self.registered_users}")

        # Automatically log in the user
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.send_header('Set-Cookie', f'user_email={email}; Path=/')
        self.end_headers()

        html = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>User Dashboard</title>
            <link rel="stylesheet" href="bootstrap-4.4.1/css/bootstrap.min.css">
            <style>
                body { background: #f5f5f5; padding: 20px; }
                .container { max-width: 1000px; margin-top: 30px; }
                .card { box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
                .header { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 5px; margin-bottom: 20px; }
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>📚 User Dashboard</h1>
                    <p>Welcome, """ + email + """</p>
                </div>

                <div class="row">
                    <div class="col-md-3">
                        <div class="card">
                            <div class="card-body text-center">
                                <h5>📖 Books Issued</h5>
                                <h2>5</h2>
                            </div>
                        </div>
                    </div>
                    <div class="col-md-3">
                        <div class="card">
                            <div class="card-body text-center">
                                <h5>📅 Due Books</h5>
                                <h2>2</h2>
                            </div>
                        </div>
                    </div>
                    <div class="col-md-3">
                        <div class="card">
                            <div class="card-body text-center">
                                <h5>✅ Returned</h5>
                                <h2>10</h2>
                            </div>
                        </div>
                    </div>
                    <div class="col-md-3">
                        <div class="card">
                            <div class="card-body text-center">
                                <h5>⚠️ Overdue</h5>
                                <h2>1</h2>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="card mt-4">
                    <div class="card-header">
                        <h5>Quick Links</h5>
                    </div>
                    <div class="card-body">
                        <a href="user_dashboard.html" class="btn btn-primary">Dashboard</a>
                        <a href="view_profile.html" class="btn btn-info">View Profile</a>
                        <a href="edit_profile.html" class="btn btn-warning">Edit Profile</a>
                        <a href="view_issued_book.html" class="btn btn-success">View Issued Books</a>
                        <a href="change_password.html" class="btn btn-danger">Change Password</a>
                        <a href="index.html" class="btn btn-secondary">Logout</a>
                    </div>
                </div>
            </div>
        </body>
        </html>
        """
        self.wfile.write(html.encode())

    def handle_update_profile(self, params):
        """Handle profile update"""
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()

        html = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Profile Updated</title>
            <link rel="stylesheet" href="bootstrap-4.4.1/css/bootstrap.min.css">
            <style>
                body { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; display: flex; align-items: center; justify-content: center; }
                .container { background: white; padding: 40px; border-radius: 10px; box-shadow: 0 10px 40px rgba(0,0,0,0.2); max-width: 500px; }
            </style>
        </head>
        <body>
            <div class="container">
                <div class="alert alert-success">
                    <h4>✅ Profile Updated!</h4>
                    <p>Your profile has been updated successfully.</p>
                </div>
                <a href="view_profile.html" class="btn btn-primary">View Profile</a>
                <a href="user_dashboard.html" class="btn btn-secondary">Back to Dashboard</a>
            </div>
        </body>
        </html>
        """
        self.wfile.write(html.encode())

    def handle_change_password(self, params):
        """Handle password change"""
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()

        html = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Password Changed</title>
            <link rel="stylesheet" href="bootstrap-4.4.1/css/bootstrap.min.css">
            <style>
                body { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; display: flex; align-items: center; justify-content: center; }
                .container { background: white; padding: 40px; border-radius: 10px; box-shadow: 0 10px 40px rgba(0,0,0,0.2); max-width: 500px; }
            </style>
        </head>
        <body>
            <div class="container">
                <div class="alert alert-success">
                    <h4>✅ Password Changed!</h4>
                    <p>Your password has been changed successfully.</p>
                </div>
                <a href="user_dashboard.html" class="btn btn-primary">Back to Dashboard</a>
            </div>
        </body>
        </html>
        """
        self.wfile.write(html.encode())

def main():
    """Main entry point"""
    port = 8000
    project_dir = os.path.dirname(os.path.abspath(__file__))
    
    print("=" * 70)
    print("LMS - Library Management System (PHP-like Python Server)")
    print("=" * 70)
    print()
    print(f"📁 Project directory: {project_dir}")
    print(f"🌐 Server URL: http://localhost:{port}")
    print()
    print("Demo Credentials:")
    print("  Email: admin@gmail.com")
    print("  Password: admin@1234")
    print()
    print("Press Ctrl+C to stop the server")
    print("=" * 70)
    print()
    
    os.chdir(project_dir)
    
    try:
        server = HTTPServer(('0.0.0.0', port), PHPLikeHandler)
        print(f"✓ Server started on http://localhost:{port}")
        print()
        
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n✓ Server stopped")
    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    main()

