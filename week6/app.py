import time
from io import BytesIO

import cv2
import numpy as np
from flask import Flask, jsonify, render_template, request, send_file

app = Flask(__name__)

MAX_BYTES = 5 * 1024 * 1024      # 5 MiB
MAX_PIXELS = 8_000_000           # 800만 픽셀
MAX_DIMENSION = 1600             # 긴 변을 줄여 계산량 제한
ALLOWED_OPS = {"grayscale", "blur", "edge"}


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.post("/api/process")
def process():
    upload = request.files.get("image")
    if upload is None or upload.filename == "":
        return jsonify({"error": "이미지 파일이 없습니다."}), 400

    operation = request.form.get("operation", "grayscale")
    if operation not in ALLOWED_OPS:
        return jsonify({"error": "지원하지 않는 처리 방법입니다."}), 400

    # 커널은 blur에서 사용하는 홀수 값(3~51)으로 제한
    try:
        kernel = int(request.form.get("kernel", "15"))
    except ValueError:
        return jsonify({"error": "커널은 숫자여야 합니다."}), 400
    if kernel < 3 or kernel > 51 or kernel % 2 == 0:
        return jsonify({"error": "커널은 3~51 사이의 홀수여야 합니다."}), 400

    raw = upload.read()
    if len(raw) > MAX_BYTES:
        return jsonify({"error": "파일이 5 MiB보다 큽니다."}), 413

    start = time.perf_counter()

    image = cv2.imdecode(np.frombuffer(raw, dtype=np.uint8), cv2.IMREAD_COLOR)
    if image is None:
        return jsonify({"error": "JPEG/PNG 이미지만 처리할 수 있습니다."}), 400

    h, w = image.shape[:2]
    if h * w > MAX_PIXELS:
        return jsonify({"error": "픽셀 수가 800만을 넘습니다."}), 413

    # 긴 변을 1600px 이하로 줄여 계산량을 낮춘다.
    scale = min(1.0, MAX_DIMENSION / max(h, w))
    if scale < 1.0:
        image = cv2.resize(
            image, (int(w * scale), int(h * scale)), interpolation=cv2.INTER_AREA
        )

    if operation == "grayscale":
        result = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    elif operation == "blur":
        result = cv2.GaussianBlur(image, (kernel, kernel), 0)
    else:  # edge
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        result = cv2.Canny(gray, 100, 200)

    compute_ms = (time.perf_counter() - start) * 1000

    ok, encoded = cv2.imencode(".png", result)
    if not ok:
        return jsonify({"error": "결과 이미지를 만들지 못했습니다."}), 500

    processing_ms = (time.perf_counter() - start) * 1000

    response = send_file(
        BytesIO(encoded.tobytes()), mimetype="image/png", download_name="result.png"
    )
    response.headers["X-Compute-Ms"] = f"{compute_ms:.2f}"
    response.headers["X-Processing-Ms"] = f"{processing_ms:.2f}"
    return response


if __name__ == "__main__":
    app.run(debug=True, port=5000)
