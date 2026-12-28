import json
from pathlib import Path
from shutil import which

from pydantic_settings import BaseSettings, SettingsConfigDict

DEFAULT_PIPER = which("piper") or "piper"

class Settings(BaseSettings):
    project_root: Path = Path(__file__).resolve().parent.parent

    piper_bin: str = DEFAULT_PIPER
    voices_dir: Path = project_root / "voices"
    default_voice: str = "fi_FI-harri-medium"
    tmp_dir: Path = Path("/tmp")


    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )

    def model_path(self, voice: str) -> Path:
       return self.voices_dir / f"{voice}.onnx"

    def config_path(self, voice: str) -> Path:
        return self.voices_dir / f"{voice}.onnx.json"

    def voice_exists(self, voice: str) -> bool:
        return (
            self.model_path(voice).exists()
            and self.config_path(voice).exists()
        )

    def length_scale(self, voice: str) -> float:
        """Return the voice's own length scale (1.0 if its config does not set one)."""
        config = json.loads(self.config_path(voice).read_text(encoding="utf-8"))
        return config.get("inference", {}).get("length_scale", 1.0)


settings = Settings()

def list_voices() -> list[str]:
    """Return all installed Piper voice names."""
    return sorted(
        model.stem
        for model in settings.voices_dir.glob("*.onnx")
    )

