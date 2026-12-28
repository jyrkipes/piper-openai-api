# Piper OpenAI API

OpenAI-compatible Text-to-Speech API for Piper.

This project provides a lightweight FastAPI server that exposes local Piper voices through the OpenAI `/v1/audio/speech` API. It works with Open WebUI and other clients that support the OpenAI TTS API.

## Features

- ✅ OpenAI-compatible `/v1/audio/speech`
- ✅ OpenAI-compatible `/v1/models`
- ✅ Multiple Piper voices
- ✅ FastAPI
- ✅ No Docker required
- ✅ Configurable using `.env`
- ✅ Works with Open WebUI

---

## Requirements

- Python 3.13+
- Piper CLI
- ffmpeg (for output formats other than WAV)
- Piper voice models

---

## Installation

Clone the repository:

```bash
git clone https://github.com/<yourname>/piper-openai-api.git
cd piper-openai-api
```

Create a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install:

```bash
pip install -e .
```

---

## Configuration

Create a `.env` file:

```dotenv
PIPER_BIN=/home/user/.local/bin/piper
VOICES_DIR=/home/user/piper-openai-api/voices
DEFAULT_VOICE=fi_FI-harri-medium
TMP_DIR=/tmp
```

Copy your Piper voices into:

```
voices/
```

Example:

```
voices/
├── fi_FI-harri-medium.onnx
├── fi_FI-harri-medium.onnx.json
```

---

## Running

```bash
python -m uvicorn piper_openai_api.main:app --host 0.0.0.0 --port 8000
```

API documentation:

```
http://localhost:8000/docs
```

---

## Open WebUI

Speech URL

```
http://YOUR_SERVER:8000/v1
```

Model

```
tts-1
```

Voice

```
fi_FI-harri-medium
```

---

## API example

```bash
curl http://localhost:8000/v1/audio/speech \
    -H "Content-Type: application/json" \
    -d '{
        "model":"tts-1",
        "voice":"fi_FI-harri-medium",
        "input":"Tämä toimii!"
    }' \
    --output speech.wav
```

---

Optional fields:

- `response_format`: `wav` (default), `mp3`, `opus`, `aac`, `flac` or `pcm`
- `speed`: 0.5–2.0 (default 1.0)

---

## Available voices

```bash
curl http://localhost:8000/v1/models
```

---

## Roadmap

- [x] OpenAI speech endpoint
- [x] Voice discovery
- [x] Environment configuration
- [x] Speech speed
- [x] MP3, Opus (Ogg), AAC, FLAC and PCM output
- [ ] Streaming audio
- [ ] Docker image
- [ ] PyPI package

---

## License

MIT License. See the LICENSE file for details.
