FROM python:3.13-slim

ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Tarvittavat järjestelmäkirjastot
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        ffmpeg \
    && rm -rf /var/lib/apt/lists/*

# Asenna Python-riippuvuudet
COPY pyproject.toml ./
COPY README.md ./

# Kopioi sovellus
COPY piper_openai_api ./piper_openai_api
RUN pip install --no-cache-dir piper-tts .

EXPOSE 8000

CMD ["uvicorn", "piper_openai_api.main:app", "--host", "0.0.0.0", "--port", "8000"]
