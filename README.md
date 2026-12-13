# ScholarGuide AI — Karnataka Admission & Scholarship RAG Assistant

A focused engineering-college admission decision-support platform for Karnataka students, combining a **Karnataka KCET/COMEDK Guide & Scholarship Calculator** with a **Source-Grounded RAG & AI Assistant**.

## What it includes

- **Karnataka Admission Guide**: Searchable KCET, COMEDK, and Management quota college matcher with KEA codes, branch-wise cutoffs, placements, and official portal links.
- **Scholarship & Fee Concession Calculator**: Estimates eligibility for SSP Post-Matric SC/ST fee reimbursement, BCWD EPass concessions, AICTE TFW, and Vidyasiri hostel allowance.
- **RAG & AI Decision Assistant**: Retrieval-Augmented Generation over bundled official admission & fee documents (`data/rag_documents/`) with optional Gemini (`GEMINI_API_KEY`) or OpenAI (`OPENAI_API_KEY`) enhancement and a local TF-IDF + college-data fallback.

## Project layout

```text
|- api/index.py             # Vercel serverless entrypoint
|- backend/
|  |- main.py               # FastAPI app & API routes
|  |- karnataka_engine.py   # Karnataka college guide & scholarship calculator
|  |- rag_engine.py         # TF-IDF document retriever
|  `- llm_engine.py         # Gemini / OpenAI / local RAG assistant
|- data/rag_documents/      # Grounding text documents for RAG
|- frontend/                # Static HTML, CSS, and JavaScript UI
|- main.py                  # Local uvicorn entrypoint
`- requirements.txt
```

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m uvicorn backend.main:app --reload
```

Open [http://localhost:8000](http://localhost:8000) (API docs at [http://localhost:8000/docs](http://localhost:8000/docs)).

## Key API endpoints

| Area | Endpoint |
| --- | --- |
| Health | `GET /api/health` |
| Karnataka Guide & Scholarships | `GET /api/karnataka/colleges`, `POST /api/karnataka/scholarship-check`, `POST /api/karnataka/college-guide` |
| RAG & AI Assistant | `POST /api/rag/query`, `POST /api/llm/assistant` |

## Environment variables

Copy `.env.example` to `.env` and set `GEMINI_API_KEY` (and optionally `HF_TOKEN` for open-weight models) for live LLM responses. Without API keys, `/api/llm/assistant` automatically uses local RAG document retrieval and Karnataka college data.
