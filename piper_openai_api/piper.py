import os
from pathlib import Path
import subprocess
import tempfile

from .config import settings

def synthesize(text: str, voice: str) -> Path:
    model = settings.model_path(voice)

    if not model.exists():
        raise FileNotFoundError(model)

    fd, filename = tempfile.mkstemp(
       suffix=".wav",
       dir=settings.tmp_dir,
    )
    os.close(fd)

    out = Path(filename)

    cmd = [
        str(settings.piper_bin),
        "-m",
        str(model),
        "-f",
        str(out),
    ]

    proc = subprocess.run(
        cmd,
        input=text,
        text=True,
        capture_output=True,
    )

    if proc.returncode != 0:
        raise RuntimeError(proc.stderr)

    return out
