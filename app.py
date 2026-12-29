from database import get_user
from http.server import BaseHTTPRequestHandler, HTTPServer


def add(a, b):
    return a + b


def get_user_name(user_id):
    return get_user(user_id)


class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            message = "DevOps application is running!"
            self.send_response(200)

        elif self.path == "/health":
            message = "OK"
            self.send_response(200)

        elif self.path.startswith("/user/"):
            user_id = int(self.path.split("/")[-1])
            user = get_user_name(user_id)

            if user:
                message = f"User name: {user}"
                self.send_response(200)
            else:
                message = "User not found"
                self.send_response(404)

        else:
            message = "Not found"
            self.send_response(404)

        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write((message + "\n").encode())

if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8000), RequestHandler)
    print("Server started on port 8000", flush=True)
    server.serve_forever()
