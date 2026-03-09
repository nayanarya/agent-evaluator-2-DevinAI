# Software Architecture Document

## 1. System Overview

The Multi-Agent LLM Evaluator is a full-stack web application that uses a dual-agent architecture to compare outputs from multiple Large Language Models.

## 2. Architecture Diagram

```
┌─────────────┐     ┌──────────────────────────────────────────────────┐
│   Frontend   │────▶│                  Backend API                     │
│  React/Vite  │◀────│                  (FastAPI)                       │
└─────────────┘     │                                                  │
                    │  ┌─────────────────────────────────────────────┐  │
                    │  │              Agent 1                         │  │
                    │  │         (Dual Generation)                   │  │
                    │  │                                             │  │
                    │  │  ┌─────────────┐  ┌──────────────────────┐  │  │
                    │  │  │ GPT-5.1     │  │  SWE 1.5 Fast        │  │  │
                    │  │  │ Codex       │  │                      │  │  │
                    │  │  │ (OpenAI)    │  │  (SWE AI)            │  │  │
                    │  │  └──────┬──────┘  └──────────┬───────────┘  │  │
                    │  │         └──────────┬──────────┘              │  │
                    │  └───────────────────┬┘────────────────────────┘  │
                    │                      │                            │
                    │  ┌───────────────────▼─────────────────────────┐  │
                    │  │              Agent 2                         │  │
                    │  │           (Evaluator)                       │  │
                    │  │                                             │  │
                    │  │  ┌───────────────────────────────────────┐  │  │
                    │  │  │       Claude Sonnet 4.5               │  │  │
                    │  │  │       (Anthropic)                     │  │  │
                    │  │  │  - Scores both responses              │  │  │
                    │  │  │  - Determines winner                  │  │  │
                    │  │  │  - Provides reasoning                 │  │  │
                    │  │  └───────────────────────────────────────┘  │  │
                    │  └─────────────────────────────────────────────┘  │
                    └──────────────────────────────────────────────────┘
```

## 3. Component Design

### 3.1 Frontend (llm-comparison-frontend/)
- **Technology**: React 18, TypeScript, Vite, Tailwind CSS
- **Entry Point**: `src/main.tsx` → `src/App.tsx`
- **Components**:
  - `App` - Main component managing state and API calls
  - `ResponseCard` - Displays individual model response
  - `PipelineStep` - Shows processing pipeline progress
  - `MarkdownText` - Renders markdown-formatted text
- **Configuration**: `.env` with `VITE_API_URL`

### 3.2 Backend (llm-comparison-backend/)
- **Technology**: Python 3.12, FastAPI, Pydantic, Uvicorn
- **Entry Point**: `app/main.py`
- **Classes**:
  - `Agent1` - Orchestrates parallel LLM calls
  - `Agent2` - Evaluates and compares responses
  - `SimulatedLLM` - LLM simulation engine (replaceable with real APIs)
- **Data Models** (Pydantic):
  - `UserInput` - Input validation
  - `ModelResponse` - Single model response
  - `Agent1Result` - Combined Agent 1 output
  - `EvaluationResult` - Final evaluation result

### 3.3 SAMD Compliance Agent (samd-compliance-agent/)
- **Technology**: Python 3.12 (stdlib only, no dependencies)
- **Entry Point**: `compliance_checker.py`
- **Class**: `SAMDComplianceAgent` - Runs 18 compliance checks
- **Integration**: GitHub Actions workflow (`.github/workflows/samd-compliance.yml`)

## 4. Data Flow

1. User enters prompt in frontend textarea
2. Frontend sends POST request to `/api/evaluate`
3. Backend validates input via Pydantic `UserInput` model
4. **Agent 1** runs `generate_gpt_codex_response()` and `generate_swe_fast_response()` in parallel using `asyncio.gather()`
5. **Agent 2** receives both responses, evaluates using `evaluate_with_claude()`
6. Backend returns `EvaluationResult` JSON to frontend
7. Frontend renders winner banner, side-by-side responses, and evaluation report

## 5. API Interface

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/evaluate` | Main evaluation pipeline |
| GET | `/api/models` | Model metadata |
| GET | `/healthz` | Health check |

## 6. Deployment Architecture

| Component | Host | Technology |
|-----------|------|-----------|
| Frontend | Devin Apps CDN | Static React build |
| Backend | Fly.io | FastAPI + Uvicorn |
| CI/CD | GitHub Actions | SAMD compliance checks |

## 7. External Interfaces

- **OpenAI API** - GPT-5.1-Codex model (when API key provided)
- **SWE AI API** - SWE 1.5 Fast model (when API key provided)
- **Anthropic API** - Claude Sonnet 4.5 model (when API key provided)
