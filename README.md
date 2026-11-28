
EX-1 Developing a Simple Webserver

Date:

AIM:

To develop a simple webserver to serve html pages and display the Windows Specifications of your Laptop.

DESIGN STEPS:

Step 1:
HTML content creation.

Step 2:
Design of webserver workflow.

Step 3:
Implementation using Python code.

Step 4:
Import the necessary modules.

Step 5:
Define a custom request handler.

Step 6:
Start an HTTP server on a specific port.

Step 7:
Run the Python script to serve web pages.

Step 8:
Serve the HTML pages.

Step 9:
Start the server script and check for errors.

Step 10:
Open a browser and navigate to http://127.0.0.1:8000 (or the assigned port).

PROGRAM:
index.html
    <!DOCTYPE html>
    <html>
    <head>
        <title>TCP/IP Protocol Suite</title>
    </head>
    <body>

        <h1>TCP/IP Protocol Suite</h1>

        <h2>Application Layer</h2>
        <p>HTTP, HTTPS, FTP, SMTP, DNS, DHCP, SSH</p>

        <h2>Transport Layer</h2>
        <p>TCP, UDP</p>

        <h2>Internet Layer</h2>
        <p>IP, ICMP, ARP, IGMP</p>

        <h2>Network Access Layer</h2>
        <p>Ethernet, Wi-Fi, PPP</p>

    </body>
    </html>

server.py

import http.server
import socketserver

PORT = 8000

handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(("", PORT), handler) as server:
    print("Server started successfully!")
    print("Open http://localhost:8000 in your browser")
    server.serve_forever()



OUTPUT:
<img width="397" height="497" alt="image" src="https://github.com/user-attachments/assets/fab7cd75-93b4-4d91-8ad2-29fdb4cc88ec" />




RESULT:

The program for implementing simple webserver is executed successfully.
