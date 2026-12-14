# My Campus Hotspots

A small website introducing three places on my campus that I visit when I want to take a break from studying.

## Pages

- `index.html` — front page with three place cards
- `canteen.html` — the school canteen
- `classroom.html` — our classroom
- `teaching-building.html` — the main teaching building

## Setup / Deploy

- All styling lives in a single `styles.css`.
- Deployed with GitHub Pages.

## Week 3 — four pages, four moods

Linked a single external stylesheet (`styles.css`) to all four HTML pages and gave each page a distinct mood while keeping the same single-column centred layout.

- **Front page** — travel-guide mood: warm paper background, large title, generous spacing.
- **Canteen** — cozy dining mood: warm cream background with soft rounded panels.
- **Classroom** — clean-and-bright mood: cool paper background with crisp straight borders.
- **Teaching Building** — scholarly mood: deep navy background, gold accent, serif headings.

### Mobile style

One `@media (max-width: 600px)` rule adjusts padding, title size, and turns map links into full-width buttons on smaller screens. A print rule also removes decorative styles.

### Sources

- Photos: taken by myself.
- Map links: Google Maps.
- Information: Google.

## Week 4 — JavaScript and the DOM

This week turns the three places into one interactive explorer, adds a data page, and adds a small canvas game. Everything lives in the `week4/` folder; the earlier weekly pages stay untouched.

- `week4/index.html` — **Practice 1: one explorer screen.** Three buttons switch the visible place section and the Google Maps iframe at the same time, with no page reload. `week4/styles.css` and `week4/app.js` keep the CSS and JavaScript separate.
- `week4/statistics.html` — **Practice 2: two views of one dataset.** Reads `week4/data/population.csv` with Papa Parse and draws two Chart.js charts behind two tabs: a line chart (South Korea vs Japan, 1960–2024) and a bar chart (ten most populous countries, 2024), each with its own interpretation and source link.
- `week4/game.html` — **Practice 3: a small canvas game.** "Star Catcher" — move a basket with the mouse or a finger to catch falling stars and dodge rocks for 30 seconds. It has score, lives, a timer, a game-over result, and a restart button.

### How the data page works

The CSV comes from [DataHub](https://datahub.io/core/population) (original source: the World Bank). It has the columns `Country Name`, `Country Code`, `Year`, and `Value`, one row per country per year from 1960 to 2024. The line chart filters the `KOR` and `JPN` rows and maps `Year -> x` and `Value -> y`; the bar chart keeps only the `Year === "2024"` rows for a fixed list of ten country codes, so aggregate rows such as "World" never appear.

### Game improvement

After the first playable version, I slowed the starting fall speed and made the objects speed up gradually as the round goes on, so the game feels fair at the start and harder near the end. I also scaled the basket position from the pointer's screen coordinates using `getBoundingClientRect` so touching anywhere on the canvas on mobile maps correctly.

### AI assistance

I used an AI assistant (Copilot/TRAE) while building this week. One representative question I asked: *"Read `population.csv` with Papa Parse and draw a line chart of KOR and JPN per year, plus a bar chart of the top ten countries in 2024, behind two tabs."* The assistant drafted the code; I checked the CSV columns by hand, verified a few chart values against the raw numbers in the file, and typed the interpretations myself after comparing the figures.

## 5주차 · 나만의 취향 밸런스 게임

- 게임 주소: https://sunzhuochao11-png.github.io/campus-hotspots/week5/
- 게임 이름과 소개: **「같이 공강 보내도 괜찮을까?」** — 8가지 이지선다로 알아보는 나의 공강 취향 게임. 답을 마치면 결과 카드가 나오고, 친구와 같은 선택을 몇 개 했는지 비교할 수 있습니다.
- 게임의 대상과 주제를 선택한 이유: 같은 캠퍼스를 다니는 친구들을 대상으로, 평소 공강 시간을 어떻게 보내는지 이야기를 나누고 싶어서 "공강 취향"을 주제로 정했습니다. 지난주까지 만든 캠퍼스 소개 프로젝트와도 자연스럽게 이어집니다.
- 기본 예제에 없는 질문 (8개 모두 새로 작성): 공강 두 시간 · 점심 메뉴 · 친구와 보내는 법 · 집중 장소 · 쉬는 날 아침 · 새 장소 발견 · 시험 다음 날 · 공강 마지막 한 시간.
- 직접 만든 결과 이름·설명과 선택의 연결: 첫 번째 선택(0점)을 "편안" 방향, 두 번째 선택(1점)을 "탐험" 방향으로 맞추고, 결과를 **편안충전형 / 균형형 / 탐험충전형** 세 가지로 만들었습니다.
- 나만의 표현 한 가지와 구현한 위치: 결과 카드에 결과별 이모지(☕ ⚖️ 🗺️)와 **"추천 공강 활동" 한 줄**을 넣었습니다. `RESULTS` 객체의 `tip` 필드와 `renderResult()`에서 결과 카드에 표시합니다.
- 결과 분류 규칙과 동점 처리: 합계 점수가 4점 미만이면 편안충전형, 4점 초과면 탐험충전형, 정확히 4점(8문항의 절반)이면 균형형입니다.

### 저장 설계

- sessionStorage에 저장한 값과 이유: `week5.balance.draft` 키에 `{id, version, nickname, current, answers}`를 JSON으로 저장합니다. 작성 중인 답변이므로 새로고침이나 같은 탭의 페이지 이동에도 남아야 하지만, 탭을 닫으면 사라지는 것이 자연스러워 sessionStorage를 썼습니다.
- localStorage에 저장한 값과 이유: `week5.balance.history` 키에 완료 기록 배열(각 원소는 `{id, version, nickname, answers, result, time}`)을 저장합니다. 다음에 다시 방문했을 때도 지난 기록을 보고 비교해야 하므로 localStorage를 썼습니다. 최근 20개만 유지합니다.
- 내 데이터 조회·개별 삭제·전체 삭제 동작: "내 저장 데이터 보기"에서 현재 저장된 draft와 완료 기록을 표시합니다. 기록마다 "삭제" 버튼으로 해당 기록만 `filter()`로 제거해 다시 저장하고, "전체 삭제"로 두 키(`week5.balance.*`)를 `removeItem()`으로 지웁니다. 삭제 후에는 화면도 함께 갱신합니다.

### 확인 결과

- 브라우저와 실험 조건: Chrome/Edge (HTTPS 배포 주소에서 확인).
- 새로고침 / 독립적인 새 탭 / 탭 닫기 비교: 두 문항을 답한 뒤 새로고침하면 sessionStorage의 draft가 남아 "이어하기"로 복원됩니다. 같은 주소를 빈 새 탭에 붙여 넣으면 draft는 비어 있지만 localStorage의 완료 기록은 그대로 보입니다.
- 중복 저장 / 잘못된 데이터 / 삭제 후 재방문 확인: `finish()`에서 같은 `id`가 이미 기록에 있으면 다시 넣지 않아 중복이 생기지 않습니다. 잘못된 JSON(`{broken`)이나 배열이 아닌 값은 `loadDraft()`/`loadHistory()`가 `null`/`[]`로 돌려주어 기본값으로 계속 진행합니다. 삭제 후 재방문해도 지운 기록은 되살아나지 않습니다.
- 브라우저 저장값을 신뢰할 수 없는 이유: 저장값은 개발자 도구로 얼마든지 수정할 수 있고, 성적·정답 같은 값에 쓰면 사용자가 조작할 수 있습니다. 그래서 이 게임은 점수·정답 판정이 아니라 친구와의 놀이용으로만 사용합니다.
- 적용한 방어 방법: 별명을 `innerHTML`이 아니라 `textContent`로 표시해 `<b>` 같은 태그가 그대로 글자로 보이게 했습니다. 답변은 `validAnswers()`로 질문 ID와 선택 값(0/1)만 허용하고, 버전이 다른 기록은 비교에서 제외합니다.

### AI 활용

- 도움받은 작업: 게임의 저장·복원·삭제 구조 설계와 질문/결과 문구 다듬기.
- 대표 질문 한 개: "8가지 이지선다 취향 게임에서 sessionStorage로 작성 중인 답변을, localStorage로 완료 기록을 저장하고, 이어하기·개별 삭제·전체 삭제가 동작하게 해 줘."
- 직접 수정·검증한 내용: 주제와 8개 질문·결과 유형·추천 문구를 직접 정했고, `validAnswers()` 검증 로직과 `filter()` 기반 개별 삭제를 직접 확인했습니다. 브라우저 개발자 도구에서 새로고침·새 탭·삭제 후 재방문을 각각 실험해 동작을 검증했습니다.

## 6주차 · Flask 서버 계산 실습

이번 주부터는 브라우저가 서버의 Python(Flask)에 계산을 맡깁니다. `week6/` 폴더에 이미지 처리 앱과 서버 TTS 앱을 만들었습니다.

### 실습 1 · 이미지 처리

- Render 주소: (Render 계정으로 배포 필요 — 아래 "Render 배포" 참고) 배포 후 `https://<서비스이름>.onrender.com`
- 휴대폰 확인 화면: 휴대폰에서 Render 주소를 열어 작은 JPEG/PNG를 업로드하고 원본·결과·처리 시간을 확인합니다.
- 내가 수정한 내용: 이미지 앱을 "캠퍼스 사진 실험실"로 꾸미고, 결과 영역에 알고리즘/서버/왕복 시간을 표시하도록 했습니다.
- 브라우저가 보내는 값 / 서버가 돌려주는 값: 브라우저는 `FormData`(image 파일, operation, kernel)를 `POST /api/process`로 보내고, 서버는 OpenCV로 처리한 PNG와 `X-Compute-Ms`·`X-Processing-Ms` 헤더를 돌려줍니다.
- 세 처리 방법의 결과: 흑백(`cvtColor`), 흐림(`GaussianBlur`), 윤곽선(`Canny`)이 각각 올바른 PNG를 반환했습니다.
- 크기·커널을 바꿔 측정한 시간 표(로컬, sample.png 720×480):

| 조건 | 알고리즘(ms) | 서버(ms) |
| --- | ---: | ---: |
| Grayscale | 10.80 | 11.61 |
| Edge | 5.57 | 6.61 |
| Blur, kernel 31 | 5.98 | 10.40 |

- 오류 확인: 파일 없음·지원하지 않는 처리·짝수 커널 모두 400을 반환했습니다.

**Render 배포 단계별 안내 (클릭 순서):**

준비: `week6/app.py`, `requirements.txt`, `templates/`, `static/`이 GitHub 저장소에 올라가 있는지 확인합니다(`git push` 완료 상태).

1. **로그인** — `https://render.com` 접속 → 우측 상단 **Sign in** → **GitHub** 계정으로 로그인(또는 GitHub로 회원가입).
2. **새 서비스** — 로그인 후 Dashboard에서 상단 **New +** → **Web Service** 선택.
3. **GitHub 연결** — 처음이라면 "Connect account"로 GitHub 권한을 승인합니다. 이미 연결되어 있으면 이 단계는 건너뜁니다.
4. **저장소 선택** — 목록에서 `sunzhuochao11-png/campus-hotspots`를 찾아 **Connect** 클릭.
5. **설정 입력** — 아래 값으로 채웁니다:
   - **Name**: `campus-hotspots-week6` (원하는 이름)
   - **Region**: Singapore (또는 가까운 지역)
   - **Branch**: `master`
   - **Root Directory**: `week6`
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app --bind 0.0.0.0:$PORT --workers 1 --threads 2 --timeout 120`
   - **Instance Type**: `Free`
   - **Health Check Path**: `/health`
6. **환경 변수** — **Advanced → Environment Variables → Add Environment Variable**에서 Key `PYTHON_VERSION`, Value `3.12.12` 추가.
7. **생성** — 화면 맨 아래 **Create Web Service** (또는 **Deploy Web Service**) 클릭.
8. **로그 확인** — 로그에서 `pip install ...`(패키지 설치)와 `Starting service with 'gunicorn ...'`가 보이는지 확인합니다. 실패하면 마지막 줄이 아니라 **처음 나온 오류**를 찾습니다.
9. **상태 확인** — 상태가 **Live**가 되면 `https://<이름>.onrender.com/health`에서 `{"status":"ok"}` 확인.
10. **휴대폰 테스트** — 휴대폰에서 `https://<이름>.onrender.com`을 열고 작은 JPEG/PNG를 업로드해 처리 결과를 확인합니다(로컬 `127.0.0.1`이나 GitHub Pages 주소가 아닌 Render 주소 사용).

참고: Free 웹 서비스는 요청이 없으면 잠들어 첫 접속이 느릴 수 있고, 업로드는 영구 저장하지 않습니다.

### 실습 2 · 서버 TTS

- 실행 명령과 로컬 주소:
  ```
  python -m pip install -r requirements-tts.txt
  python -m piper.download_voices en_US-lessac-low --download-dir models
  python -m flask --app tts_app run --debug --port 5000
  ```
  → `http://127.0.0.1:5000/tts`
- 사용한 모델 이름·언어·출처: `en_US-lessac-low` (영어, Piper 프로젝트가 제공하는 ONNX 음성 모델).
- 내가 정한 사용 상황과 추가한 요소: "캠퍼스 안내 방송" 상황으로 정하고, 안내 문장 3개(인사·전시 안내·길 안내)를 바로 채워 넣는 버튼을 추가했습니다.
- 서로 다른 문장 두 개의 파형·길이 확인: 짧은 문장(87,596 bytes)과 긴 문장(135,724 bytes)이 서로 다른 크기의 WAV로 생성되어 입력에 따라 음성이 달라짐을 확인했습니다.
- 생성 시간·음성 길이·WAV 크기가 보이는 결과 화면: 서버는 `X-Processing-Ms`, 브라우저는 `decodeAudioData()`의 `duration`과 `blob.size`를 표시하고 Canvas에 파형을 그립니다.
- 요청·응답 확인 기록: `POST /api/tts`에 JSON `{text, length_scale}`을 보내 `200 · audio/wav`를 받았고, 빈 문장은 400, 모델이 없으면 503을 반환합니다.

**Windows 참고:** 사용자 폴더에 한글 등 비 ASCII 문자가 있으면 espeak-ng가 데이터를 읽지 못합니다. `tts_app.py`의 `_resolve_espeak_data_dir()`가 이 경우 `espeak-ng-data`를 `C:\Users\Public\piper_espeak`로 복사해 해결합니다.

### AI 활용

- 도움받은 작업과 대표 질문: "Flask에서 이미지를 FormData로 받아 OpenCV로 흑백/흐림/윤곽선 처리한 PNG를 돌려주고, Piper로 영어 문장을 WAV로 합성하는 앱을 만들어 줘."
- 직접 수정한 부분: Piper 1.9의 `SynthesisConfig` API 변경과 Windows 비 ASCII 경로 문제를 직접 확인해 `tts_app.py`를 수정했습니다. 이미지 앱의 제한(5 MiB·800만 픽셀·홀수 커널) 검사와 오류 응답을 직접 작성했습니다.
- 실행하여 확인한 내용: 로컬에서 `/health`, 이미지 세 처리, TTS 두 문장, 빈 입력·잘못된 옵션 오류까지 모두 실행해 동작을 검증했습니다.

## 7주차 · 로그인하는 한 줄 게시판

이번 주에는 Flask 세션과 SQLite로 **가입·로그인 → 글 작성·삭제 → 신고·관리 화면**까지 이어지는 한 줄 게시판을 만들었습니다. 주제는 지금까지의 캠퍼스 프로젝트와 이어지는 **"캠퍼스 핫스팟 한 줄 추천"** 입니다.

- Render 서비스 URL: https://campus-hotspots-week7-md38.onrender.com
- 소스 위치: `week7/` 폴더

### 주제와 내가 바꾼 부분

- `app.py`: `BOARD_TITLE`을 "캠퍼스 핫스팟 한 줄 추천", `BOARD_QUESTION`을 "공강 시간에 추천하는 캠퍼스 장소는 어디인가요?"로 변경.
- `templates/comments.html`: 문구를 캠퍼스 핫스팟 주제에 맞게 바꾸고, 작성 칸에 예시 답변(placeholder)과 빈 목록 초대 문구를 추가.
- `templates/base.html`: 푸터 문구를 캠퍼스 핫스팟 주제로 변경.
- `static/style.css`: 파란색 계열을 초록색 캠퍼스 테마로 변경.

### 로컬 실행 명령

```text
cd week7
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
set "SECRET_KEY=<64자리 무작위 값>"
.\.venv\Scripts\python -m flask --app app init-db
.\.venv\Scripts\python -m flask --app app run --debug --port 5000
```

### 확인 결과

- 두 계정 확인: A가 글을 올리면 B도 같은 글을 보고, B에게는 A의 글 삭제 버튼이 없으며 서버도 B의 삭제 요청을 403으로 거부합니다.
- 관리 기능: 관리자만 `/admin`에 들어갈 수 있고(일반 계정은 403), 글 검색·신고된 글만 보기·관리자 삭제·계정 차단·연습 데이터 생성/삭제를 확인했습니다.
- 그 외 검증: 중복 아이디 가입 실패, 잘못된 비밀번호 로그인 실패, 중복 신고 400, 1분에 글 3개 제한, CSRF 값 없는 POST 400을 확인했습니다.

### Render 배포

- Root Directory `week7`, Language `Python 3`, Build `pip install -r requirements.txt`, Start `python -m flask --app app init-db && python -m flask --app app ensure-admin && gunicorn app:app --bind 0.0.0.0:$PORT --workers 1 --threads 2`, Free 인스턴스.
- 환경 변수: `SECRET_KEY`, `WEEK7_ADMIN_USERNAME`, `WEEK7_ADMIN_PASSWORD`, `APP_HTTPS=1`, `PYTHON_VERSION=3.12.12`. 관리자 ID·PW와 `SECRET_KEY`는 공개 저장소·README에 넣지 않고 사이버캠퍼스 제출란에만 적습니다.

### AI 활용

- 도움받은 작업과 대표 질문: "Flask 세션과 SQLite로 가입·로그인·글 작성·삭제·신고·관리 화면을 구현하고 Render에 배포해 줘."
- 직접 수정·검증한 내용: 주제 문구와 초록색 테마, 예시 답변·초대 문구를 직접 정했고, 로컬 테스트 클라이언트로 가입·로그인·글·신고·차단·연습 데이터 생성을 전부 실행해 검증했습니다.