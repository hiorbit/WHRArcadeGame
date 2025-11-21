import http.server
import socketserver
import os

PORT = 8080

class UnityGLRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Enable Cross-Origin Resource Sharing (CORS)
        self.send_header('Access-Control-Allow-Origin', '*')
        
        # check if the file is a brotli compressed file
        if self.path.endswith('.br'):
            self.send_header('Content-Encoding', 'br')
            
        # Correct MIME types for Unity WebGL files
        if self.path.endswith('.js.br'):
            self.send_header('Content-Type', 'application/javascript')
        elif self.path.endswith('.wasm.br'):
            self.send_header('Content-Type', 'application/wasm')
        elif self.path.endswith('.data.br'):
            self.send_header('Content-Type', 'application/octet-stream')
            
        super().end_headers()

    # Ensure we look for files in the current directory
    def translate_path(self, path):
        return http.server.SimpleHTTPRequestHandler.translate_path(self, path)

if __name__ == "__main__":
    # Change directory to the WebGL build folder so we serve index.html from root
    webgl_dir = os.path.join(os.path.dirname(__file__), "WebGL", "CQv0.5.2")
    if os.path.exists(webgl_dir):
        os.chdir(webgl_dir)
        print(f"Serving Unity game from: {webgl_dir}")
    else:
        print(f"Could not find directory: {webgl_dir}")
        # Fallback to current directory if the specific path isn't found
        # (Useful if user moves the script)
    
    print(f"Starting server at http://localhost:{PORT}")
    print("Press Ctrl+C to stop")
    
    with socketserver.TCPServer(("", PORT), UnityGLRequestHandler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")

