# main.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import sqlite3
from typing import List, Dict, Any

app = FastAPI(title="KHNP 교육과정 데이터 백엔드 API")

# 클라이언트 웹 페이지(프론트엔드)에서 차단 없이 API를 호출할 수 있도록 CORS 설정을 허용합니다.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DB_FILE = "education.db"

def get_db_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row  # 결과를 딕셔너리 형태로 편하게 받기 위한 설정
    return conn

@app.get("/")
def read_root():
    return {"message": "KHNP 데이터 백엔드 API가 정상 작동 중입니다."}

# 1. 전체 교육과정 데이터 조회 API
@app.get("/api/courses", response_model=List[Dict[str, Any]])
def get_all_courses():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        # 데이터베이스의 courses 테이블에서 모든 데이터를 조회합니다.
        cursor.execute("SELECT * FROM courses")
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"데이터베이스 조회 오류: {str(e)}")

# 2. 새로운 데이터 추가 API (예시 구조)
class CourseData(BaseModel):
    # 엑셀의 컬럼 구조에 맞게 수정하여 사용 가능합니다.
    title: str
    description: str = None

@app.post("/api/courses")
def create_course(course: CourseData):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        # 주의: 아래 쿼리문은 엑셀 컬럼명에 맞춰 테이블 구조가 정의되어 있어야 합니다.
        # 여기서는 동작 예시를 보여줍니다.
        cursor.execute(
            "INSERT INTO courses (title, description) VALUES (?, ?)",
            (course.title, course.description)
        )
        conn.commit()
        conn.close()
        return {"status": "success", "message": "데이터가 성공적으로 저장되었습니다."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"데이터 추가 오류: {str(e)}")