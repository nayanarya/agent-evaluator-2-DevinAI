# Software Requirements Specification (SRS)

## 1. Introduction

### 1.1 Purpose
This document specifies the software requirements for the Multi-Agent LLM Evaluator application, a tool that compares outputs from multiple Large Language Models (LLMs) using a dual-agent architecture.

### 1.2 Intended Use
The software is intended to be used by developers, researchers, and AI practitioners to evaluate and compare LLM model outputs. The system sends user prompts to multiple models, collects responses, and uses an independent evaluator model to determine the best output.

**Note:** This software is NOT intended for clinical decision-making or medical diagnosis. If adapted for medical device use, additional validation per IEC 62304 Class B/C requirements would be necessary.

### 1.3 Scope
- Frontend web interface for user input and result display
- Backend API with dual-agent architecture
- Agent 1: Parallel response generation from GPT-5.1-Codex and SWE 1.5 Fast
- Agent 2: Response evaluation using Claude Sonnet 4.5

## 2. Functional Requirements

### 2.1 User Input (FR-001)
- The system SHALL provide a text input field for user prompts
- The system SHALL provide a submit button to trigger evaluation
- The system SHALL validate that the prompt is non-empty before processing

### 2.2 Agent 1 - Response Generation (FR-002)
- Agent 1 SHALL send the user prompt to GPT-5.1-Codex (OpenAI)
- Agent 1 SHALL send the user prompt to SWE 1.5 Fast in parallel
- Agent 1 SHALL collect responses and latency metrics from both models
- Agent 1 SHALL forward both responses to Agent 2

### 2.3 Agent 2 - Evaluation (FR-003)
- Agent 2 SHALL receive both model responses from Agent 1
- Agent 2 SHALL use Claude Sonnet 4.5 to evaluate responses
- Agent 2 SHALL score both responses against defined criteria
- Agent 2 SHALL determine the best model and provide reasoning
- Agent 2 SHALL return a confidence score

### 2.4 Results Display (FR-004)
- The system SHALL display the winning model name prominently
- The system SHALL display the evaluator model name (Claude Sonnet 4.5)
- The system SHALL show both model responses side by side
- The system SHALL highlight the best response
- The system SHALL display the evaluation reasoning
- The system SHALL show latency metrics for each model

## 3. Performance Requirements

### 3.1 Response Time (PR-001)
- The system SHOULD return evaluation results within 10 seconds
- Agent 1 SHOULD execute model calls in parallel to minimize latency

### 3.2 Availability (PR-002)
- The backend API SHOULD maintain 99% uptime
- The frontend SHOULD be served via CDN for global availability

## 4. Interface Requirements

### 4.1 API Endpoints (IR-001)
- POST /api/evaluate - Main evaluation endpoint
- GET /api/models - Model metadata endpoint
- GET /healthz - Health check endpoint

### 4.2 Data Formats (IR-002)
- All API communication SHALL use JSON format
- All API responses SHALL include proper HTTP status codes

## 5. Safety Requirements

### 5.1 Input Validation (SR-001)
- The system SHALL validate all user inputs using Pydantic models
- The system SHALL reject empty or malformed requests with appropriate error messages

### 5.2 Error Handling (SR-002)
- The system SHALL handle API failures gracefully
- The system SHALL display user-friendly error messages
- The system SHALL not expose internal system details in error responses
