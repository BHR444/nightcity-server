from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
import subprocess, uuid

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

@app.get("/")
def ok():
    return {"ok": True}

@app.get("/segmento")
def segmento(url: str, inicio: int = 144, fin: int = 184):
    salida = f"/tmp/{uuid.uuid4()}.mp4"
    subprocess.run(["yt-dlp","-f","best[ext=mp4]/best","--download-sections",f"*{inicio}-{fin}","--force-keyframes-at-cuts","-o",salida,url], check=True)
    return FileResponse(salida, media_type="video/mp4")
