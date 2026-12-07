// 서버 TTS · 문장을 JSON으로 보내고 WAV를 받아 파형·길이·크기를 표시한다.
const textEl = document.getElementById("text");
const lengthScaleEl = document.getElementById("length-scale");
const generateBtn = document.getElementById("generate-btn");
const statusEl = document.getElementById("status");
const timeEl = document.getElementById("tts-time");
const durationEl = document.getElementById("tts-duration");
const sizeEl = document.getElementById("tts-size");
const canvas = document.getElementById("waveform");
const ctx = canvas.getContext("2d");

// 나만의 요소: 안내 문장 버튼 3개
document.querySelectorAll("#phrase-list button").forEach((btn) => {
  btn.addEventListener("click", () => {
    textEl.value = btn.dataset.text;
  });
});

function clearWaveform() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
}

function drawWaveform(buffer) {
  const data = buffer.getChannelData(0);
  const step = Math.max(1, Math.floor(data.length / canvas.width));
  const mid = canvas.height / 2;

  ctx.clearRect(0, 0, canvas.width, canvas.height);
  ctx.fillStyle = "#131a2e";
  ctx.fillRect(0, 0, canvas.width, canvas.height);
  ctx.strokeStyle = "#ffd166";
  ctx.lineWidth = 1;
  ctx.beginPath();

  for (let x = 0; x < canvas.width; x++) {
    const i = x * step;
    const v = data[i] || 0;
    const y = mid + v * (canvas.height / 2) * 0.9;
    if (x === 0) ctx.moveTo(x, y);
    else ctx.lineTo(x, y);
  }
  ctx.stroke();
}

generateBtn.addEventListener("click", async () => {
  const text = textEl.value.trim();
  if (!text) {
    statusEl.textContent = "문장을 입력하세요.";
    return;
  }

  clearWaveform();
  timeEl.textContent = "-";
  durationEl.textContent = "-";
  sizeEl.textContent = "-";
  statusEl.textContent = "Processing...";
  generateBtn.disabled = true;

  try {
    const response = await fetch("/api/tts", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        text: text,
        length_scale: Number(lengthScaleEl.value)
      })
    });

    if (!response.ok) {
      let message = "요청에 실패했습니다.";
      try {
        const err = await response.json();
        message = err.error || message;
      } catch (e) {
        /* JSON이 아니면 기본 메시지 */
      }
      throw new Error(message);
    }

    const blob = await response.blob();
    const context = new AudioContext();
    const buffer = await context.decodeAudioData(await blob.arrayBuffer());

    drawWaveform(buffer);
    durationEl.textContent = buffer.duration.toFixed(2) + "초";
    sizeEl.textContent = (blob.size / 1024).toFixed(1) + " KiB";
    timeEl.textContent = response.headers.get("X-Processing-Ms") + " ms";
    statusEl.textContent = "완료";
    await context.close();
  } catch (err) {
    statusEl.textContent = "오류: " + err.message;
  } finally {
    generateBtn.disabled = false;
  }
});
