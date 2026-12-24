import json
import os
from datetime import datetime
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi import Response
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from openai import OpenAI
from pydantic import BaseModel

# 1. .env 파일에서 환경변수 불러오기
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "").strip()
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini").strip()

# 2. OpenAI 클라이언트 안전하게 초기화
client = OpenAI(api_key=OPENAI_API_KEY) if OPENAI_API_KEY else None

app = FastAPI(title="WellLife 120 API")

os.makedirs("static", exist_ok=True)
os.makedirs("data", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

HEALTH_FILE = "data/health_guide.json"
APPLY_FILE = "data/applications.json"


def load_json(path, default):
    if not os.path.exists(path):
        return default
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


class AiQuestion(BaseModel):
    question: str


class CoachApplication(BaseModel):
    name: str
    contact: str
    interest: str
    message: str = ""


@app.get("/")
def read_root():
    return FileResponse("static/index.html")


@app.get("/favicon.ico", include_in_schema=False)
def favicon():
    return Response(status_code=204)


@app.get("/api/health")
def get_health_info(keyword: str = ""):
    data = load_json(HEALTH_FILE, [])
    if not keyword:
        return data
    return [
        item for item in data
        if keyword in item.get("category", "")
        or any(keyword in k for k in item.get("keywords", []))
    ]


@app.post("/api/apply")
def apply_coach(application: CoachApplication):
    records = load_json(APPLY_FILE, [])
    new_record = {
        "name": application.name,
        "contact": application.contact,
        "interest": application.interest,
        "message": application.message,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    records.append(new_record)
    with open(APPLY_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)
    return {
        "status": "success",
        "message": f"{application.name}님, 건강 관리사 도전 신청이 접수되었습니다!",
    }


@app.get("/api/applications")
def get_applications():
    return load_json(APPLY_FILE, [])


@app.post("/api/ai-consult")
@app.post("/api/ask")
def ai_consult(body: AiQuestion):
    question = body.question.strip()
    if not question:
        return {"answer": "건강 고민이나 질문을 먼저 입력해 주세요."}

    if not client or not OPENAI_API_KEY:
        return {
            "answer": "OPENAI_API_KEY가 비어 있습니다. .env 파일이나 Render의 Environment 설정을 확인한 뒤 서버를 재시작해 주세요."
        }

    try:
        response = client.chat.completions.create(
            model=OPENAI_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "당신은 120세 장수 시대를 대비하는 친절한 웰빙 건강 관리사입니다. "
                        "특정 브랜드를 직접 언급하지 말고, 사용자의 고민에 대해 "
                        "1) 추천 영양소 2) 도움 되는 음식 3) 일상 관리 팁 "
                        "을 5~6줄 이내로 쉽고 따뜻하게 답변해 주세요."
                    ),
                },
                {"role": "user", "content": question},
            ],
        )
        return {"answer": response.choices[0].message.content}
    except Exception as e:
        print(f"[OpenAI 오류] {type(e).__name__}: {e}")
        return {"answer": f"AI 상담 중 오류가 발생했습니다. ({type(e).__name__}: {e})"}