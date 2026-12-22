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
    clientes = ["tv", "ios", "android_vr", "mweb", "web"]
    ultimo_error = ""
    for cliente in clientes:
        salida = f"/tmp/{uuid.uuid4()}.mp4"
        r = subprocess.run([
            "yt-dlp", "--no-playlist",
            "--extractor-args", f"youtube:player_client={cliente}",
            "-f", "best[ext=mp4][height<=1080]/best[height<=1080]/best",
            "--download-sections", f"*{inicio}-{fin}",
            "--force-keyframes-at-cuts",
            "-o", salida, url
        ], capture_output=True, text=True)
        if r.returncode == 0 and os.path.exists(salida):
            return FileResponse(salida, media_type="video/mp4")
        ultimo_error = r.stderr[-1500:]
    return PlainTextResponse("No se pudo con ninguna via:\n" + ultimo_error, status_code=500)
