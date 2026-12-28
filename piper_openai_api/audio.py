"""Convert Piper's WAV output to the other OpenAI response formats."""

import subprocess
from typing import Literal

AudioFormat = Literal["wav", "mp3", "opus", "aac", "flac", "pcm"]

MEDIA_TYPES: dict[str, str] = {
    "wav": "audio/wav",
    "mp3": "audio/mpeg",
    "opus": "audio/ogg",
    "aac": "audio/aac",
    "flac": "audio/flac",
    "pcm": "audio/pcm",
}

FFMPEG_ARGS: dict[str, list[str]] = {
    "mp3": ["-f", "mp3"],
    "opus": ["-c:a", "libopus", "-f", "ogg"],
    "aac": ["-f", "adts"],
    "flac": ["-f", "flac"],
    # OpenAI's pcm is raw 24 kHz 16-bit little-endian mono.
    "pcm": ["-ar", "24000", "-ac", "1", "-f", "s16le"],
}


def convert(wav: bytes, response_format: str) -> bytes:
    """Return the audio in the requested format. WAV is passed through as is."""
    if response_format == "wav":
        return wav

    cmd = ["ffmpeg", "-v", "error", "-i", "pipe:0", *FFMPEG_ARGS[response_format], "pipe:1"]
    try:
        proc = subprocess.run(cmd, input=wav, capture_output=True, check=False)
    except FileNotFoundError as e:
        raise RuntimeError(f"ffmpeg is required for '{response_format}' output") from e

    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.decode(errors="replace"))
    return proc.stdout
