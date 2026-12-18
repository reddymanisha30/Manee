

from http.server import HTTPServer, BaseHTTPRequestHandler

class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        self.wfile.write(
            b"<h1>My First DevOps CI/CD Pipeline!</h1>"
        )

if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 5001), MyHandler)

    print("Application running on port 5001")

    server.serve_forever()
