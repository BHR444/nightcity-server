from fastapi import FastAPI
from fastapi.responses import FileResponse, PlainTextResponse
from fastapi.middleware.cors import CORSMiddleware
import subprocess, uuid, os

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

@app.get("/")
def ok():
    return {"ok": True}

@app.get("/segmento")
def segmento(url: str, inicio: int = 144, fin: int = 184):
    salida = f"/tmp/{uuid.uuid4()}.mp4"
    cmd = ["yt-dlp", "--no-playlist"]
    if os.path.exists("/etc/secrets/cookies.txt"):
        cmd += ["--cookies", "/etc/secrets/cookies.txt"]
    cmd += [
        "--extractor-args", "youtube:player_client=web",
        "-f", "best[ext=mp4][height<=1080]/best[height<=1080]/best",
        "--download-sections", f"*{inicio}-{fin}",
        "--force-keyframes-at-cuts",
        "-o", salida, url
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode == 0 and os.path.exists(salida):
        return FileResponse(salida, media_type="video/mp4")
    return PlainTextResponse(r.stderr[-1500:], status_code=500)
