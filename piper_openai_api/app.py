from fastapi import FastAPI

app = FastAPI(
    title="Piper OpenAI API",
    version="0.1"
)

@app.get("/")
async def root():
    return {
        "status": "ok",
        "service": "piper-openai-api"
    }

@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }
