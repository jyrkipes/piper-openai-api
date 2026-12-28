import subprocess
import tempfile
from pathlib import Path

from .config import settings


def synthesize(text: str, voice: str, speed: float = 1.0) -> bytes:
    """Synthesize text with the Piper CLI and return the WAV file contents."""
    with tempfile.TemporaryDirectory(dir=settings.tmp_dir, prefix="piper-") as tmp:
        out = Path(tmp) / "speech.wav"
        cmd = [
            str(settings.piper_bin),
            "-m",
            str(settings.model_path(voice)),
            "-f",
            str(out),
        ]
        if speed != 1.0:
            # Overrides the voice's own length scale, so only passed when needed.
            cmd += ["--length-scale", f"{settings.length_scale(voice) / speed:.4f}"]

        try:
            proc = subprocess.run(cmd, input=text, text=True, capture_output=True, check=False)
        except FileNotFoundError as e:
            raise RuntimeError(f"Piper not found: {settings.piper_bin}") from e

        if proc.returncode != 0:
            raise RuntimeError(proc.stderr)
        return out.read_bytes()
