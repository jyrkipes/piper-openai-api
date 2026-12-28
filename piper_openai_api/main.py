from fastapi import FastAPI, HTTPException
from fastapi.responses import Response
from pydantic import BaseModel, Field

from .audio import MEDIA_TYPES, AudioFormat, convert
from .config import list_voices, settings
from .piper import synthesize

app = FastAPI(
    title="Piper OpenAI API",
    version="0.1.0",
)


class SpeechRequest(BaseModel):
    model: str = Field(default="tts-1")
    input: str
    voice: str = Field(default=settings.default_voice)
    response_format: AudioFormat = Field(default="wav")
    speed: float = Field(default=1.0, ge=0.5, le=2.0)

@app.get("/")
async def root():
    return {
        "service": "piper-openai-api",
        "docs": "/docs",
        "openapi": "/openapi.json"
    }


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/v1/models")
async def models():
    return {
        "object": "list",
        "data": [
            {
                "id": voice,
                "object": "model",
                "owned_by": "piper-openai-api",
            }
            for voice in list_voices()
        ],
    }


# A plain function: FastAPI runs it in a thread, so synthesis does not block other requests.
@app.post("/v1/audio/speech")
def speech(request: SpeechRequest):
    if not settings.voice_exists(request.voice):
        raise HTTPException(
            status_code=404,
            detail=f"Unknown voice '{request.voice}'",
        )

    try:
        wav = synthesize(text=request.input, voice=request.voice, speed=request.speed)
        audio = convert(wav, request.response_format)
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e)) from e

    return Response(
        audio,
        media_type=MEDIA_TYPES[request.response_format],
        headers={
            "Content-Disposition": f'attachment; filename="speech.{request.response_format}"',
        },
    )
