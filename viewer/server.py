import http.server
import os
import shutil
import subprocess
import json
from urllib.parse import urlparse, parse_qs

DIR = os.path.dirname(os.path.abspath(__file__))
FRAMES_DIR = os.path.join(DIR, "_video_frames")
FFMPEG = "ffmpeg"


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIR, **kwargs)

    def log_message(self, format, *args):
        # Suppress per-frame spam in logs
        if args and isinstance(args[0], str) and "/upload-frame" in args[0]:
            return
        super().log_message(format, *args)

    def _send_json(self, code, payload):
        resp = json.dumps(payload).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(resp)))
        self.end_headers()
        self.wfile.write(resp)

    def do_POST(self):
        parsed = urlparse(self.path)

        if parsed.path == "/start-video":
            if os.path.exists(FRAMES_DIR):
                shutil.rmtree(FRAMES_DIR)
            os.makedirs(FRAMES_DIR, exist_ok=True)
            self._send_json(200, {"ok": True})
            return

        if parsed.path == "/upload-frame":
            qs = parse_qs(parsed.query)
            idx = int(qs.get("i", ["0"])[0])
            length = int(self.headers.get("Content-Length", 0))
            data = self.rfile.read(length)
            frame_path = os.path.join(FRAMES_DIR, f"frame_{idx:04d}.jpg")
            with open(frame_path, "wb") as f:
                f.write(data)
            self._send_json(200, {"ok": True, "i": idx})
            return

        if parsed.path == "/finalize-video":
            length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(length) if length > 0 else b"{}"
            params = json.loads(body.decode("utf-8") or "{}")
            fps = int(params.get("fps", 30))
            mp4_path = os.path.join(DIR, "volante_amr_15s.mp4")
            pattern = os.path.join(FRAMES_DIR, "frame_%04d.jpg")
            try:
                subprocess.run(
                    [
                        FFMPEG, "-y",
                        "-framerate", str(fps),
                        "-i", pattern,
                        "-c:v", "libx264",
                        "-pix_fmt", "yuv420p",
                        "-preset", "medium",
                        "-crf", "16",
                        "-movflags", "+faststart",
                        mp4_path,
                    ],
                    check=True,
                    capture_output=True,
                )
                shutil.rmtree(FRAMES_DIR, ignore_errors=True)
                self._send_json(200, {"ok": True, "mp4": mp4_path, "bytes": os.path.getsize(mp4_path)})
            except Exception as e:
                err_msg = e.stderr.decode("utf-8", errors="ignore") if hasattr(e, "stderr") and e.stderr else str(e)
                self._send_json(500, {"ok": False, "error": err_msg})
            return

        if parsed.path == "/upload-video":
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
                        "-vf", "fps=30",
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
                self._send_json(200, {"ok": True, "mp4": mp4_path, "bytes": os.path.getsize(mp4_path)})
            except Exception as e:
                self._send_json(500, {"ok": False, "error": str(e)})
            return

        self.send_error(404)


if __name__ == "__main__":
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 8765), Handler)
    print("Serving volante-viewer on http://localhost:8765")
    server.serve_forever()
