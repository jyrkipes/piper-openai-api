                OpenWebUI
                     │
          POST /v1/audio/speech
                     │
                     ▼
        FastAPI (OpenAI compatible)
                     │
          subprocess.Popen()
                     │
                     ▼
                Piper CLI
                     │
                     ▼
                 speech.wav
