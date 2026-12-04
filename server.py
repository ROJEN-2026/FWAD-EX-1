
import http.server
import socketserver

PORT = 8000

handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(("", PORT), handler) as server:
    print("Server started successfully!")
    print("Open http://localhost:8000 in your browser")
    server.serve_forever()
