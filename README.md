# Agent Evaluator 2 - DevinAI

A multi-agent LLM evaluation platform with SAMD (Software as a Medical Device) compliance checking.

## Overview

This project contains two main components:

### 1. Multi-Agent LLM Evaluator (`llm-comparison-app`)
A full-stack application that compares outputs from multiple Large Language Models using a dual-agent architecture:

- **Agent 1**: Generates responses using GPT-5.1-Codex (OpenAI) and SWE 1.5 Fast in parallel
- **Agent 2**: Uses Claude Sonnet 4.5 (Anthropic) to evaluate and compare both responses, determining the best output

**Tech Stack:**
- Backend: Python 3.12, FastAPI, Pydantic, Uvicorn
- Frontend: React 18, TypeScript, Vite, Tailwind CSS

### 2. SAMD Compliance Agent (`samd-compliance-agent`)
An automated compliance checking agent that validates software projects against global medical device standards:

- IEC 62304 (Software lifecycle)
- ISO 14971 (Risk management)
- FDA 21 CFR Part 11 (Electronic records)
- EU MDR 2017/745 (European regulation)
- IEC 82304-1 (Health software safety)

Integrated with GitHub Actions for automated compliance checking on every push and PR.

## Project Structure

```
agent-evaluator-2-DevinAI/
├── llm-comparison-backend/       # FastAPI backend
│   ├── app/main.py               # Agent 1, Agent 2, API endpoints
│   └── pyproject.toml            # Python dependencies
├── llm-comparison-frontend/      # React frontend
│   ├── src/App.tsx               # UI components
│   └── package.json              # Node dependencies
├── samd-compliance-agent/        # SAMD compliance checker
│   ├── compliance_checker.py     # Compliance agent (18 checks)
│   └── README.md                 # Agent documentation
├── docs/                         # SAMD documentation
│   ├── requirements.md           # Software Requirements (IEC 62304 5.2)
│   ├── architecture.md           # Architecture Document (IEC 62304 5.3)
│   └── risk-management.md        # Risk Management Plan (ISO 14971)
├── .github/workflows/
│   └── samd-compliance.yml       # GitHub Actions workflow
├── CHANGELOG.md                  # Change control (IEC 62304 6.1)
├── SECURITY.md                   # Security policy (IEC 82304-1)
└── README.md                     # This file
```

## Quick Start

### Backend
```bash
cd llm-comparison-backend
poetry install
poetry run fastapi dev app/main.py
```

### Frontend
```bash
cd llm-comparison-frontend
npm install
npm run dev
```

### Run SAMD Compliance Check
```bash
python samd-compliance-agent/compliance_checker.py --project-dir . --output console
```

## Documentation

- [Software Requirements](docs/requirements.md)
- [Architecture](docs/architecture.md)
- [Risk Management](docs/risk-management.md)
- [SAMD Compliance Agent](samd-compliance-agent/README.md)
- [Security Policy](SECURITY.md)
- [Changelog](CHANGELOG.md)
