import http.server
import os
import subprocess
import json

DIR = os.path.dirname(os.path.abspath(__file__))
FFMPEG = "ffmpeg"

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIR, **kwargs)

    def do_POST(self):
        if self.path == "/upload-video":
            length = int(self.headers.get("Content-Length", 0))
            data = self.rfile.read(length)
            webm_path = os.path.join(DIR, "volante_amr_15s.webm")
            mp4_path = os.path.join(DIR, "volante_amr_15s.mp4")
            with open(webm_path, "wb") as f:
                f.write(data)
            try:
                subprocess.run(
                    [
                        FFMPEG, "-y",
                        "-i", webm_path,
                        "-c:v", "libx264",
                        "-pix_fmt", "yuv420p",
                        "-preset", "medium",
                        "-crf", "18",
                        "-movflags", "+faststart",
                        mp4_path,
                    ],
                    check=True,
                    capture_output=True,
                )
                resp = json.dumps({"ok": True, "mp4": mp4_path, "bytes": os.path.getsize(mp4_path)}).encode()
                self.send_response(200)
            except Exception as e:
                resp = json.dumps({"ok": False, "error": str(e)}).encode()
                self.send_response(500)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(resp)))
            self.end_headers()
            self.wfile.write(resp)
        else:
            self.send_error(404)

if __name__ == "__main__":
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 8765), Handler)
    print("Serving volante-viewer on http://localhost:8765")
    server.serve_forever()
