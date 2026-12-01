import http.server
import os
import sys

class VenueHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Enable CORS for local testing and PWA
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        # Prevent aggressive caching during live development
        self.send_header('Cache-Control', 'no-cache, must-revalidate')
        super().end_headers()

    def log_message(self, format, *args):
        # Minimal logging to stdout
        sys.stdout.write(f"[{self.log_date_time_string()}] {args[0]} {args[1]} -> {args[2]}\n")
        sys.stdout.flush()

def run_threaded_server(port=3000):
    web_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'web'))
    os.chdir(web_dir)
    server_address = ('0.0.0.0', port)
    # ThreadingHTTPServer handles each connection in a separate thread
    httpd = http.server.ThreadingHTTPServer(server_address, VenueHTTPRequestHandler)
    print(f"🚀 Threading Venue Server listening on http://0.0.0.0:{port} (serving from {web_dir})")
    sys.stdout.flush()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer shutting down gracefully.")
        httpd.server_close()

if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    run_threaded_server(port)
