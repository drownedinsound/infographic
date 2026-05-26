import os, http.server, socketserver
os.chdir('/Users/seanadams/Documents/infographic')
with socketserver.TCPServer(("", 8765), http.server.SimpleHTTPRequestHandler) as httpd:
    httpd.serve_forever()
