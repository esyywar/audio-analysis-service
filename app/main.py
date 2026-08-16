import os
import tempfile

from fastapi import FastAPI, HTTPException, Request
from fastapi.concurrency import run_in_threadpool

from app.analysis import AudioDecodeError, analyze

app = FastAPI()


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/analyze")
async def analyze_audio(request: Request):
    extension = request.headers.get("x-audio-extension", ".wav")

    with tempfile.NamedTemporaryFile(suffix=extension, delete=False) as audio_file:
        async for chunk in request.stream():
            audio_file.write(chunk)

    try:
        # analysis is cpu-bound; the threadpool keeps /health responsive
        return await run_in_threadpool(analyze, audio_file.name)
    except AudioDecodeError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error
    finally:
        os.unlink(audio_file.name)
