// 이미지 실험실 · fetch()로 같은 페이지에서 결과만 갱신한다.
const form = document.getElementById("process-form");
const fileInput = document.getElementById("image");
const resultImage = document.getElementById("result-image");
const statusEl = document.getElementById("status");
const timeEl = document.getElementById("time-info");
const processBtn = document.getElementById("process-btn");

let currentUrl = null;

function clearResult() {
  if (currentUrl) {
    URL.revokeObjectURL(currentUrl);
    currentUrl = null;
  }
  resultImage.hidden = true;
  resultImage.removeAttribute("src");
}

processBtn.addEventListener("click", async () => {
  if (!fileInput.files.length) {
    statusEl.textContent = "사진을 먼저 선택하세요.";
    return;
  }

  clearResult();
  statusEl.textContent = "Processing...";
  timeEl.textContent = "";
  processBtn.disabled = true;

  const data = new FormData(form);
  const roundStart = performance.now();

  try {
    const response = await fetch("/api/process", { method: "POST", body: data });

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

    const roundMs = (performance.now() - roundStart).toFixed(1);
    const blob = await response.blob();
    currentUrl = URL.createObjectURL(blob);
    resultImage.src = currentUrl;
    resultImage.hidden = false;

    const compute = response.headers.get("X-Compute-Ms");
    const processing = response.headers.get("X-Processing-Ms");
    statusEl.textContent = "완료";
    timeEl.textContent =
      "알고리즘 " + compute + " ms · 서버 " + processing + " ms · 왕복 " + roundMs + " ms";
  } catch (err) {
    statusEl.textContent = "오류: " + err.message;
    timeEl.textContent = "";
  } finally {
    processBtn.disabled = false;
  }
});
