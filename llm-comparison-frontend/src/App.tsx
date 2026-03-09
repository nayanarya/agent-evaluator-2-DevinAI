import { useState } from 'react'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

interface ModelResponse {
  model_name: string
  response: string
  latency_ms: number
}

interface EvaluationResult {
  prompt: string
  gpt_codex_response: ModelResponse
  swe_fast_response: ModelResponse
  best_model: string
  evaluation_reasoning: string
  confidence_score: number
  evaluator_model: string
}

type AgentStep = 'idle' | 'agent1' | 'agent2' | 'done'

function MarkdownText({ text }: { text: string }) {
  const parts = text.split(/(\*\*[^*]+\*\*)/g)
  return (
    <>
      {parts.map((part, i) =>
        part.startsWith('**') && part.endsWith('**') ? (
          <strong key={i} className="font-semibold text-gray-100">
            {part.slice(2, -2)}
          </strong>
        ) : (
          <span key={i}>{part}</span>
        )
      )}
    </>
  )
}

function ResponseCard({
  response,
  isBest,
}: {
  response: ModelResponse
  isBest: boolean
}) {
  return (
    <div
      className={`relative rounded-xl border p-6 transition-all duration-300 ${
        isBest
          ? 'border-emerald-500/50 bg-gradient-to-br from-emerald-950/40 to-gray-900 shadow-lg shadow-emerald-500/10'
          : 'border-gray-700/50 bg-gray-900/60'
      }`}
    >
      {isBest && (
        <div className="absolute -top-3 left-4 rounded-full bg-emerald-500 px-3 py-1 text-xs font-bold uppercase tracking-wider text-white shadow-lg">
          Best Output
        </div>
      )}
      <div className="mb-4 flex items-center justify-between">
        <div className="flex items-center gap-3">
          <div
            className={`flex h-10 w-10 items-center justify-center rounded-lg ${
              response.model_name === 'GPT-5.1-Codex'
                ? 'bg-blue-500/20 text-blue-400'
                : 'bg-purple-500/20 text-purple-400'
            }`}
          >
            {response.model_name === 'GPT-5.1-Codex' ? (
              <svg className="h-5 w-5" fill="currentColor" viewBox="0 0 24 24">
                <path d="M22.2819 9.8211a5.9847 5.9847 0 0 0-.5157-4.9108 6.0462 6.0462 0 0 0-6.5098-2.9A6.0651 6.0651 0 0 0 4.9807 4.1818a5.9847 5.9847 0 0 0-3.9977 2.9 6.0462 6.0462 0 0 0 .7427 7.0966 5.98 5.98 0 0 0 .511 4.9107 6.051 6.051 0 0 0 6.5146 2.9001A5.9847 5.9847 0 0 0 13.2599 24a6.0557 6.0557 0 0 0 5.7718-4.2058 5.9894 5.9894 0 0 0 3.9977-2.9001 6.0557 6.0557 0 0 0-.7475-7.0729zm-9.022 12.6081a4.4755 4.4755 0 0 1-2.8764-1.0408l.1419-.0804 4.7783-2.7582a.7948.7948 0 0 0 .3927-.6813v-6.7369l2.02 1.1686a.071.071 0 0 1 .038.052v5.5826a4.504 4.504 0 0 1-4.4945 4.4944zm-9.6607-4.1254a4.4708 4.4708 0 0 1-.5346-3.0137l.142.0852 4.783 2.7582a.7712.7712 0 0 0 .7806 0l5.8428-3.3685v2.3324a.0804.0804 0 0 1-.0332.0615L9.74 19.9502a4.4992 4.4992 0 0 1-6.1408-1.6464zM2.3408 7.8956a4.485 4.485 0 0 1 2.3655-1.9728V11.6a.7664.7664 0 0 0 .3879.6765l5.8144 3.3543-2.0201 1.1685a.0757.0757 0 0 1-.071 0l-4.8303-2.7865A4.504 4.504 0 0 1 2.3408 7.872zm16.5963 3.8558L13.1038 8.364l2.0201-1.1638a.0757.0757 0 0 1 .071 0l4.8303 2.7913a4.4944 4.4944 0 0 1-.6765 8.1042v-5.6772a.79.79 0 0 0-.4092-.6813zm2.0107-3.0231l-.142-.0852-4.7735-2.7818a.7759.7759 0 0 0-.7854 0L9.409 9.2297V6.8974a.0662.0662 0 0 1 .0284-.0615l4.8303-2.7866a4.4992 4.4992 0 0 1 6.6802 4.66zM8.3065 12.863l-2.02-1.1638a.0804.0804 0 0 1-.038-.0567V6.0742a4.4992 4.4992 0 0 1 7.3757-3.4537l-.142.0805L8.704 5.459a.7948.7948 0 0 0-.3927.6813zm1.0974-2.3616l2.603-1.5018 2.6032 1.5018v3.0036l-2.6032 1.5018-2.603-1.5018z" />
              </svg>
            ) : (
              <svg className="h-5 w-5" fill="currentColor" viewBox="0 0 24 24">
                <path d="M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5" />
              </svg>
            )}
          </div>
          <div>
            <h3 className="text-lg font-bold text-white">{response.model_name}</h3>
            <span className="text-xs text-gray-500">
              {response.model_name === 'GPT-5.1-Codex' ? 'OpenAI' : 'SWE AI'}
            </span>
          </div>
        </div>
        <span className="rounded-full bg-gray-800 px-3 py-1 text-xs text-gray-400">
          {response.latency_ms.toFixed(0)}ms
        </span>
      </div>
      <div className="whitespace-pre-wrap text-sm leading-relaxed text-gray-300">
        <MarkdownText text={response.response} />
      </div>
    </div>
  )
}

function PipelineStep({
  step,
  label,
  description,
  isActive,
  isComplete,
}: {
  step: number
  label: string
  description: string
  isActive: boolean
  isComplete: boolean
}) {
  return (
    <div className="flex items-center gap-4">
      <div
        className={`flex h-10 w-10 shrink-0 items-center justify-center rounded-full border-2 text-sm font-bold transition-all duration-500 ${
          isComplete
            ? 'border-emerald-500 bg-emerald-500 text-white'
            : isActive
            ? 'border-blue-500 bg-blue-500/20 text-blue-400 animate-pulse'
            : 'border-gray-700 bg-gray-800 text-gray-500'
        }`}
      >
        {isComplete ? (
          <svg className="h-5 w-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
          </svg>
        ) : (
          step
        )}
      </div>
      <div>
        <p
          className={`text-sm font-semibold ${
            isComplete ? 'text-emerald-400' : isActive ? 'text-blue-400' : 'text-gray-500'
          }`}
        >
          {label}
        </p>
        <p className="text-xs text-gray-600">{description}</p>
      </div>
    </div>
  )
}

function App() {
  const [prompt, setPrompt] = useState('')
  const [result, setResult] = useState<EvaluationResult | null>(null)
  const [agentStep, setAgentStep] = useState<AgentStep>('idle')
  const [error, setError] = useState<string | null>(null)

  const handleSubmit = async () => {
    if (!prompt.trim()) return

    setError(null)
    setResult(null)
    setAgentStep('agent1')

    try {
      // Simulate progression through pipeline
      await new Promise((r) => setTimeout(r, 800))
      setAgentStep('agent2')

      const response = await fetch(`${API_URL}/api/evaluate`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ prompt: prompt.trim() }),
      })

      if (!response.ok) {
        const errData = await response.json().catch(() => null)
        throw new Error(errData?.detail || `Request failed with status ${response.status}`)
      }

      const data: EvaluationResult = await response.json()
      setResult(data)
      setAgentStep('done')
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An unexpected error occurred')
      setAgentStep('idle')
    }
  }

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      handleSubmit()
    }
  }

  const handleReset = () => {
    setResult(null)
    setAgentStep('idle')
    setError(null)
    setPrompt('')
  }

  return (
    <div className="min-h-screen bg-gray-950 text-white">
      {/* Header */}
      <header className="border-b border-gray-800/50 bg-gray-950/80 backdrop-blur-sm">
        <div className="mx-auto flex max-w-6xl items-center justify-between px-6 py-4">
          <div className="flex items-center gap-3">
            <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-gradient-to-br from-blue-500 to-purple-600">
              <svg className="h-5 w-5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z" />
              </svg>
            </div>
            <div>
              <h1 className="text-lg font-bold tracking-tight">Multi-Agent LLM Evaluator</h1>
              <p className="text-xs text-gray-500">Powered by dual-agent architecture</p>
            </div>
          </div>
          <div className="flex items-center gap-2">
            <span className="rounded-full bg-emerald-500/10 px-3 py-1 text-xs font-medium text-emerald-400 ring-1 ring-emerald-500/20">
              Simulation Mode
            </span>
          </div>
        </div>
      </header>

      <main className="mx-auto max-w-6xl px-6 py-8">
        {/* Architecture Info */}
        <div className="mb-8 grid grid-cols-1 gap-4 md:grid-cols-3">
          <div className="rounded-xl border border-blue-500/20 bg-blue-500/5 p-4">
            <div className="mb-2 flex items-center gap-2">
              <div className="h-2 w-2 rounded-full bg-blue-400" />
              <span className="text-xs font-bold uppercase tracking-wider text-blue-400">Agent 1 - Model A</span>
            </div>
            <p className="text-sm font-semibold text-white">GPT-5.1-Codex</p>
            <p className="text-xs text-gray-500">OpenAI - Advanced reasoning</p>
          </div>
          <div className="rounded-xl border border-purple-500/20 bg-purple-500/5 p-4">
            <div className="mb-2 flex items-center gap-2">
              <div className="h-2 w-2 rounded-full bg-purple-400" />
              <span className="text-xs font-bold uppercase tracking-wider text-purple-400">Agent 1 - Model B</span>
            </div>
            <p className="text-sm font-semibold text-white">SWE 1.5 Fast</p>
            <p className="text-xs text-gray-500">SWE AI - Speed optimized</p>
          </div>
          <div className="rounded-xl border border-amber-500/20 bg-amber-500/5 p-4">
            <div className="mb-2 flex items-center gap-2">
              <div className="h-2 w-2 rounded-full bg-amber-400" />
              <span className="text-xs font-bold uppercase tracking-wider text-amber-400">Agent 2 - Evaluator</span>
            </div>
            <p className="text-sm font-semibold text-white">Claude Sonnet 4.5</p>
            <p className="text-xs text-gray-500">Anthropic - Comparison judge</p>
          </div>
        </div>

        {/* Input Section */}
        <div className="mb-8 rounded-xl border border-gray-800 bg-gray-900/50 p-6">
          <label className="mb-2 block text-sm font-semibold text-gray-300">
            Enter your prompt
          </label>
          <div className="flex gap-3">
            <textarea
              value={prompt}
              onChange={(e) => setPrompt(e.target.value)}
              onKeyDown={handleKeyDown}
              placeholder="Type your prompt here... (e.g., 'Explain the best approach to build a microservices architecture')"
              className="flex-1 resize-none rounded-lg border border-gray-700 bg-gray-800 px-4 py-3 text-sm text-white placeholder-gray-500 outline-none transition-colors focus:border-blue-500 focus:ring-1 focus:ring-blue-500/50"
              rows={3}
              disabled={agentStep !== 'idle' && agentStep !== 'done'}
            />
            <div className="flex flex-col gap-2">
              <button
                onClick={handleSubmit}
                disabled={!prompt.trim() || (agentStep !== 'idle' && agentStep !== 'done')}
                className="rounded-lg bg-gradient-to-r from-blue-600 to-purple-600 px-6 py-3 text-sm font-semibold text-white shadow-lg shadow-blue-500/25 transition-all hover:from-blue-500 hover:to-purple-500 hover:shadow-blue-500/40 disabled:cursor-not-allowed disabled:opacity-50 disabled:shadow-none"
              >
                {agentStep === 'idle' || agentStep === 'done' ? (
                  <span className="flex items-center gap-2">
                    <svg className="h-4 w-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" />
                    </svg>
                    Evaluate
                  </span>
                ) : (
                  <span className="flex items-center gap-2">
                    <svg className="h-4 w-4 animate-spin" fill="none" viewBox="0 0 24 24">
                      <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" />
                      <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z" />
                    </svg>
                    Running...
                  </span>
                )}
              </button>
              {result && (
                <button
                  onClick={handleReset}
                  className="rounded-lg border border-gray-700 px-6 py-2 text-xs text-gray-400 transition-colors hover:border-gray-600 hover:text-white"
                >
                  Reset
                </button>
              )}
            </div>
          </div>
          {error && (
            <div className="mt-3 rounded-lg border border-red-500/30 bg-red-500/10 px-4 py-2 text-sm text-red-400">
              {error}
            </div>
          )}
        </div>

        {/* Pipeline Progress */}
        {agentStep !== 'idle' && (
          <div className="mb-8 rounded-xl border border-gray-800 bg-gray-900/50 p-6">
            <h2 className="mb-4 text-sm font-bold uppercase tracking-wider text-gray-400">
              Processing Pipeline
            </h2>
            <div className="flex items-center justify-between">
              <PipelineStep
                step={1}
                label="Agent 1: Generate"
                description="GPT-5.1-Codex & SWE 1.5 Fast"
                isActive={agentStep === 'agent1'}
                isComplete={agentStep === 'agent2' || agentStep === 'done'}
              />
              <div className={`mx-4 h-0.5 flex-1 transition-all duration-500 ${agentStep === 'agent2' || agentStep === 'done' ? 'bg-emerald-500' : 'bg-gray-800'}`} />
              <PipelineStep
                step={2}
                label="Agent 2: Evaluate"
                description="Claude Sonnet 4.5 comparison"
                isActive={agentStep === 'agent2'}
                isComplete={agentStep === 'done'}
              />
              <div className={`mx-4 h-0.5 flex-1 transition-all duration-500 ${agentStep === 'done' ? 'bg-emerald-500' : 'bg-gray-800'}`} />
              <PipelineStep
                step={3}
                label="Complete"
                description="Results ready"
                isActive={false}
                isComplete={agentStep === 'done'}
              />
            </div>
          </div>
        )}

        {/* Results */}
        {result && (
          <div className="space-y-8 animate-in fade-in duration-500">
            {/* Winner Banner */}
            <div className="rounded-xl border border-emerald-500/30 bg-gradient-to-r from-emerald-950/50 to-gray-900 p-6 text-center">
              <p className="mb-1 text-xs font-bold uppercase tracking-widest text-emerald-400">
                Winner - Evaluated by {result.evaluator_model}
              </p>
              <h2 className="text-3xl font-bold text-white">{result.best_model}</h2>
              <div className="mt-3 flex items-center justify-center gap-2">
                <span className="text-sm text-gray-400">Confidence:</span>
                <div className="h-2 w-32 overflow-hidden rounded-full bg-gray-800">
                  <div
                    className="h-full rounded-full bg-gradient-to-r from-emerald-500 to-emerald-400 transition-all duration-1000"
                    style={{ width: `${result.confidence_score * 100}%` }}
                  />
                </div>
                <span className="text-sm font-semibold text-emerald-400">
                  {(result.confidence_score * 100).toFixed(0)}%
                </span>
              </div>
            </div>

            {/* Model Responses Side by Side */}
            <div>
              <h2 className="mb-4 text-sm font-bold uppercase tracking-wider text-gray-400">
                Agent 1: Model Responses
              </h2>
              <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
                <ResponseCard
                  response={result.gpt_codex_response}
                  isBest={result.best_model === 'GPT-5.1-Codex'}
                />
                <ResponseCard
                  response={result.swe_fast_response}
                  isBest={result.best_model === 'SWE 1.5 Fast'}
                />
              </div>
            </div>

            {/* Evaluation Reasoning */}
            <div className="rounded-xl border border-amber-500/20 bg-amber-500/5 p-6">
              <div className="mb-4 flex items-center gap-3">
                <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-amber-500/20">
                  <svg className="h-5 w-5 text-amber-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                  </svg>
                </div>
                <div>
                  <h3 className="text-lg font-bold text-white">Agent 2: Evaluation Report</h3>
                  <p className="text-xs text-gray-500">
                    Evaluated by {result.evaluator_model} (Anthropic)
                  </p>
                </div>
              </div>
              <div className="whitespace-pre-wrap text-sm leading-relaxed text-gray-300">
                <MarkdownText text={result.evaluation_reasoning} />
              </div>
            </div>
          </div>
        )}

        {/* Empty State */}
        {agentStep === 'idle' && !result && (
          <div className="flex flex-col items-center justify-center py-20 text-center">
            <div className="mb-6 flex h-20 w-20 items-center justify-center rounded-2xl bg-gray-800/50">
              <svg className="h-10 w-10 text-gray-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M8 9l3 3-3 3m5 0h3M5 20h14a2 2 0 002-2V6a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" />
              </svg>
            </div>
            <h3 className="mb-2 text-xl font-semibold text-gray-400">Ready to Compare</h3>
            <p className="max-w-md text-sm text-gray-600">
              Enter a prompt above and click Evaluate. Agent 1 will generate responses from
              GPT-5.1-Codex and SWE 1.5 Fast, then Agent 2 will use Claude Sonnet 4.5 to
              determine which model produced the best output.
            </p>
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="mt-auto border-t border-gray-800/50 py-6 text-center text-xs text-gray-600">
        Multi-Agent LLM Evaluator &middot; Agent 1 (GPT-5.1-Codex + SWE 1.5 Fast) &middot; Agent 2 (Claude Sonnet 4.5) &middot; Simulation Mode
      </footer>
    </div>
  )
}

export default App
