# WellLife 120 (동네 영어 아저씨 × WellLife 120)

> **120세 장수 시대를 대비하는 맞춤 영양소·음식 큐레이션 & AI 건강 상담 & 건강 관리사 도전 플랫폼**

---

## 1. 프로젝트 개요

* **프로젝트명:** WellLife 120 (`welllife-120`)
* **기획 의도:** 특정 건강기능식품 브랜드를 직접적으로 앞세우지 않고, **혈압 관리·알러지 & 면역 케어·피로회복·관절·눈 건강·수면 & 장 건강** 등 일상 속 건강 고민을 중심으로 핵심 영양소와 도움 되는 음식을 큐레이션하는 웹 서비스입니다.
* **확장 목적:** 단순 정보 조회를 넘어 **Gemini AI 맞춤 건강 상담**과 **건강 관리사(웰빙 파트너) 도전 신청** 기능을 결합해, 부트캠프 제출용 포트폴리오 완성도와 실제 고객 유입·참여 흐름(조회 → 상담 → 신청 → 관리자 확인)을 모두 구현했습니다.
* **브랜딩:** 상단 네비게이션 좌측에 `동네 영어 아저씨 | WellLife 120` 브랜딩을 배치해 기존 교육·콘텐츠 채널과 자연스럽게 연결했습니다.

---

## 2. 주요 기능

1. **건강 고민별 맞춤 큐레이션 (`GET /api/health`)**
   * 키워드 검색(예: 혈압, 알러지, 피로, 관절, 눈, 수면) 및 해시태그 버튼 필터링 지원
   * 카테고리별 사진, 추천 영양소, 도움 되는 음식, 일상 관리 팁을 카드 형태로 제공
2. **AI 120세 건강 상담소 (`POST /api/ai-consult`)**
   * 사용자가 자유롭게 증상이나 고민을 입력하면 Google **Gemini API (`gemini-2.5-flash`)**가 추천 영양소·음식·생활 팁을 친절하게 답변
3. **건강 관리사(웰빙 파트너) 도전 신청 (`POST /api/apply`)**
   * 이름/닉네임, 연락처, 관심 분야, 한 줄 각오를 입력받아 `data/applications.json`에 신청 일시와 함께 자동 저장
4. **관리자 신청 목록 페이지 (`/static/admin.html`, `GET /api/applications`)**
   * 접수된 건강 관리사 도전 신청 내역을 최신순 테이블로 한눈에 확인

---

## 3. 기술 스택

| 구분 | 사용 기술 |
| --- | --- |
| **Backend** | Python, FastAPI, Uvicorn, Pydantic |
| **AI 연동** | Google GenAI SDK (`google-genai`), Gemini 2.5 Flash |
| **Frontend** | HTML5, CSS3, Vanilla JavaScript (Fetch API) |
| **Data Storage** | JSON (`data/health_guide.json`, `data/applications.json`) |
| **환경 관리** | `venv` (가상환경), `python-dotenv` (`.env`) |
| **배포** | GitHub + Render |

---

## 4. 프로젝트 폴더 구조

```text
welllife-120/
├── main.py                # FastAPI 서버, API 엔드포인트(조회·AI상담·신청·목록)
├── requirements.txt       # 설치된 파이썬 패키지 목록
├── .env                   # Gemini API 키 보관 (GitHub 업로드 제외)
├── .gitignore             # venv/, .env 업로드 방지 설정
├── README.md              # 프로젝트 문서 (현재 파일)
├── data/
│   ├── health_guide.json  # 건강 고민별 영양소·음식·이미지·팁 데이터
│   └── applications.json  # 건강 관리사 도전 신청 내역 (신청 시 자동 생성)
└── static/
    ├── index.html         # 메인 페이지 (배너, 검색, 카드, AI 상담, 신청 폼)
    └── admin.html         # 관리자 페이지 (신청자 목록 조회)
```

---

## 5. 처음부터 완성까지 상세 작업 과정

### 1단계: 작업 폴더 생성 및 가상환경 설정
VS Code 터미널(PowerShell)에서 프로젝트 폴더를 만들고 파이썬 가상환경을 활성화합니다.
```bash
mkdir welllife-120
cd welllife-120
code .

python -m venv venv
.\venv\Scripts\activate
```
*(성공 시 터미널 줄 맨 앞에 `(venv)` 표시)*

### 2단계: 필수 패키지 설치
FastAPI 서버 실행 도구와 Gemini AI 연동 패키지를 설치합니다.
```bash
pip install fastapi uvicorn google-genai python-dotenv
```

### 3단계: 하위 폴더 및 기본 데이터 파일 생성
* `data/` 폴더 생성 → `data/health_guide.json` 파일에 6가지 건강 카테고리(혈압, 알러지, 피로, 관절, 눈, 수면/장)의 `id`, `category`, `image`, `keywords`, `nutrients`, `foods`, `tip` 데이터 작성
* `static/` 폴더 생성 → `index.html`, `admin.html` 배치 *(웹에서 보여줄 이미지는 `data/`가 아니라 `static/images/`에 넣어야 접근 가능)*

### 4단계: FastAPI 백엔드 서버 구축 (`main.py`)
* `GET /`: `static/index.html` 메인 화면 반환
* `GET /api/health?keyword=...`: `health_guide.json`에서 키워드 매칭 결과 반환
* `POST /api/apply`: 신청서 데이터 검증(`CoachApplication`) 후 `data/applications.json`에 저장
* `GET /api/applications`: 관리자 페이지용 신청 목록 반환
* `POST /api/ai-consult`: `.env`에서 `GEMINI_API_KEY`를 불러와 Gemini 2.5 Flash 모델로 맞춤 건강 답변 반환
* *(참고)* `GET /favicon.ico`의 `404 Not Found`나 `304 Not Modified` 로그는 브라우저 캐시·아이콘 요청으로 인한 정상 동작

### 5단계: 프론트엔드 UI 구성 (`static/index.html`, `static/admin.html`)
* 상단 고정 네비게이션 바(`동네 영어 아저씨 | WellLife 120`, 메뉴 링크, 관리자 버튼)
* 웰빙 배경 이미지가 적용된 메인 히어로 배너
* 검색창 및 해시태그 버튼(`#혈압 관리`, `#알러지·면역` 등)과 사진 포함 카드 그리드
* `AI 120세 건강 상담소` 질문 입력창 및 비동기 답변 영역 (`askAi()` 함수를 별도 `<script>` 블록으로 분리)
* `건강 관리사(웰빙 파트너) 도전 신청` 폼 및 전송 결과 안내

### 6단계: 환경 변수 설정 (`.env`) 및 트러블슈팅
프로젝트 루트(`main.py`와 같은 위치)에 `.env` 파일을 만들고 API 키를 입력합니다.
```env
GEMINI_API_KEY=여기에_발급받은_API_키_입력
```
* **주의:** `.env` 파일이 없거나 키가 비어 있으면 `ValueError: No API key was provided.` 에러가 발생합니다.
* **주의:** `health_guide.json` 작성 시 중복 객체나 오타(빨간 줄)가 없도록 확인합니다.
* **주의:** HTML 내 기존 `<script>` 닫는 태그(`</script>`)가 빠지면 JS 문법 오류가 발생하므로 태그 쌍을 맞춰줍니다.

### 7단계: 로컬 서버 실행 및 테스트
```bash
uvicorn main:app --reload
```
* **메인 페이지:** `http://127.0.0.1:8000`
* **API 테스트 문서(Swagger):** `http://127.0.0.1:8000/docs`
* **관리자 신청 목록:** `http://127.0.0.1:8000/static/admin.html`

> **Tip:** Node.js 기반 프로젝트(`node server.js`)와 달리 본 프로젝트는 Python(FastAPI) 기반이므로 `uvicorn` 명령어로만 실행합니다.

### 8단계: GitHub 업로드 및 Render 배포
1. 패키지 목록 파일 생성
   ```bash
   pip freeze > requirements.txt
   ```
2. `.gitignore` 파일 생성 (보안 및 용량 관리)
   ```text
   venv/
   .env
   ```
3. GitHub 저장소에 푸시
   ```bash
   git init
   git add .
   git commit -m "WellLife 120 complete"
   git branch -M main
   git remote add origin https://github.com/본인아이디/welllife-120.git
   git push -u origin main
   ```
4. [Render](https://render.com)에서 **New + → Web Service** 생성 후 저장소 연결
   * **Build Command:** `pip install -r requirements.txt`
   * **Start Command:** `uvicorn main:app --host 0.0.0.0 --port $PORT`
   * **Environment Variables:** Key에 `GEMINI_API_KEY`, Value에 실제 API 키 등록

---

## 6. 향후 개선 계획
* JSON 파일 저장 방식에서 **Supabase DB** 연동으로 전환해 배포 환경에서도 신청 내역 영구 보관
* `static/images/` 폴더에 자체 제작 웰빙·식재료 이미지 추가 및 카드별 개별 이미지 적용
* 관리자 페이지 비밀번호 보호 기능 추가
