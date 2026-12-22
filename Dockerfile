FROM python:3.12-slim
RUN apt-get update && apt-get install -y ffmpeg curl unzip && rm -rf /var/lib/apt/lists/*
RUN curl -fsSL https://deno.land/install.sh | sh
ENV DENO_INSTALL=/root/.deno
ENV PATH=$DENO_INSTALL/bin:$PATH
WORKDIR /app
COPY requirements.txt .
RUN pip install -U "yt-dlp[default]" fastapi uvicorn
COPY main.py .
CMD uvicorn main:app --host 0.0.0.0 --port $PORT
