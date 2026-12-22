from fastapi import FastAPI
from fastapi.responses import FileResponse, PlainTextResponse
from fastapi.middleware.cors import CORSMiddleware
import subprocess, uuid, os, shutil

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

@app.get("/")
def ok():
    return {"ok": True}

@app.get("/segmento")
def segmento(url: str, inicio: int = 144, fin: int = 184):
    salida = f"/tmp/{uuid.uuid4()}.mp4"
    cmd = ["yt-dlp", "--no-playlist", "--socket-timeout", "15", "--retries", "2"]
    if os.path.exists("/etc/secrets/cookies.txt"):
        shutil.copy("/etc/secrets/cookies.txt", "/tmp/cookies.txt")
        cmd += ["--cookies", "/tmp/cookies.txt"]
    cmd += [
        "-f", "18/best[ext=mp4][height<=480]/best[height<=480]",
        "--download-sections", f"*{inicio}-{fin}",
        "-o", salida, url
    ]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=100)
    except subprocess.TimeoutExpired:
        return PlainTextResponse("Tardo demasiado, intenta de nuevo", status_code=504)
    if r.returncode == 0 and os.path.exists(salida):
        return FileResponse(salida, media_type="video/mp4")
    return PlainTextResponse(r.stderr[-1500:], status_code=500)
