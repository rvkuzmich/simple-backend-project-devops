from http.server import HTTPServer, BaseHTTPRequestHandler


class SimpleHandler(BaseHTTPRequestHandler):
  def do_GET(self):
    if self.path == '/':
      self.send_response(200)
      self.send_header('Content-Type', 'text/plain; charset=utf-8')
      self.end_headers()
      self.wfile.write(b"Hello from Effective Mobile!")
    else:
      self.send_response(404)
      self.end_headers()
      self.wfile.write(b"Not Found")


def run_server():
  host = '0.0.0.0'
  port = 8080

  server = HTTPServer((host, port), SimpleHandler)
  print(f"Server starting on {host}:{port}")

  try:
    server.serve_forever()
  except KeyboardInterrupt:
    pass

  server.server_close()
  print("Server stopped")


if __name__ == '__main__':
  run_server()