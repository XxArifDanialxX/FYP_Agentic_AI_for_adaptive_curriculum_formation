# Agentic AI for Adaptive Curriculum Formation

An AI-enhanced decision-support web application that recommends one of five computing specializations to students by combining **four Multi-Criteria Decision-Making (MCDM) algorithms** with **two AI agents** (Google Gemini + Tavily live research). Built as a Final Year Project (FYP).

**Specializations covered:** Cybersecurity · Cloud Computing · IDEX · Data Analytics · Digital Transformation

---

## Highlights

- **Ensemble of 4 MCDM methods** — q-ROF-AHP, BWM+VIKOR, SWARA+MOORA, and CRITIC+EDAS are each implemented from scratch (NumPy/SciPy) and run on every recommendation, then fused into a single consensus ranking.
- **Two AI agents** — an *Orchestrator Agent* that inspects data health (grade variance, passion–skill alignment, expert maturity) and decides how much to trust each algorithm, and a *Career Roadmap Agent* that performs live web research (Tavily) to generate a personalized 6-month development plan (Gemini).
- **Dual-portal design** — an Expert portal for configuring criteria, pairwise comparisons, and algorithm parameters; a guided Student portal (6-step wizard) that produces ranked recommendations with per-algorithm breakdowns.
- **Graceful degradation** — every AI call has a deterministic static fallback, so the application remains fully functional without API keys.
- **No database required** — expert configuration persists to a single JSON file (`expert_data.json`).

---

## How It Works

![System workflow: student input and expert portal feed the Flask backend, where the performance matrix runs through four MCDM methods and two AI agents produce the consensus ranking and career roadmap](image/fyp-system-workflow.jpg)

```
Student input (SPM grades, semester grades, skill ratings, RIASEC test)
        │
        ▼
┌─────────────────────────── Backend (Flask, :5001) ───────────────────────────┐
│                                                                              │
│  Criterion performance matrix   5 specializations × 4 criteria              │
│              │                                                               │
│              ├──► q-ROF-AHP   ──┐                                            │
│              ├──► BWM + VIKOR ──┤   4 independent rankings                   │
│              ├──► SWARA+MOORA ──┤         │                                  │
│              └──► CRITIC+EDAS ──┘         │                                  │
│                                           ▼                                  │
│  Agent A (Gemini): trust weights over the 4 methods ◄── data-health metrics  │
│                                           │                                  │
│                                           ▼                                  │
│                              Consensus ranking (0–100)                       │
│                                           │                                  │
│  Agent B (Tavily + Gemini): live market research ──► 6-month roadmap        │
└──────────────────────────────────────────────────────────────────────────────┘
        │
        ▼
Frontend (Flask, :5000): ranked results, per-method scores, AI reasoning, roadmap
```

### Student flow
1. Personal info → 2. SPM grades → 3. Previous-semester grades → 4. Technical skills (1–10) → 5. RIASEC interest test (30 items) → 6. Results

### Results page shows
- Final consensus ranking of all 5 specializations
- Score breakdown for each of the 4 MCDM methods
- Agent A's reasoning for the chosen trust weights
- Personalized 6-month career roadmap (knowledge, skills, certifications, project idea)

### Expert portal
- Edit criterion importance per specialization
- Configure RIASEC trait weights per specialization
- Tune each algorithm: q-ROF pairwise matrix, BWM best/worst comparisons (2-step), SWARA rank order + comparative scores

---

## Tech Stack

| Layer      | Technologies |
|------------|--------------|
| Backend    | Python 3.13, Flask, Flask-CORS, NumPy, SciPy |
| AI / APIs  | `google-genai` (Gemini 2.5 Flash), `tavily-python` (web search) |
| Frontend   | Flask + Jinja2 templates, HTML/CSS |
| Data       | JSON file storage (`expert_data.json`) |
| Production | Gunicorn (listed in requirements) |

---

## Project Structure

```
FYP_Agentic_AI_for_adaptive_curriculum_formation/
├── image/
│   └── fyp-system-workflow.jpg # System workflow diagram
├── backend/
│   ├── api.py                 # Flask API: data, weights, recommendation pipeline
│   ├── test_ai.py             # Connectivity check for Gemini & Tavily keys
│   ├── expert_data.json       # Persisted expert configuration
│   ├── requirements.txt
│   └── utils/
│       ├── mcdm_logic.py      # QROFAHP, BWM_VIKOR, SWARA_MOORA, CRITIC_EDAS
│       ├── data_manager.py    # JSON load/save with default template
│       └── env_loader.py      # Lightweight .env file loader
├── frontend/
│   ├── app.py                 # Flask web app: expert + student routes
│   ├── requirements.txt
│   ├── templates/             # Jinja2 (expert/ and student/ flows)
│   └── static/style.css
└── .gitignore
```

---

## Getting Started

### Prerequisites
- Python 3.11+ (tested on 3.13)
- Optional: `GEMINI_API_KEY` and `TAVILY_API_KEY` for AI features (the app runs without them using static fallbacks)

### Installation

```bash
git clone https://github.com/XxArifDanialxX/FYP_Agentic_AI_for_adaptive_curriculum_formation.git
cd FYP_Agentic_AI_for_adaptive_curriculum_formation

python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r backend/requirements.txt
```

### Configuration

Create a `.env` file in the repository root (`.env`). It is gitignored and loaded automatically by both backend and frontend (exported shell variables still take precedence):

```env
GEMINI_API_KEY=your-google-gemini-key
TAVILY_API_KEY=your-tavily-key
FLASK_SECRET_KEY=your-random-secret-key
FLASK_DEBUG=false
API_URL=http://127.0.0.1:5001
API_KEY=your-shared-api-key
CORS_ORIGINS=http://127.0.0.1:5000,http://localhost:5000
```

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `GEMINI_API_KEY` | Optional | — | Google Gemini API key (static fallback if unset) |
| `TAVILY_API_KEY` | Optional | — | Tavily Search API key (static fallback if unset) |
| `FLASK_SECRET_KEY` | Recommended | Ephemeral random key | Flask session signing key for the frontend |
| `FLASK_DEBUG` | Optional | `false` | Set to `true` to enable Flask debug mode locally |
| `API_URL` | Optional | `http://127.0.0.1:5001` | Backend base URL used by the frontend |
| `API_KEY` | Recommended | — | Shared secret sent as `X-API-Key` to protect `POST /api/save_data` |
| `CORS_ORIGINS` | Optional | `http://127.0.0.1:5000,http://localhost:5000` | Comma-separated origins allowed by the backend |

### Run

```bash
# Terminal 1 — backend (port 5001)
.venv/bin/python backend/api.py

# Terminal 2 — frontend (port 5000)
.venv/bin/python frontend/app.py
```

Open **http://127.0.0.1:5000** in your browser.

> If an AI key is missing, the backend prints a warning at startup and serves static fallback content for the AI-generated parts — all rankings and MCDM math still work.

### Verify AI connectivity

```bash
.venv/bin/python backend/test_ai.py
```

---

## API Reference

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET  | `/api/get_data` | Return full expert configuration |
| POST | `/api/save_data` | Validate and persist expert configuration (requires `X-API-Key` when `API_KEY` is set) |
| GET  | `/api/calculate_weights` | Compute live weights for q-ROF, BWM, SWARA |
| POST | `/api/process_recommendation` | Run full pipeline: matrix → 4 MCDM methods → AI consensus + roadmap |

**`/api/process_recommendation` payload** (keys correspond to subjects/skills defined in `backend/expert_data.json`):

```json
{
  "student_scores": {
    "spm": { "Mathematics": 95, "English": 85 },
    "uni": { "Elements_of_Programming": 90, "Computer_Networking": 75 },
    "skills": {
      "Web_Application_Development_(React.js,_Node.js,_Visual_Studio_Code)": 8,
      "Cloud_Infrastructure_Provisioning_(AWS_Management_Console,_Microsoft_Azure,_Google_Cloud_Platform)": 6
    },
    "riasec": { "R": 4, "I": 8, "A": 3, "S": 2, "E": 5, "C": 6 }
  }
}
```

**Response:** consensus ranking, per-method results, agent reasoning, and career roadmap.

---

## Algorithms

| Method | Weighting | Ranking | Role |
|--------|-----------|---------|------|
| q-ROF-AHP | q-rung orthopair fuzzy geometric aggregation | Weighted sum (normalized) | Captures expert hesitancy in pairwise comparisons |
| BWM + VIKOR | Best–worst method (SciPy optimization) | VIKOR compromise ranking | Logical consistency from minimal comparisons |
| SWARA + MOORA | SWARA rank-order weighting | MOORA ratio system | Encodes human intuition via ranked criteria |
| CRITIC + EDAS | CRITIC (std. deviation × conflict) | EDAS distance from average | Fully objective, data-driven weighting |

All four scores are normalized to a 0–100 scale and combined using Agent A's trust weights.

---

*Final Year Project — no open-source license specified yet.*
