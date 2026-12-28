#!/bin/sh
docker run --rm \
  -p 8000:8000 \
  -v "$(pwd)"/voices:/app/voices \
  -e VOICES_DIR=/app/voices \
  -e DEFAULT_VOICE=fi_FI-harri-medium \
  piper-openai-api
