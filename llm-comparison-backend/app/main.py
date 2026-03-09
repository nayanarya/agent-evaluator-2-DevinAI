import asyncio
import hashlib
import random
import time

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Multi-Agent LLM Comparison API")

# Disable CORS. Do not remove this for full-stack development.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)


# --- Pydantic Models ---

class UserInput(BaseModel):
    prompt: str


class ModelResponse(BaseModel):
    model_name: str
    response: str
    latency_ms: float


class Agent1Result(BaseModel):
    prompt: str
    gpt_codex_response: ModelResponse
    swe_fast_response: ModelResponse


class EvaluationResult(BaseModel):
    prompt: str
    gpt_codex_response: ModelResponse
    swe_fast_response: ModelResponse
    best_model: str
    evaluation_reasoning: str
    confidence_score: float
    evaluator_model: str


# --- Simulated LLM Engines ---

class SimulatedLLM:
    """
    Simulates LLM responses for demonstration purposes.
    In production, replace these methods with real API calls to
    OpenAI (GPT-5.1-Codex), the SWE 1.5 Fast provider, and Anthropic (Claude Sonnet 4.5).
    """

    @staticmethod
    async def generate_gpt_codex_response(prompt: str) -> ModelResponse:
        """Simulate GPT-5.1-Codex response."""
        start = time.time()
        await asyncio.sleep(random.uniform(0.8, 1.5))

        seed = int(hashlib.md5(prompt.encode()).hexdigest()[:8], 16)
        rng = random.Random(seed)

        response_templates = [
            (
                f"Analyzing your request: \"{prompt}\"\n\n"
                "Based on my comprehensive analysis using advanced reasoning capabilities, "
                "here is a structured response:\n\n"
                "1. **Understanding**: The query involves a multi-faceted problem that requires "
                "careful consideration of context, constraints, and optimal outcomes.\n\n"
                "2. **Analysis**: After evaluating multiple approaches, the most effective solution "
                "leverages a combination of established best practices and innovative techniques. "
                "The key factors to consider include scalability, maintainability, and performance.\n\n"
                "3. **Recommendation**: I recommend implementing a modular approach that separates "
                "concerns effectively. This allows for iterative improvements and easier testing. "
                "The architecture should follow SOLID principles with clear interfaces between components.\n\n"
                "4. **Implementation Notes**: Start with a minimal viable implementation, "
                "then progressively enhance based on feedback and metrics. Use type-safe patterns "
                "and comprehensive error handling throughout.\n\n"
                "5. **Conclusion**: This approach balances thoroughness with practical efficiency, "
                "providing a robust foundation for the given requirements."
            ),
            (
                f"Processing query: \"{prompt}\"\n\n"
                "Here is my detailed response:\n\n"
                "**Executive Summary**: This task requires a systematic approach combining "
                "analytical thinking with practical implementation strategies.\n\n"
                "**Detailed Analysis**:\n"
                "- First, we need to decompose the problem into manageable components\n"
                "- Each component should be addressed with targeted solutions\n"
                "- Integration testing ensures all components work harmoniously\n\n"
                "**Key Insights**:\n"
                "The most critical factor is ensuring alignment between the stated objectives "
                "and the implementation approach. Common pitfalls include over-engineering "
                "and premature optimization.\n\n"
                "**Actionable Steps**:\n"
                "1. Define clear acceptance criteria\n"
                "2. Create a phased implementation plan\n"
                "3. Implement core functionality first\n"
                "4. Iterate based on validation results\n"
                "5. Document decisions and rationale\n\n"
                "**Final Assessment**: This comprehensive strategy ensures quality outcomes "
                "while maintaining development velocity."
            ),
        ]

        response_text = rng.choice(response_templates)
        latency = (time.time() - start) * 1000

        return ModelResponse(
            model_name="GPT-5.1-Codex",
            response=response_text,
            latency_ms=round(latency, 2),
        )

    @staticmethod
    async def generate_swe_fast_response(prompt: str) -> ModelResponse:
        """Simulate SWE 1.5 Fast response."""
        start = time.time()
        await asyncio.sleep(random.uniform(0.3, 0.8))

        seed = int(hashlib.md5(prompt.encode()).hexdigest()[:8], 16) + 1
        rng = random.Random(seed)

        response_templates = [
            (
                f"Query: \"{prompt}\"\n\n"
                "**Quick Analysis & Solution**:\n\n"
                "After rapid evaluation, here is an optimized response:\n\n"
                "The core challenge here centers on efficiently addressing the requirements "
                "while maintaining code quality. My approach prioritizes:\n\n"
                "- **Speed**: Use proven patterns and avoid unnecessary abstraction layers\n"
                "- **Clarity**: Write self-documenting code with meaningful naming conventions\n"
                "- **Reliability**: Include error handling and edge case coverage\n\n"
                "**Proposed Solution**:\n"
                "Implement a streamlined architecture that directly maps to the requirements. "
                "Use dependency injection for flexibility and testability. Apply the DRY principle "
                "but avoid premature abstraction.\n\n"
                "**Performance Considerations**:\n"
                "- Minimize I/O operations through batching\n"
                "- Use caching for frequently accessed data\n"
                "- Profile before optimizing\n\n"
                "This solution is optimized for rapid development without sacrificing quality."
            ),
            (
                f"Input: \"{prompt}\"\n\n"
                "**Swift Response**:\n\n"
                "Here's a concise, actionable answer:\n\n"
                "The optimal approach for this scenario involves three key phases:\n\n"
                "**Phase 1 - Foundation**:\n"
                "Set up the basic structure with clear separation of concerns. "
                "Use established frameworks and libraries to accelerate development.\n\n"
                "**Phase 2 - Core Logic**:\n"
                "Implement the primary business logic with focus on correctness. "
                "Write unit tests alongside implementation for immediate validation.\n\n"
                "**Phase 3 - Polish**:\n"
                "Refine error handling, add logging, and optimize performance bottlenecks. "
                "Conduct integration testing to verify end-to-end functionality.\n\n"
                "**Key Takeaway**: Focus on delivering working software incrementally. "
                "Each phase builds on the previous one, ensuring stable progress toward "
                "the final goal. This fast-track approach minimizes rework and maximizes "
                "delivery speed."
            ),
        ]

        response_text = rng.choice(response_templates)
        latency = (time.time() - start) * 1000

        return ModelResponse(
            model_name="SWE 1.5 Fast",
            response=response_text,
            latency_ms=round(latency, 2),
        )

    @staticmethod
    async def evaluate_with_claude(
        prompt: str,
        gpt_response: ModelResponse,
        swe_response: ModelResponse,
    ) -> EvaluationResult:
        """Simulate Claude Sonnet 4.5 evaluation."""
        start = time.time()
        await asyncio.sleep(random.uniform(1.0, 2.0))

        seed = int(hashlib.md5(prompt.encode()).hexdigest()[:8], 16) + 2
        rng = random.Random(seed)

        gpt_score = rng.uniform(7.0, 9.5)
        swe_score = rng.uniform(7.0, 9.5)

        if gpt_score > swe_score:
            best_model = "GPT-5.1-Codex"
            reasoning = (
                "After thorough evaluation using Claude Sonnet 4.5, I have assessed both "
                "model responses against the following criteria:\n\n"
                "**Evaluation Criteria**:\n"
                "1. Relevance to the original prompt\n"
                "2. Depth and quality of analysis\n"
                "3. Actionability of recommendations\n"
                "4. Clarity and structure of response\n"
                "5. Technical accuracy\n\n"
                f"**Scores**:\n"
                f"- GPT-5.1-Codex: {gpt_score:.1f}/10\n"
                f"- SWE 1.5 Fast: {swe_score:.1f}/10\n\n"
                "**Verdict**: GPT-5.1-Codex produced a more comprehensive and nuanced response. "
                "It demonstrated superior analytical depth, better structured reasoning, "
                "and provided more actionable insights. While SWE 1.5 Fast was notably faster, "
                "the quality trade-off favored GPT-5.1-Codex for this particular query.\n\n"
                "**Key Differentiator**: GPT-5.1-Codex excelled in providing a holistic view "
                "of the problem space with well-reasoned recommendations."
            )
        else:
            best_model = "SWE 1.5 Fast"
            reasoning = (
                "After thorough evaluation using Claude Sonnet 4.5, I have assessed both "
                "model responses against the following criteria:\n\n"
                "**Evaluation Criteria**:\n"
                "1. Relevance to the original prompt\n"
                "2. Depth and quality of analysis\n"
                "3. Actionability of recommendations\n"
                "4. Clarity and structure of response\n"
                "5. Technical accuracy\n\n"
                f"**Scores**:\n"
                f"- GPT-5.1-Codex: {gpt_score:.1f}/10\n"
                f"- SWE 1.5 Fast: {swe_score:.1f}/10\n\n"
                "**Verdict**: SWE 1.5 Fast delivered a more effective response for this query. "
                "It provided clear, concise, and immediately actionable guidance with excellent "
                "structure. The phased approach was practical and well-suited to the task.\n\n"
                "**Key Differentiator**: SWE 1.5 Fast offered a better balance of depth and "
                "conciseness, with more pragmatic and implementation-ready recommendations. "
                "Its faster response time is an additional advantage."
            )

        confidence = round(rng.uniform(0.70, 0.95), 2)
        latency = (time.time() - start) * 1000

        return EvaluationResult(
            prompt=prompt,
            gpt_codex_response=gpt_response,
            swe_fast_response=swe_response,
            best_model=best_model,
            evaluation_reasoning=reasoning,
            confidence_score=confidence,
            evaluator_model="Claude Sonnet 4.5",
        )


# --- Agents ---

class Agent1:
    """
    Agent 1: Generates responses using two LLM models in parallel.
    Models: GPT-5.1-Codex and SWE 1.5 Fast
    """

    @staticmethod
    async def generate_responses(prompt: str) -> Agent1Result:
        gpt_task = SimulatedLLM.generate_gpt_codex_response(prompt)
        swe_task = SimulatedLLM.generate_swe_fast_response(prompt)
        gpt_response, swe_response = await asyncio.gather(gpt_task, swe_task)

        return Agent1Result(
            prompt=prompt,
            gpt_codex_response=gpt_response,
            swe_fast_response=swe_response,
        )


class Agent2:
    """
    Agent 2: Evaluates and compares responses from Agent 1 using Claude Sonnet 4.5.
    Determines which model produced the best output.
    """

    @staticmethod
    async def evaluate(agent1_result: Agent1Result) -> EvaluationResult:
        return await SimulatedLLM.evaluate_with_claude(
            prompt=agent1_result.prompt,
            gpt_response=agent1_result.gpt_codex_response,
            swe_response=agent1_result.swe_fast_response,
        )


# --- API Endpoints ---

@app.get("/healthz")
async def healthz():
    return {"status": "ok"}


@app.post("/api/evaluate", response_model=EvaluationResult)
async def evaluate_prompt(user_input: UserInput):
    """
    Main endpoint: Takes user input, runs Agent 1 (dual model generation),
    then Agent 2 (Claude evaluation), and returns the final comparison result.
    """
    if not user_input.prompt.strip():
        raise HTTPException(status_code=400, detail="Prompt cannot be empty")

    # Agent 1: Generate responses from both models in parallel
    agent1_result = await Agent1.generate_responses(user_input.prompt)

    # Agent 2: Evaluate and compare using Claude Sonnet 4.5
    evaluation = await Agent2.evaluate(agent1_result)

    return evaluation


@app.get("/api/models")
async def get_models():
    """Returns information about the models used in the system."""
    return {
        "agent1_models": [
            {
                "name": "GPT-5.1-Codex",
                "provider": "OpenAI",
                "description": "Advanced code generation and reasoning model",
            },
            {
                "name": "SWE 1.5 Fast",
                "provider": "SWE AI",
                "description": "Optimized for fast software engineering tasks",
            },
        ],
        "agent2_evaluator": {
            "name": "Claude Sonnet 4.5",
            "provider": "Anthropic",
            "description": "Used for comparing and evaluating model outputs",
        },
    }
