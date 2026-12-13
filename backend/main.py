import os
import sys
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    _env_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".env")
    if os.path.exists(_env_path):
        with open(_env_path, "r", encoding="utf-8") as _ef:
            for _line in _ef:
                _line = _line.strip()
                if _line and not _line.startswith("#") and "=" in _line:
                    _k, _v = _line.split("=", 1)
                    os.environ.setdefault(_k.strip(), _v.strip().strip('"').strip("'"))
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from typing import Optional

# Add parent directory to sys.path for backend imports
PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_DIR)

from backend.rag_engine import query_rag_system
from backend.llm_engine import ask_llm_assistant, scan_admission_document
from backend.eval_engine import run_prompt_evaluation_matrix
from backend.karnataka_engine import (
    calculate_karnataka_scholarship,
    get_karnataka_college_recommendations,
    KARNATAKA_COLLEGES,
)

app = FastAPI(
    title="ScholarGuide AI",
    description="Karnataka Admission & Scholarship RAG Assistant",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class RAGQueryRequest(BaseModel):
    query: str


class LLMQueryRequest(BaseModel):
    prompt: str
    model_mode: str = "auto"
    prompt_strategy: str = "few_shot_cot"


class KarnatakaScholarshipRequest(BaseModel):
    category: str = Field("SC", json_schema_extra={"example": "SC"})
    annual_income: float = Field(1.8, json_schema_extra={"example": 1.8})
    is_kannada_medium: bool = Field(False, json_schema_extra={"example": False})
    is_rural: bool = Field(False, json_schema_extra={"example": False})
    kcet_rank: int = Field(5000, json_schema_extra={"example": 5000})
    tuition_fee: float = Field(112000.0, json_schema_extra={"example": 112000.0})


class KarnatakaGuideRequest(BaseModel):
    search_query: Optional[str] = Field(None, json_schema_extra={"example": "E001"})
    entrance_exam: str = Field("KCET", json_schema_extra={"example": "KCET"})
    rank: int = Field(2500, json_schema_extra={"example": 2500})
    category: str = Field("General", json_schema_extra={"example": "General"})
    preferred_branch: str = Field("CSE", json_schema_extra={"example": "CSE"})
    max_budget: float = Field(5.0, json_schema_extra={"example": 5.0})


@app.get("/api/health")
def health_check():
    return {"status": "online", "system": "ScholarGuide AI — Karnataka Admission & Scholarship RAG Assistant", "version": "1.0.0"}


# 1. RAG & LLM Assistant
@app.post("/api/rag/query")
def rag_query(req: RAGQueryRequest):
    return query_rag_system(req.query)


@app.post("/api/llm/assistant")
def llm_assistant(req: LLMQueryRequest):
    return ask_llm_assistant(
        req.prompt,
        model_mode=req.model_mode,
        prompt_strategy=req.prompt_strategy,
    )


@app.get("/api/eval/run")
def eval_prompt_matrix(model_mode: str = "local_rag"):
    return run_prompt_evaluation_matrix(model_mode=model_mode)


@app.post("/api/multimodal/scan")
async def multimodal_scan(file: UploadFile = File(...)):
    content = await file.read()
    return scan_admission_document(
        file_bytes=content,
        filename=file.filename or "document.png",
        mime_type=file.content_type or "image/png",
    )


# 2. Karnataka Admission Guidance & Scholarship Assistant Endpoints
@app.get("/api/karnataka/colleges")
def get_karnataka_colleges_list():
    return KARNATAKA_COLLEGES


@app.post("/api/karnataka/scholarship-check")
def karnataka_scholarship_check(req: KarnatakaScholarshipRequest):
    return calculate_karnataka_scholarship(
        category=req.category,
        annual_income=req.annual_income,
        is_kannada_medium=req.is_kannada_medium,
        is_rural=req.is_rural,
        kcet_rank=req.kcet_rank,
        tuition_fee=req.tuition_fee,
    )


@app.post("/api/karnataka/college-guide")
def karnataka_college_guide(req: KarnatakaGuideRequest):
    return get_karnataka_college_recommendations(
        search_query=req.search_query,
        entrance_exam=req.entrance_exam,
        rank=req.rank,
        category=req.category,
        preferred_branch=req.preferred_branch,
        max_budget=req.max_budget,
    )


# 3. Static Frontend Web UI Mount
FRONTEND_DIR = os.path.join(PROJECT_DIR, "frontend")
if os.path.exists(FRONTEND_DIR):
    app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")


@app.get("/")
def read_root():
    index_file = os.path.join(FRONTEND_DIR, "index.html")
    if os.path.exists(index_file):
        return FileResponse(index_file, headers={"Cache-Control": "no-store"})
    return {"message": "Guidance, Scholarship & RAG Assistant API is active. Access /docs for OpenAPI specifications."}


if __name__ == "__main__":
    import uvicorn
    print("Starting FastAPI server on http://localhost:8000 ...")
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
