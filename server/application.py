"""HTTP server application for DevOps course."""
import http.server
import socketserver

PORT = 8000


class TestMe():
    """Test class for CI demonstration."""

    def take_five(self):
        """Return 5."""
        return 5

    def port(self):
        """Return server port."""
        return PORT


if __name__ == '__main__':
    Handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("", PORT), Handler) as http:
        print("DevOps CI/CD v2 serving at port", PORT)
        http.serve_forever()
