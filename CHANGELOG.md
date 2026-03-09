# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-03-03

### Added
- Multi-Agent LLM Evaluator application
  - Frontend: React + TypeScript + Vite + Tailwind CSS
  - Backend: FastAPI + Python 3.12 + Pydantic
  - Agent 1: Dual model response generation (GPT-5.1-Codex & SWE 1.5 Fast)
  - Agent 2: Claude Sonnet 4.5 evaluation and comparison
- SAMD Compliance Agent
  - 18 compliance checks across 5 regulatory standards
  - IEC 62304, ISO 14971, FDA 21 CFR Part 11, EU MDR 2017/745, IEC 82304-1
  - Console, JSON, and Markdown output formats
  - GitHub Actions integration for automated compliance checking
- Documentation
  - Software Requirements Specification (SRS)
  - Software Architecture Document
  - Risk Management Plan
  - Security Policy
