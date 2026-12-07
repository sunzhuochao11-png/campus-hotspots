import os
import shutil
import time
import wave
from io import BytesIO

from flask import Flask, jsonify, render_template, request, send_file

app = Flask(__name__)

MODEL_PATH = "models/en_US-lessac-low.onnx"
MAX_TEXT_LENGTH = 200


def _resolve_espeak_data_dir():
    """espeak-ng(Windows)는 한글 등 비 ASCII 경로의 데이터를 읽지 못한다.
    사용자 폴더가 비 ASCII라면 espeak-ng-data를 ASCII 경로로 복사해 사용한다."""
    import piper_tts

    default = os.path.join(os.path.dirname(piper_tts.__file__), "espeak-ng-data")
    try:
        default.encode("ascii")
        return default
    except UnicodeEncodeError:
        dest = os.path.join(
            os.environ.get("PUBLIC", "C:\\Users\\Public"),
            "piper_espeak",
            "espeak-ng-data",
        )
        if not os.path.isfile(os.path.join(dest, "phontab")):
            shutil.copytree(default, dest, dirs_exist_ok=True)
        return dest

# Piper 모델은 처음 요청할 때 한 번만 로드해 재사용한다.
_voice = None
_model_missing = False
# piper-tts 1.9부터 합성 옵션을 SynthesisConfig 객체로 넘긴다(이전 버전은 키워드 인자).
_use_synthesis_config = False


def _load_piper():
    """piper_tts(신버전) 또는 piper(구버전) 중 사용 가능한 것을 가져온다."""
    global _use_synthesis_config
    try:
        from piper_tts import PiperVoice
        from piper_tts.config import SynthesisConfig

        _use_synthesis_config = True
        return PiperVoice, SynthesisConfig
    except ImportError:
        from piper import PiperVoice

        _use_synthesis_config = False
        return PiperVoice, None


def get_voice():
    global _voice, _model_missing
    if _voice is None and not _model_missing:
        if not os.path.exists(MODEL_PATH):
            _model_missing = True
            return None
        try:
            PiperVoice, _ = _load_piper()
            _voice = PiperVoice.load(
                MODEL_PATH, espeak_data_dir=_resolve_espeak_data_dir()
            )
        except ImportError:
            _model_missing = True
            return None
    return _voice


def synthesize_wav_bytes(text, length_scale):
    voice = get_voice()
    _, SynthesisConfig = _load_piper()

    buffer = BytesIO()
    with wave.open(buffer, "wb") as wav_file:
        if _use_synthesis_config and SynthesisConfig is not None:
            config = SynthesisConfig(length_scale=length_scale)
            voice.synthesize_wav(text, wav_file, syn_config=config)
        else:
            voice.synthesize_wav(text, wav_file, length_scale=length_scale)
    buffer.seek(0)
    return buffer


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/tts")
def tts_page():
    return render_template("tts.html")


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.post("/api/tts")
def tts():
    voice = get_voice()
    if voice is None:
        return (
            jsonify(
                {
                    "error": "TTS 모델이 없습니다. "
                    "python -m piper.download_voices en_US-lessac-low --download-dir models "
                    "로 내려받으세요."
                }
            ),
            503,
        )

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "JSON 본문이 필요합니다."}), 400

    text = (data.get("text") or "").strip()
    if not text:
        return jsonify({"error": "문장을 입력하세요."}), 400
    if len(text) > MAX_TEXT_LENGTH:
        return jsonify({"error": "문장이 너무 깁니다."}), 400

    # 값이 클수록 느리게 읽는다 (0.8 / 1.0 / 1.25)
    try:
        length_scale = float(data.get("length_scale", 1.0))
    except (TypeError, ValueError):
        length_scale = 1.0
    length_scale = max(0.5, min(2.0, length_scale))

    start = time.perf_counter()
    buffer = synthesize_wav_bytes(text, length_scale)
    processing_ms = (time.perf_counter() - start) * 1000

    response = send_file(
        buffer, mimetype="audio/wav", download_name="speech.wav"
    )
    response.headers["X-Processing-Ms"] = f"{processing_ms:.2f}"
    return response


if __name__ == "__main__":
    app.run(debug=True, port=5000)
