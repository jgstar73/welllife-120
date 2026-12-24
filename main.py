from fastapi import FastAPI
from fastapi import Response
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from datetime import datetime
import json
import os
from google import genai
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

class AiQuestion(BaseModel):
    question: str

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

class CoachApplication(BaseModel):
    name: str
    contact: str
    interest: str
    message: str = ""

@app.get("/")
def read_root():
    return FileResponse("static/index.html")

@app.get("/api/health")
def get_health_info(keyword: str = ""):
    data = load_json(HEALTH_FILE, [])
    if not keyword:
        return data
    return [
        item for item in data
        if keyword in item["category"] or any(keyword in k for k in item["keywords"])
    ]

@app.post("/api/apply")
def apply_coach(application: CoachApplication):
    records = load_json(APPLY_FILE, [])
    new_record = {
        "name": application.name,
        "contact": application.contact,
        "interest": application.interest,
        "message": application.message,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    records.append(new_record)
    with open(APPLY_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)
    return {
        "status": "success",
        "message": f"{application.name}님, 건강 관리사 도전 신청이 접수되었습니다!"
    }

@app.get("/api/applications")
def get_applications():
    return load_json(APPLY_FILE, [])

@app.get("/favicon.ico", include_in_schema=False)
def favicon():
    return Response(status_code=204)

@app.post("/api/ai-consult")
def ai_consult(body: AiQuestion):
    prompt = f"""
당신은 120세 장수 시대를 대비하는 친절한 웰빙 건강 관리사입니다.
특정 브랜드를 직접 언급하지 말고, 사용자의 고민에 대해
1) 추천 영양소 2) 도움 되는 음식 3) 일상 관리 팁
을 5~6줄 이내로 쉽고 따뜻하게 답변해 주세요.

사용자 고민: {body.question}
"""
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        return {"answer": response.text}
    except Exception as e:
        return {"answer": "AI 상담 중 잠시 오류가 발생했습니다. API 키 설정을 확인해 주세요."}