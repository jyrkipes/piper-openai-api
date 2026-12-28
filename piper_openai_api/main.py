from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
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
    response_format: str = Field(default="wav")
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


@app.post("/v1/audio/speech")
async def speech(request: SpeechRequest):
    if not settings.voice_exists(request.voice):
        raise HTTPException(
            status_code=404,
            detail=f"Unknown voice '{request.voice}'",
    )

    try:
        wav = synthesize(
            text=request.input,
            voice=request.voice,
        )
    except FileNotFoundError:
        raise HTTPException(
            status_code=404,
            detail=f"Voice '{request.voice}' not found",
        )
    except RuntimeError as e:
        raise HTTPException(
            status_code=500,
            detail=str(e),
        )

    return FileResponse(
        wav,
        media_type="audio/wav",
        filename="speech.wav",
    )

