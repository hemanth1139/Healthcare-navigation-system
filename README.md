# 🏥 Healthcare Navigation System (ArogyaPath)

A rule-guarded LLM healthcare navigation platform that combines multi-turn symptom intake, an upward-only urgency floor, retrieval-augmented generation (RAG) over government health schemes and clinical guidelines, criterion-level scheme eligibility checking, and geospatial facility discovery over a Tamil Nadu facility registry. This repository also contains the full evaluation harness (experiments E1–E8), all datasets, and all reported results for the accompanying research paper.

> **Research prototype — advisory only, not a medical device.** All evaluation data is synthetic; no real patient data is used. The urgency floor is a deterministic safety layer over an LLM, not a clinically validated triage system.

---

## 📋 Table of Contents

- [Project Overview](#-project-overview)
- [Research Evaluation (E1–E8)](#-research-evaluation-e1e8)
- [Datasets & Results](#-datasets--results)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Features](#-features)
- [Prerequisites](#-prerequisites)
- [Environment Setup](#-environment-setup)
- [Running the Backend](#-running-the-backend)
- [Running the Frontend](#-running-the-frontend)
- [Running the Evaluations](#-running-the-evaluations)
- [API Reference](#-api-reference)
- [Database](#-database)

---

## 🔍 Project Overview

The Healthcare Navigation System bridges the gap between citizens and India's public healthcare infrastructure. It combines:

- **Symptom intake & triage** — a LangGraph conversational agent (Groq gpt-oss models) with a deterministic offline finite-state fallback, a 35-symptom extractor, and 23 clinical decision rules.
- **Upward-only urgency floor** — `U_final = max(U_LLM, U_rule)`: deterministic rules can raise but never lower LLM-assigned urgency.
- **RAG over schemes & guidelines** — 20 government schemes (269 chunks) and 20 clinical guidelines (360 child chunks), embedded with `all-MiniLM-L6-v2`, fused with BM25 (`α=0.6`), reranked (cross-encoder or lexical fallback), with heuristic abstention.
- **Eligibility engine** — deterministic `PASS / FAIL / UNKNOWN / NOT_REQUIRED` criterion evaluation; an LLM explains verdicts without altering them.
- **Facility discovery** — merged CMCHIS + PM-JAY + Nammai Kakkum registry (3,171 Tamil Nadu facilities), Overpass fallback, Haversine + OSRM routing.

The system uses Google Gemini and Groq LLMs. See `results/REPO_MAP.md` for a detailed module map.

---

## 🧪 Research Evaluation (E1–E8)

The `eval/` directory contains the reproducible evaluation harness for the paper:

| Experiment | What it measures | Key script |
|---|---|---|
| **E1** | Triage safety on 100 guideline-derived vignettes (30 dev / 70 test), 6 arms incl. LLM-only, rules-off, and three urgency-floor configurations | `eval/run_e1.py` |
| **E2** | Implementation check that the urgency merge is upward-only (property test) | `eval/run_e2.py` |
| **E3** | Retrieval NDCG@5 / Hit@5 / MRR on scheme & guideline corpora + faithfulness judging | `eval/run_e3.py` |
| **E4** | Eligibility conformance: rule engine vs. specification oracle on 800 profiles, vs. LLM baselines | `eval/run_e4.py`, `eval/run_e4_longctx.py` |
| **E5** | Facility registry audit — out-of-bounding-box coordinate check on 200 sampled facilities | `eval/run_e5.py` |
| **E6** | End-to-end latency timings (p50/p95) over recorded sessions | `eval/run_e6.py` |
| **E7** | Demographic-sensitivity audit (360 swaps × 2 floor configs) | `eval/run_e7.py`, `eval/run_e7_ue.py` |
| **E8** | Per-user document-store isolation unit tests | `eval/run_pytest_audit.py` + `backend/tests/` |

Hyperparameters (`α`, `τ`) and the floor configuration were selected on the dev split (seed 42) before the test evaluation; all LLM calls used temperature 0 with disk-cached responses (`results/llm_cache/`, configured in `eval/config.yaml`).

---

## 📊 Datasets & Results

| Path | Contents |
|---|---|
| `data/vignettes/` | E1 dataset: `vignettes_draft.jsonl`, `gold.jsonl` (author-labeled tiers + gold symptoms), `annotation_sheet_A/B.csv` |
| `data/tamil_tanglish/` | Language assets of the earlier Tamil/Tanglish prototype: Tanglish lexicon, multilingual keywords, symptom ontology (with `label_ta`), native-speaker review sheet, and synthetic trilingual eval CSVs |
| `hospital/` | Facility source registries: CMCHIS, PM-JAY, Nammai Kakkum CSVs + merged `empanelment_registry` |
| `backend/healthcare_schemes.json` | 20 schemes, 269 chunks (scheme corpus for E3/E4) |
| `backend/clinical_guidelines.json` | 20 de-identified guidelines, 80 sections, 360 child chunks (guideline corpus for E3) |
| `results/` | All reported metrics, per-item predictions, raw sessions, timings, faithfulness reviews, and the LLM cache |

`results/SUMMARY.md`, `results/REPO_MAP.md`, and `results/FIX_LOG.md` document the analysis pipeline and known caveats.

---

## 🛠 Tech Stack

### Frontend
| Technology | Version | Purpose |
|---|---|---|
| Next.js | 14.2.35 | React framework (App Router) |
| TypeScript | ^5 | Type safety |
| Tailwind CSS | ^4.3 | Styling |
| Leaflet | ^1.9.4 | Interactive hospital maps |
| Recharts | ^3.10 | Health analytics charts |
| React Hook Form + Zod | latest | Form validation |
| Axios | ^1.19 | HTTP client |
| Lucide React | ^1.28 | Icons |

### Backend
| Technology | Version | Purpose |
|---|---|---|
| FastAPI | ^0.111 | REST API framework |
| Python | 3.11+ | Runtime |
| SQLAlchemy (async) | ^2.0 | ORM |
| SQLite / PostgreSQL | — | Database |
| Alembic | ^1.13 | Database migrations |
| LangChain + LangGraph | ^0.2 | LLM orchestration & agents |
| Google Gemini | — | LLM provider |
| OpenStreetMap / Leaflet | — | Hospital geolocation & map (Free, no API key needed) |
| Local Storage / Cloudinary | ^1.39 | File uploads (Local fallback built-in, Cloudinary optional) |
| aiosmtplib | ^3.0 | Email notifications |

---

## 📁 Project Structure

```
Healthcare-navigation-system/
├── frontend/                  # Next.js 14 app (App Router)
│   ├── app/
│   │   ├── (auth)/            # Login, Register, Forgot Password pages
│   │   └── (dashboard)/       # Main app pages
│   │       ├── dashboard/     # Health overview & analytics
│   │       ├── schemes/       # Government scheme discovery & AI eligibility
│   │       ├── hospitals/     # Nearby hospital finder with map
│   │       ├── predictions/   # Specialist prediction history
│   │       ├── history/       # Triage & prediction history
│   │       ├── profile/       # Patient profile & medical records
│   │       ├── chat/          # AI symptom triage chat
│   │       └── settings/      # App preferences
│   ├── components/            # Reusable UI components
│   ├── context/               # React context providers (Auth, Language)
│   ├── lib/                   # API clients and utilities
│   └── types/                 # TypeScript type definitions
│
└── backend/                   # FastAPI application
    ├── app/
    │   ├── api/v1/            # REST API route handlers
    │   ├── agents/            # LangGraph AI agents
    │   ├── rag/               # RAG pipeline & vector store
    │   ├── models/            # SQLAlchemy ORM models
    │   ├── schemas/           # Pydantic request/response schemas
    │   ├── services/          # Business logic layer
    │   ├── ml/                # ML prediction utilities
    │   ├── fhir/              # FHIR medical record integration
    │   └── core/              # Database engine & base config
    ├── alembic/               # Database migration scripts
    ├── requirements.txt       # Python dependencies
    ├── healthcare_schemes.json # Seed data for government schemes (20 schemes, 269 chunks)
    └── clinical_guidelines.json # 20 de-identified clinical guidelines (360 chunks)
│
├── eval/                      # E1–E8 evaluation harness (see above)
├── data/
│   ├── vignettes/             # E1 vignette dataset + annotation sheets
│   └── tamil_tanglish/        # Tamil/Tanglish prototype language assets
├── hospital/                  # Facility source registries (CMCHIS, PM-JAY, Nammai Kakkum)
└── results/                   # All evaluation metrics, per-item data, timings, LLM cache
```

---

## ✨ Features

- **🤖 AI Scheme Eligibility Assistant** — Ask natural language questions about PM-JAY, Ayushman Vay Vandana, and other schemes. Powered by Gemini + a RAG vector store of official government PDFs.
- **🏥 Hospital Finder** — Find nearby hospitals with distance calculation, interactive Leaflet map, and Google Maps directions.
- **💬 Symptom Triage Chat** — Conversational AI triage with emergency escalation detection.
- **📊 Health Analytics Dashboard** — Visual overview of predictions, scheme matches, and health tips.
- **👤 Patient Profile** — Manage demographics, allergies, conditions, medications, and medical records (with local storage or Cloudinary).
- **🔐 Auth System** — JWT-based auth with refresh tokens, email verification, Google OAuth, and password reset.
- **🌐 Multilingual Support** — English and Tamil (தமிழ்) UI.
- **📋 Prediction History** — View past specialist recommendation predictions with triage context.

---

## ✅ Prerequisites

Make sure you have the following installed:

- **Node.js** >= 18.x and **npm** >= 9.x
- **Python** >= 3.11
- **pip** and **venv**
- A **Google Gemini API key** (free at https://aistudio.google.com)

> [!NOTE]
> **No Google Maps API or Cloudinary account is required:**
> - **Maps**: The application uses **OpenStreetMap & Leaflet**, which are completely free and require no API key.
> - **Document Uploads**: The application includes a **built-in local file storage fallback** (`backend/uploads/`). You only need Cloudinary if you specifically choose to host files in the cloud.

---

## 🔧 Environment Setup

### Backend `.env`

```bash
cd backend
cp .env.example .env
```

Edit `backend/.env` and fill in your keys:

```env
# ─── Required ──────────────────────────────────────────
SECRET_KEY=your-super-secret-256-bit-key      # generate: openssl rand -hex 32
GOOGLE_API_KEY=your-gemini-api-key

# Database (SQLite by default — zero extra setup needed)
DATABASE_URL=sqlite+aiosqlite:///./healthcare_db.db

# ─── Optional (Leave blank or omit to use defaults) ────
# Not needed: hospital maps use free OpenStreetMap automatically
GOOGLE_MAPS_API_KEY=

# Not needed: uploads automatically fall back to local disk storage
CLOUDINARY_CLOUD_NAME=
CLOUDINARY_API_KEY=
CLOUDINARY_API_SECRET=

# Optional: only if you want email verification/notifications
SMTP_USER=
SMTP_PASSWORD=
```

### Frontend `.env.local`

> **What is `.env.local`?**  
> `.env.local` is a standard Next.js configuration file for your local environment variables. Next.js automatically loads it during development (`npm run dev`) and prioritizes it. It is also listed in `.gitignore` by default so your machine-specific settings and private keys are never committed to GitHub.

```bash
cd frontend
cp .env.example .env.local
```

Edit `frontend/.env.local`:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
NEXT_PUBLIC_USE_MOCK_API=false
```

---

## 🐍 Running the Backend

```bash
# 1. Navigate to the backend directory
cd backend

# 2. Create and activate a virtual environment
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run database migrations
alembic upgrade head

# 5. Initialize database with seed data
python scripts/seed_schemes.py
python scripts/seed_guidelines.py
python scripts/seed_chennai_hospitals.py
python scripts/seed_demo_user.py

# 6. Start the development server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The backend API will be available at:
- **API Base:** `http://localhost:8000/api/v1`
- **Interactive Docs (Swagger):** `http://localhost:8000/docs`
- **ReDoc:** `http://localhost:8000/redoc`

> **Note:** After running migrations, you must run the seed scripts to initialize the database with government schemes, hospitals, and a demo user account.

---

## ⚛️ Running the Frontend

```bash
# 1. Navigate to the frontend directory
cd frontend

# 2. Install dependencies
npm install

# 3. Start the development server
npm run dev
```

The frontend will be available at **`http://localhost:3000`**.

### Other Frontend Commands

```bash
# Build for production
npm run build

# Start production server (after build)
npm start

# Run ESLint
npm run lint
```

---

## 🧪 Running the Evaluations

The evaluation harness lives in `eval/` and writes all artifacts to `results/`. Config is in `eval/config.yaml` (seed 42, temperature 0, spend cap $5).

```bash
# From the repo root, with the backend virtualenv active
cd backend && source venv/Scripts/activate   # Windows; venv/bin/activate elsewhere
cd ..

# Individual experiments
python -m eval.run_e1     # triage safety (E1)
python -m eval.run_e3     # retrieval + faithfulness (E3)
python -m eval.run_e4     # eligibility conformance (E4)
python -m eval.run_e5     # facility coordinate audit (E5)
python -m eval.run_e6     # latency timings (E6)
python -m eval.run_e7     # demographic sensitivity (E7)
python -m eval.run_e2     # urgency-merge property test (E2)
python -m eval.run_pytest_audit   # isolation unit tests (E8)

# Or run the full pipeline
python -m eval.run_all
```

Notes:
- E1/E3/E4/E7 call LLM APIs (Groq, Gemini); responses are disk-cached under `results/llm_cache/`, so re-runs are free and deterministic where cache hits occur.
- `results/` already contains every artifact reported in the paper — you can inspect metrics without re-running anything.
- See `results/SUMMARY.md` and `results/REPO_MAP.md` for the analysis pipeline and module map.

---

## 📡 API Reference

All endpoints are prefixed with `/api/v1`.

| Module | Endpoints | Description |
|---|---|---|
| **Auth** | `POST /auth/register`, `/auth/login`, `/auth/refresh`, `/auth/logout` | JWT authentication |
| **Profile** | `GET/PUT /profile`, `/profile/allergies`, `/profile/conditions`, `/profile/medications` | Patient profile management |
| **Schemes** | `GET /schemes`, `GET /schemes/{id}`, `POST /schemes/query`, `POST /schemes/query/continue` | Government scheme listing & RAG eligibility |
| **Hospitals** | `GET /hospitals/nearby` | Hospital finder with geolocation |
| **Predictions** | `GET /predictions`, `GET /predictions/{id}`, `POST /predictions` | Specialist recommendations |
| **History** | `GET /history`, `GET /history/{id}` | Triage & prediction history |
| **Conversations** | `GET /conversations`, `POST /conversations`, `POST /conversations/{id}/messages` | AI chat sessions |
| **Documents** | `POST /documents/upload`, `GET /documents` | Medical record uploads |
| **Dashboard** | `GET /dashboard/summary` | Health analytics overview |
| **Settings** | `GET/PUT /settings` | User preferences |

---

## 🗄️ Database

The project uses **SQLite** by default (zero configuration), stored at `backend/healthcare_db.db`.

To switch to **PostgreSQL** for production, update `DATABASE_URL` in your `.env`:

```env
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/healthcare_db
```

Then run migrations:

```bash
alembic upgrade head
```

To create a new migration after model changes:

```bash
alembic revision --autogenerate -m "describe your change"
alembic upgrade head
```

---

## 👤 Demo Account

On first backend startup, a demo account is automatically created:

| Field | Value |
|---|---|
| Email | `demo@healthcare.com` |
| Password | `Demo@1234` |

---

*Built with Next.js 14, FastAPI, and Google Gemini.*
