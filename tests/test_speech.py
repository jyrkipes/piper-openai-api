import io
import json
import shutil
import sys
import threading
import wave

import pytest
from fastapi.testclient import TestClient

from piper_openai_api import main
from piper_openai_api.config import settings

VOICE = "test-voice"

# Stands in for the Piper CLI: records its arguments and writes a short silent WAV.
FAKE_PIPER = """#!{python}
import json, pathlib, sys, wave
args = sys.argv[1:]
pathlib.Path({log!r}).write_text(json.dumps(args))
if "fail" in sys.stdin.read():
    sys.exit("synthesis failed")
with wave.open(args[args.index("-f") + 1], "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(22050)
    w.writeframes(bytes(22050))
"""


@pytest.fixture
def env(tmp_path, monkeypatch):
    voices = tmp_path / "voices"
    voices.mkdir()
    (voices / f"{VOICE}.onnx").touch()
    (voices / f"{VOICE}.onnx.json").write_text(json.dumps({"inference": {"length_scale": 1.2}}))
    tmp = tmp_path / "tmp"
    tmp.mkdir()
    piper = tmp_path / "piper"
    piper.write_text(FAKE_PIPER.format(python=sys.executable, log=str(tmp_path / "args.json")))
    piper.chmod(0o755)
    monkeypatch.setattr(settings, "voices_dir", voices)
    monkeypatch.setattr(settings, "tmp_dir", tmp)
    monkeypatch.setattr(settings, "piper_bin", str(piper))
    return tmp_path


@pytest.fixture
def client(env):
    with TestClient(main.app) as c:
        yield c


def post(client, **fields):
    body = {"input": "Hei", "voice": VOICE, **fields}
    return client.post("/v1/audio/speech", json=body)


def test_returns_wav(client):
    r = post(client)
    assert r.status_code == 200
    assert r.headers["content-type"] == "audio/wav"
    with wave.open(io.BytesIO(r.content)) as w:
        assert w.getframerate() == 22050


@pytest.mark.parametrize("text", ["Hei", "fail"])
def test_leaves_no_temporary_files(client, env, text):
    assert post(client, input=text).status_code == (500 if text == "fail" else 200)
    assert list((env / "tmp").iterdir()) == []


def test_speed_scales_the_voice_default(client, env):
    post(client, speed=2.0)
    args = json.loads((env / "args.json").read_text())
    assert float(args[args.index("--length-scale") + 1]) == pytest.approx(0.6)


def test_normal_speed_keeps_the_voice_default(client, env):
    post(client)
    assert "--length-scale" not in json.loads((env / "args.json").read_text())


@pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="needs ffmpeg")
@pytest.mark.parametrize(
    ("fmt", "media_type", "magic"),
    [
        ("mp3", "audio/mpeg", b"ID3"),
        ("opus", "audio/ogg", b"OggS"),
        ("aac", "audio/aac", b"\xff\xf1"),
        ("flac", "audio/flac", b"fLaC"),
        ("pcm", "audio/pcm", b"\x00\x00"),
    ],
)
def test_response_formats(client, fmt, media_type, magic):
    r = post(client, response_format=fmt)
    assert r.status_code == 200
    assert r.headers["content-type"] == media_type
    assert r.content.startswith(magic)


def test_unknown_format_is_rejected(client):
    assert post(client, response_format="midi").status_code == 422


def test_unknown_voice(client):
    assert post(client, voice="missing").status_code == 404


def test_missing_piper_is_a_server_error(client, monkeypatch):
    monkeypatch.setattr(settings, "piper_bin", "/nonexistent/piper")
    assert post(client).status_code == 500


def test_synthesis_does_not_block_other_requests(client, monkeypatch):
    started, release = threading.Event(), threading.Event()

    def slow(**_):
        started.set()
        assert release.wait(10)
        return b"wav"

    monkeypatch.setattr(main, "synthesize", slow)
    health = []
    speech = threading.Thread(target=post, args=(client,))
    speech.start()
    assert started.wait(5)
    probe = threading.Thread(target=lambda: health.append(client.get("/health").status_code))
    probe.start()
    probe.join(3)
    answered = list(health)
    release.set()
    speech.join()
    probe.join()
    assert answered == [200]


def test_models_lists_voices(client):
    assert [m["id"] for m in client.get("/v1/models").json()["data"]] == [VOICE]
