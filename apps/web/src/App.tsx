import { ChangeEvent, useRef, useState } from "react"

type ReportResult = {
  test_name: string
  value: number | string | null
  unit: string | null
  reference_range: string | null
  status: "NORMAL" | "LOW" | "HIGH" | "NEEDS_REVIEW"
  confidence: number
  needs_review: boolean
  severity?: "normal" | "attention" | "review"
  explanation?: string
  action?: string
  raw_line?: string
}

type ReportSummary = {
  total_tests: number
  needs_review: number
  normal: number
  low: number
  high: number
}

type AIResult = {
  test_name: string
  status: "LOW" | "HIGH" | "NEEDS_REVIEW"
  value: number | string | null
  unit: string | null
  reference_range: string | null
  explanation: string
  possible_symptoms: string[]
  possible_causes: string[]
  what_to_do: string[]
  precautions: string[]
  what_to_avoid: string[]
  when_to_see_doctor: string[]
  urgent_warning_signs: string[]
}

type AIAnalysis = {
  enabled: boolean
  ai_used: boolean
  model: string
  overall_summary: string
  results: AIResult[]
  general_precautions: string[]
  medical_disclaimer: string
}

type AnalysisResponse = {
  success: boolean
  report_id: string
  original_filename: string
  analysis: {
    success: boolean
    extracted_text: string
    results: ReportResult[]
    summary: ReportSummary
    ai_analysis?: AIAnalysis
  }
}

const API_URL = "http://127.0.0.1:8000"

export default function App() {
  const inputRef = useRef<HTMLInputElement>(null)

  const [file, setFile] = useState<File | null>(null)
  const [result, setResult] = useState<AnalysisResponse | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState("")
  const [dragOver, setDragOver] = useState(false)
  const [progress, setProgress] = useState(0)
  const [progressStage, setProgressStage] = useState("")

  const handleFileChange = (event: ChangeEvent<HTMLInputElement>) => {
    const selectedFile = event.target.files?.[0]
    if (!selectedFile) return
    setError("")
    setResult(null)
    setFile(selectedFile)
  }

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault()
    setDragOver(false)
    const droppedFile = e.dataTransfer.files[0]
    if (droppedFile) {
      setError("")
      setResult(null)
      setFile(droppedFile)
    }
  }

  const analyzeReport = async () => {
    if (!file) {
      setError("Please select a medical report first.")
      return
    }

    setLoading(true)
    setError("")
    setResult(null)
    setProgress(0)
    setProgressStage("Uploading file...")

    // Simulate progress stages while backend processes
    const stages = [
      { at: 5, label: "Uploading file..." },
      { at: 15, label: "OCR extracting text..." },
      { at: 35, label: "Reading lab values..." },
      { at: 50, label: "Parsing results..." },
      { at: 60, label: "Interpreting values..." },
      { at: 72, label: "Running AI analysis..." },
      { at: 85, label: "Generating explanations..." },
      { at: 92, label: "Finalizing report..." },
    ]

    let stageIndex = 0
    const progressInterval = setInterval(() => {
      if (stageIndex < stages.length) {
        setProgress(stages[stageIndex].at)
        setProgressStage(stages[stageIndex].label)
        stageIndex++
      }
    }, 1500)

    try {
      const formData = new FormData()
      formData.append("file", file)

      const response = await fetch(`${API_URL}/api/reports/upload`, {
        method: "POST",
        body: formData,
      })

      clearInterval(progressInterval)

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data?.detail || "Failed to process the medical report.")
      }

      setProgress(100)
      setProgressStage("Complete!")
      // Brief delay so user sees 100%
      await new Promise((r) => setTimeout(r, 400))
      setResult(data)
    } catch (err) {
      clearInterval(progressInterval)
      setError(
        err instanceof Error
          ? err.message
          : "Something went wrong while processing the report.",
      )
    } finally {
      setLoading(false)
      setProgress(0)
      setProgressStage("")
    }
  }

  const reset = () => {
    setFile(null)
    setResult(null)
    setError("")
    if (inputRef.current) {
      inputRef.current.value = ""
    }
  }

  const summary = result?.analysis.summary
  const ai = result?.analysis.ai_analysis

  return (
    <div className="min-h-screen bg-[#0a0e1a]">
      {/* Gradient background effects */}
      <div className="pointer-events-none fixed inset-0 overflow-hidden">
        <div className="absolute -top-40 -right-40 h-[500px] w-[500px] rounded-full bg-blue-600/5 blur-[120px]" />
        <div className="absolute -bottom-40 -left-40 h-[500px] w-[500px] rounded-full bg-violet-600/5 blur-[120px]" />
      </div>

      <div className="relative mx-auto w-full max-w-7xl px-4 sm:px-6 lg:px-8">
        {/* NAVBAR */}
        <nav className="flex items-center justify-between border-b border-white/5 py-5">
          <div className="flex items-center gap-3">
            <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-gradient-to-br from-blue-500 to-violet-600 text-sm font-bold text-white shadow-lg shadow-blue-500/20">
              M
            </div>
            <span className="text-lg font-semibold tracking-tight text-white">
              MedScan<span className="text-blue-400">AI</span>
            </span>
          </div>

          {result && (
            <button
              type="button"
              onClick={reset}
              className="rounded-lg border border-white/10 bg-white/5 px-4 py-2 text-sm font-medium text-slate-300 backdrop-blur transition hover:border-white/20 hover:bg-white/10 hover:text-white"
            >
              ← New Analysis
            </button>
          )}
        </nav>

        {/* HERO / UPLOAD SECTION */}
        {!result && (
          <div className="py-16 sm:py-24">
            {/* Hero text */}
            <div className="mx-auto max-w-3xl text-center">
              <div className="mb-6 inline-flex items-center gap-2 rounded-full border border-blue-500/20 bg-blue-500/5 px-4 py-1.5 text-xs font-medium text-blue-400">
                <span className="h-1.5 w-1.5 rounded-full bg-blue-400 animate-pulse" />
                AI-Powered Medical Analysis
              </div>

              <h1 className="text-4xl font-bold tracking-tight text-white sm:text-5xl lg:text-6xl">
                Instant Medical Report{" "}
                <span className="bg-gradient-to-r from-blue-400 via-violet-400 to-blue-400 bg-clip-text text-transparent">
                  Intelligence
                </span>
              </h1>

              <p className="mt-6 text-lg leading-8 text-slate-400">
                Upload your lab report and get structured results with AI-powered
                explanations, health insights, and actionable recommendations in seconds.
              </p>
            </div>

            {/* Upload card */}
            <div className="mx-auto mt-12 max-w-2xl">
              <div className="overflow-hidden rounded-2xl border border-white/10 bg-white/[0.02] shadow-2xl shadow-black/20 backdrop-blur-sm">
                <div className="p-8">
                  <div
                    className={`group relative cursor-pointer rounded-xl border-2 border-dashed p-10 text-center transition-all ${
                      dragOver
                        ? "border-blue-400 bg-blue-500/5"
                        : "border-white/10 hover:border-blue-500/50 hover:bg-white/[0.02]"
                    }`}
                    onClick={() => inputRef.current?.click()}
                    onDragOver={(e) => { e.preventDefault(); setDragOver(true) }}
                    onDragLeave={() => setDragOver(false)}
                    onDrop={handleDrop}
                  >
                    <div className="mx-auto mb-4 flex h-14 w-14 items-center justify-center rounded-2xl bg-gradient-to-br from-blue-500/10 to-violet-500/10 ring-1 ring-blue-500/20">
                      <svg className="h-6 w-6 text-blue-400" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth={1.5}>
                        <path strokeLinecap="round" strokeLinejoin="round" d="M3 16.5v2.25A2.25 2.25 0 005.25 21h13.5A2.25 2.25 0 0021 18.75V16.5m-13.5-9L12 3m0 0l4.5 4.5M12 3v13.5" />
                      </svg>
                    </div>

                    <h2 className="text-lg font-semibold text-white">
                      Drop your report here
                    </h2>

                    <p className="mt-2 text-sm text-slate-500">
                      or click to browse • PDF, PNG, JPG, JPEG, WEBP
                    </p>

                    <input
                      ref={inputRef}
                      type="file"
                      accept=".pdf,.png,.jpg,.jpeg,.webp"
                      className="hidden"
                      onChange={handleFileChange}
                    />
                  </div>

                  {/* Selected file */}
                  {file && (
                    <div className="mt-5 flex items-center justify-between rounded-xl border border-white/10 bg-white/[0.03] p-4">
                      <div className="flex items-center gap-3">
                        <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-blue-500/10 text-blue-400">
                          <svg className="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth={1.5}>
                            <path strokeLinecap="round" strokeLinejoin="round" d="M19.5 14.25v-2.625a3.375 3.375 0 00-3.375-3.375h-1.5A1.125 1.125 0 0113.5 7.125v-1.5a3.375 3.375 0 00-3.375-3.375H8.25m2.25 0H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 00-9-9z" />
                          </svg>
                        </div>
                        <div>
                          <p className="text-sm font-medium text-white">{file.name}</p>
                          <p className="text-xs text-slate-500">
                            {(file.size / 1024 / 1024).toFixed(2)} MB
                          </p>
                        </div>
                      </div>

                      <button
                        type="button"
                        disabled={loading}
                        onClick={analyzeReport}
                        className="relative overflow-hidden rounded-lg bg-gradient-to-r from-blue-500 to-violet-600 px-5 py-2.5 text-sm font-semibold text-white shadow-lg shadow-blue-500/25 transition hover:shadow-blue-500/40 hover:brightness-110 disabled:cursor-not-allowed disabled:opacity-50"
                      >
                        {loading ? (
                          <span className="flex items-center gap-2">
                            <svg className="h-4 w-4 animate-spin" viewBox="0 0 24 24" fill="none">
                              <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" />
                              <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z" />
                            </svg>
                            Analyzing...
                          </span>
                        ) : (
                          "Analyze Report"
                        )}
                      </button>
                    </div>
                  )}

                  {/* Loading state */}
                  {loading && (
                    <div className="mt-5 rounded-xl border border-blue-500/20 bg-blue-500/5 p-4">
                      <div className="flex items-center justify-between">
                        <div className="flex items-center gap-3">
                          <div className="h-2 w-2 rounded-full bg-blue-400 animate-pulse" />
                          <p className="text-sm text-blue-300">
                            {progressStage || "Processing..."}
                          </p>
                        </div>
                        <span className="text-sm font-bold text-blue-400">
                          {progress > 0 ? `${progress}%` : ""}
                        </span>
                      </div>
                      <div className="mt-3 h-2 overflow-hidden rounded-full bg-blue-950">
                        <div
                          className="h-full rounded-full bg-gradient-to-r from-blue-500 to-violet-500 transition-all duration-500 ease-out"
                          style={{ width: `${Math.max(progress, 3)}%` }}
                        />
                      </div>
                      <p className="mt-2 text-xs text-slate-500">
                        OCR extraction → Parsing → AI analysis
                      </p>
                    </div>
                  )}

                  {/* Error */}
                  {error && (
                    <div className="mt-5 rounded-xl border border-red-500/20 bg-red-500/5 p-4">
                      <div className="flex items-center gap-2">
                        <svg className="h-4 w-4 text-red-400" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth={2}>
                          <path strokeLinecap="round" strokeLinejoin="round" d="M12 9v3.75m9-.75a9 9 0 11-18 0 9 9 0 0118 0zm-9 3.75h.008v.008H12v-.008z" />
                        </svg>
                        <p className="text-sm text-red-300">{error}</p>
                      </div>
                    </div>
                  )}
                </div>
              </div>

              {/* Features row */}
              <div className="mt-10 grid grid-cols-1 gap-4 sm:grid-cols-3">
                <FeatureCard
                  icon="🔬"
                  title="OCR Extraction"
                  description="Extracts lab values from scanned or digital reports"
                />
                <FeatureCard
                  icon="🧠"
                  title="AI Analysis"
                  description="Gemini-powered interpretation of your results"
                />
                <FeatureCard
                  icon="📋"
                  title="Action Items"
                  description="Get personalized precautions and next steps"
                />
              </div>
            </div>
          </div>
        )}

        {/* =====================================================
            RESULTS
        ====================================================== */}

        {result && summary && (
          <div className="space-y-8 py-10">

            {/* REPORT HEADER */}
            <section className="rounded-2xl border border-white/10 bg-white/[0.02] p-6 backdrop-blur">
              <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
                <div>
                  <p className="text-xs font-medium uppercase tracking-wider text-slate-500">
                    Analysis Complete
                  </p>
                  <h2 className="mt-1 text-xl font-semibold text-white">
                    {result.original_filename}
                  </h2>
                  <p className="mt-1 font-mono text-xs text-slate-600">
                    ID: {result.report_id}
                  </p>
                </div>
                <div className="flex items-center gap-2 rounded-full border border-emerald-500/20 bg-emerald-500/5 px-4 py-2 text-xs font-medium text-emerald-400">
                  <span className="h-2 w-2 rounded-full bg-emerald-400" />
                  Successfully Processed
                </div>
              </div>
            </section>

            {/* =================================================
                SUMMARY CARDS
            ================================================== */}

            <section>
              <h2 className="mb-4 text-lg font-semibold text-white">
                Summary Overview
              </h2>

              <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-5">
                <SummaryCard
                  label="Total Tests"
                  value={summary.total_tests}
                  icon="🧪"
                  gradient="from-slate-500/10 to-slate-600/10"
                  borderColor="border-white/10"
                />
                <SummaryCard
                  label="Normal"
                  value={summary.normal}
                  icon="✓"
                  gradient="from-emerald-500/10 to-emerald-600/10"
                  borderColor="border-emerald-500/20"
                  valueColor="text-emerald-400"
                />
                <SummaryCard
                  label="Low"
                  value={summary.low}
                  icon="↓"
                  gradient="from-amber-500/10 to-amber-600/10"
                  borderColor="border-amber-500/20"
                  valueColor="text-amber-400"
                />
                <SummaryCard
                  label="High"
                  value={summary.high}
                  icon="↑"
                  gradient="from-red-500/10 to-red-600/10"
                  borderColor="border-red-500/20"
                  valueColor="text-red-400"
                />
                <SummaryCard
                  label="Review"
                  value={summary.needs_review}
                  icon="⚠"
                  gradient="from-orange-500/10 to-orange-600/10"
                  borderColor="border-orange-500/20"
                  valueColor="text-orange-400"
                />
              </div>
            </section>

            {/* =================================================
                EXTRACTION RELIABILITY
            ================================================== */}

            <section className="rounded-2xl border border-white/10 bg-white/[0.02] p-6">
              <div className="flex flex-col gap-2 sm:flex-row sm:items-center sm:justify-between">
                <div>
                  <h2 className="font-semibold text-white">Extraction Confidence</h2>
                  <p className="text-sm text-slate-500">
                    Results confidently extracted from OCR
                  </p>
                </div>
                <div className="text-2xl font-bold text-blue-400">
                  {summary.total_tests > 0
                    ? Math.round(
                        ((summary.total_tests - summary.needs_review) / summary.total_tests) * 100,
                      )
                    : 0}
                  %
                </div>
              </div>

              <div className="mt-4 h-2 overflow-hidden rounded-full bg-white/5">
                <div
                  className="h-full rounded-full bg-gradient-to-r from-blue-500 to-violet-500 transition-all duration-700"
                  style={{
                    width: `${
                      summary.total_tests
                        ? ((summary.total_tests - summary.needs_review) / summary.total_tests) * 100
                        : 0
                    }%`,
                  }}
                />
              </div>

              <p className="mt-3 text-xs text-slate-500">
                {summary.total_tests - summary.needs_review} of {summary.total_tests} results passed validation
              </p>
            </section>

            {/* =================================================
                AI ANALYSIS
            ================================================== */}

            {ai && (
              <section className="overflow-hidden rounded-2xl border border-violet-500/20 bg-gradient-to-br from-violet-500/[0.03] via-white/[0.01] to-blue-500/[0.03]">
                <div className="border-b border-white/5 p-6">
                  <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
                    <div className="flex items-center gap-4">
                      <div className="flex h-12 w-12 items-center justify-center rounded-xl bg-gradient-to-br from-blue-500/20 to-violet-500/20 ring-1 ring-violet-500/30">
                        <svg className="h-6 w-6 text-violet-400" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth={1.5}>
                          <path strokeLinecap="round" strokeLinejoin="round" d="M9.813 15.904L9 18.75l-.813-2.846a4.5 4.5 0 00-3.09-3.09L2.25 12l2.846-.813a4.5 4.5 0 003.09-3.09L9 5.25l.813 2.846a4.5 4.5 0 003.09 3.09L15.75 12l-2.846.813a4.5 4.5 0 00-3.09 3.09zM18.259 8.715L18 9.75l-.259-1.035a3.375 3.375 0 00-2.455-2.456L14.25 6l1.036-.259a3.375 3.375 0 002.455-2.456L18 2.25l.259 1.035a3.375 3.375 0 002.455 2.456L21.75 6l-1.036.259a3.375 3.375 0 00-2.455 2.456zM16.894 20.567L16.5 21.75l-.394-1.183a2.25 2.25 0 00-1.423-1.423L13.5 18.75l1.183-.394a2.25 2.25 0 001.423-1.423l.394-1.183.394 1.183a2.25 2.25 0 001.423 1.423l1.183.394-1.183.394a2.25 2.25 0 00-1.423 1.423z" />
                        </svg>
                      </div>
                      <div>
                        <h2 className="text-xl font-bold text-white">
                          AI Medical Interpretation
                        </h2>
                        <p className="mt-0.5 text-sm text-slate-400">
                          Detailed AI analysis of abnormal findings
                        </p>
                      </div>
                    </div>
                    <div className="rounded-full border border-violet-500/20 bg-violet-500/5 px-3 py-1.5 text-xs font-medium text-violet-300">
                      {ai.ai_used ? `Model: ${ai.model}` : "No AI analysis required"}
                    </div>
                  </div>
                </div>

                <div className="space-y-6 p-6">
                  {/* OVERALL SUMMARY */}
                  <div className="rounded-xl border border-white/5 bg-white/[0.02] p-5">
                    <h3 className="flex items-center gap-2 text-sm font-semibold uppercase tracking-wider text-slate-400">
                      <span className="h-1 w-4 rounded-full bg-blue-500" />
                      Overall Interpretation
                    </h3>
                    <p className="mt-4 leading-7 text-slate-300">
                      {ai.overall_summary}
                    </p>
                  </div>

                  {/* AI FINDINGS */}
                  {ai.results.length > 0 && (
                    <div>
                      <h3 className="mb-4 text-lg font-semibold text-white">
                        Detailed Findings ({ai.results.length})
                      </h3>
                      <div className="space-y-5">
                        {ai.results.map((item, index) => (
                          <AIResultCard key={`${item.test_name}-${index}`} item={item} />
                        ))}
                      </div>
                    </div>
                  )}

                  {/* GENERAL PRECAUTIONS */}
                  {ai.general_precautions && ai.general_precautions.length > 0 && (
                    <div className="rounded-xl border border-amber-500/20 bg-amber-500/5 p-5">
                      <h3 className="flex items-center gap-2 font-semibold text-amber-300">
                        <svg className="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth={2}>
                          <path strokeLinecap="round" strokeLinejoin="round" d="M12 9v3.75m-9.303 3.376c-.866 1.5.217 3.374 1.948 3.374h14.71c1.73 0 2.813-1.874 1.948-3.374L13.949 3.378c-.866-1.5-3.032-1.5-3.898 0L2.697 16.126zM12 15.75h.007v.008H12v-.008z" />
                        </svg>
                        General Precautions
                      </h3>
                      <BulletList items={ai.general_precautions} className="text-amber-200/70" />
                    </div>
                  )}

                  {/* DISCLAIMER */}
                  {ai.medical_disclaimer && (
                    <div className="rounded-xl border border-orange-500/20 bg-orange-500/5 p-5">
                      <h3 className="flex items-center gap-2 text-sm font-semibold text-orange-300">
                        <svg className="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth={2}>
                          <path strokeLinecap="round" strokeLinejoin="round" d="M11.25 11.25l.041-.02a.75.75 0 011.063.852l-.708 2.836a.75.75 0 001.063.853l.041-.021M21 12a9 9 0 11-18 0 9 9 0 0118 0zm-9-3.75h.008v.008H12V8.25z" />
                        </svg>
                        Medical Disclaimer
                      </h3>
                      <p className="mt-2 text-sm leading-6 text-orange-200/60">
                        {ai.medical_disclaimer}
                      </p>
                    </div>
                  )}
                </div>
              </section>
            )}

            {/* =================================================
                LAB RESULTS TABLE
            ================================================== */}

            <section>
              <div className="mb-4">
                <h2 className="text-lg font-semibold text-white">
                  Laboratory Results
                </h2>
                <p className="mt-1 text-sm text-slate-500">
                  All extracted test results from your report
                </p>
              </div>

              <div className="overflow-hidden rounded-2xl border border-white/10 bg-white/[0.02]">
                <div className="overflow-x-auto">
                  <table className="w-full min-w-[900px] text-left text-sm">
                    <thead>
                      <tr className="border-b border-white/5 bg-white/[0.02]">
                        <th className="px-5 py-4 text-xs font-medium uppercase tracking-wider text-slate-500">
                          Test Name
                        </th>
                        <th className="px-5 py-4 text-xs font-medium uppercase tracking-wider text-slate-500">
                          Result
                        </th>
                        <th className="px-5 py-4 text-xs font-medium uppercase tracking-wider text-slate-500">
                          Reference
                        </th>
                        <th className="px-5 py-4 text-xs font-medium uppercase tracking-wider text-slate-500">
                          Status
                        </th>
                        <th className="px-5 py-4 text-xs font-medium uppercase tracking-wider text-slate-500">
                          Confidence
                        </th>
                        <th className="px-5 py-4 text-xs font-medium uppercase tracking-wider text-slate-500">
                          Notes
                        </th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-white/5">
                      {result.analysis.results.map((item, index) => (
                        <tr
                          key={`${item.test_name}-${index}`}
                          className="transition hover:bg-white/[0.02]"
                        >
                          <td className="px-5 py-4 font-medium text-white">
                            {item.test_name}
                          </td>
                          <td className="px-5 py-4">
                            <span className="font-semibold text-white">
                              {item.value ?? "—"}
                            </span>
                            {item.unit && (
                              <span className="ml-1.5 text-slate-500">{item.unit}</span>
                            )}
                          </td>
                          <td className="px-5 py-4 text-slate-400">
                            {item.reference_range ?? "—"}
                          </td>
                          <td className="px-5 py-4">
                            <StatusBadge status={item.status} />
                          </td>
                          <td className="px-5 py-4">
                            <div className="flex items-center gap-2">
                              <div className="h-1.5 w-16 overflow-hidden rounded-full bg-white/5">
                                <div
                                  className="h-full rounded-full bg-gradient-to-r from-blue-500 to-violet-500"
                                  style={{ width: `${Math.min(item.confidence, 100)}%` }}
                                />
                              </div>
                              <span className="text-xs text-slate-500">
                                {item.confidence}%
                              </span>
                            </div>
                          </td>
                          <td className="max-w-xs px-5 py-4 text-slate-400">
                            <p className="text-xs">
                              {item.explanation || "—"}
                            </p>
                            {item.action && (
                              <p className="mt-1 text-xs text-slate-600">{item.action}</p>
                            )}
                            {item.needs_review && item.raw_line && (
                              <details className="mt-2">
                                <summary className="cursor-pointer text-xs text-orange-400/80 hover:text-orange-300">
                                  OCR source
                                </summary>
                                <p className="mt-1 rounded bg-white/5 p-2 font-mono text-[10px] text-slate-600">
                                  {item.raw_line}
                                </p>
                              </details>
                            )}
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>
            </section>

            {/* =================================================
                SAFETY NOTICE
            ================================================== */}

            <section className="rounded-2xl border border-orange-500/20 bg-orange-500/5 p-5">
              <div className="flex gap-3">
                <svg className="mt-0.5 h-5 w-5 shrink-0 text-orange-400" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth={2}>
                  <path strokeLinecap="round" strokeLinejoin="round" d="M12 9v3.75m-9.303 3.376c-.866 1.5.217 3.374 1.948 3.374h14.71c1.73 0 2.813-1.874 1.948-3.374L13.949 3.378c-.866-1.5-3.032-1.5-3.898 0L2.697 16.126zM12 15.75h.007v.008H12v-.008z" />
                </svg>
                <div>
                  <h3 className="font-semibold text-orange-300">Important Notice</h3>
                  <p className="mt-2 text-sm leading-6 text-orange-200/60">
                    This is an AI-assisted analysis tool. Results should be verified against your
                    original report and discussed with a healthcare professional. This tool does not
                    provide medical diagnosis or replace professional care.
                  </p>
                </div>
              </div>
            </section>

            {/* Footer */}
            <footer className="border-t border-white/5 py-8 text-center text-xs text-slate-600">
              MedScan AI • AI-Powered Medical Report Analysis
            </footer>
          </div>
        )}

        {/* Footer on upload page */}
        {!result && (
          <footer className="border-t border-white/5 py-8 text-center text-xs text-slate-600">
            Built with AI-powered OCR and Gemini • For informational purposes only
          </footer>
        )}
      </div>
    </div>
  )
}

/* ============================================================
   FEATURE CARD
============================================================ */

function FeatureCard({
  icon,
  title,
  description,
}: {
  icon: string
  title: string
  description: string
}) {
  return (
    <div className="rounded-xl border border-white/5 bg-white/[0.02] p-5 text-center">
      <div className="mx-auto mb-3 flex h-10 w-10 items-center justify-center rounded-lg bg-white/5 text-lg">
        {icon}
      </div>
      <h3 className="text-sm font-medium text-white">{title}</h3>
      <p className="mt-1 text-xs text-slate-500">{description}</p>
    </div>
  )
}

/* ============================================================
   AI RESULT CARD
============================================================ */

function AIResultCard({ item }: { item: AIResult }) {
  return (
    <article className="overflow-hidden rounded-xl border border-white/10 bg-white/[0.02]">
      {/* Header */}
      <div className="border-b border-white/5 px-5 py-4">
        <div className="flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
          <div>
            <h4 className="text-lg font-bold text-white">{item.test_name}</h4>
            <div className="mt-2 flex flex-wrap items-center gap-4 text-sm">
              <span className="rounded-md bg-white/5 px-2.5 py-1 font-mono font-semibold text-white">
                {item.value ?? "—"}{item.unit ? ` ${item.unit}` : ""}
              </span>
              {item.reference_range && (
                <span className="text-slate-500">
                  Reference: {item.reference_range}
                </span>
              )}
            </div>
          </div>
          <StatusBadge status={item.status} />
        </div>
      </div>

      {/* Body */}
      <div className="p-5">
        {/* Explanation at top */}
        {item.explanation && (
          <div className="mb-5 rounded-lg border border-white/5 bg-white/[0.02] p-4">
            <p className="text-sm leading-6 text-slate-300">{item.explanation}</p>
          </div>
        )}

        {/* Grid layout for sections */}
        <div className="grid grid-cols-1 gap-4 md:grid-cols-2">
          <AIListSection title="Possible Symptoms" icon="🩺" items={item.possible_symptoms} />
          <AIListSection title="Contributing Factors" icon="📌" items={item.possible_causes} />
          <AIListSection title="What You Can Do" icon="✅" items={item.what_to_do} />
          <AIListSection title="Precautions" icon="🛡️" items={item.precautions} />
          <AIListSection title="What to Avoid" icon="⚠️" items={item.what_to_avoid} />
          <AIListSection title="When to See a Doctor" icon="👨‍⚕️" items={item.when_to_see_doctor} />
        </div>

        {/* Urgent warnings full width */}
        {item.urgent_warning_signs && item.urgent_warning_signs.length > 0 && (
          <div className="mt-4 rounded-xl border border-red-500/20 bg-red-500/5 p-4">
            <h5 className="flex items-center gap-2 font-semibold text-red-300">
              <svg className="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth={2}>
                <path strokeLinecap="round" strokeLinejoin="round" d="M12 9v3.75m-9.303 3.376c-.866 1.5.217 3.374 1.948 3.374h14.71c1.73 0 2.813-1.874 1.948-3.374L13.949 3.378c-.866-1.5-3.032-1.5-3.898 0L2.697 16.126zM12 15.75h.007v.008H12v-.008z" />
              </svg>
              Urgent Warning Signs
            </h5>
            <BulletList items={item.urgent_warning_signs} className="text-red-200/70" />
          </div>
        )}
      </div>
    </article>
  )
}

/* ============================================================
   AI TEXT SECTION
============================================================ */

function AISection({ title, icon, text }: { title: string; icon: string; text?: string }) {
  if (!text) return null
  return (
    <div>
      <h5 className="text-sm font-semibold text-slate-300">
        <span className="mr-2">{icon}</span>{title}
      </h5>
      <p className="mt-2 text-sm leading-6 text-slate-400">{text}</p>
    </div>
  )
}

/* ============================================================
   AI LIST SECTION
============================================================ */

function AIListSection({
  title,
  icon,
  items,
}: {
  title: string
  icon: string
  items?: string[]
}) {
  if (!items || items.length === 0) return null
  return (
    <div className="rounded-lg border border-white/5 bg-white/[0.01] p-3.5">
      <h5 className="mb-2 flex items-center gap-2 text-xs font-semibold uppercase tracking-wide text-slate-400">
        <span>{icon}</span>{title}
      </h5>
      <ul className="space-y-1.5">
        {items.map((item, index) => (
          <li key={`${item}-${index}`} className="flex gap-2 text-sm text-slate-300">
            <span className="mt-1.5 h-1 w-1 shrink-0 rounded-full bg-blue-400/60" />
            <span>{item}</span>
          </li>
        ))}
      </ul>
    </div>
  )
}

/* ============================================================
   BULLET LIST
============================================================ */

function BulletList({ items, className = "" }: { items: string[]; className?: string }) {
  if (!items || items.length === 0) return null
  return (
    <ul className={`mt-2 space-y-1.5 text-sm text-slate-400 ${className}`}>
      {items.map((item, index) => (
        <li key={`${item}-${index}`} className="flex gap-2">
          <span className="mt-1.5 h-1 w-1 shrink-0 rounded-full bg-blue-400/50" />
          <span>{item}</span>
        </li>
      ))}
    </ul>
  )
}

/* ============================================================
   SUMMARY CARD
============================================================ */

function SummaryCard({
  label,
  value,
  icon,
  gradient,
  borderColor,
  valueColor = "text-white",
}: {
  label: string
  value: number
  icon: string
  gradient: string
  borderColor: string
  valueColor?: string
}) {
  return (
    <div className={`rounded-xl border ${borderColor} bg-gradient-to-br ${gradient} p-5`}>
      <div className="flex items-center justify-between">
        <p className="text-xs font-medium uppercase tracking-wider text-slate-500">{label}</p>
        <span className="text-lg">{icon}</span>
      </div>
      <p className={`mt-3 text-3xl font-bold ${valueColor}`}>{value}</p>
    </div>
  )
}

/* ============================================================
   STATUS BADGE
============================================================ */

function StatusBadge({
  status,
}: {
  status: "NORMAL" | "LOW" | "HIGH" | "NEEDS_REVIEW"
}) {
  const config = {
    NORMAL: {
      bg: "bg-emerald-500/10 border-emerald-500/20 text-emerald-400",
      label: "Normal",
    },
    LOW: {
      bg: "bg-amber-500/10 border-amber-500/20 text-amber-400",
      label: "Low",
    },
    HIGH: {
      bg: "bg-red-500/10 border-red-500/20 text-red-400",
      label: "High",
    },
    NEEDS_REVIEW: {
      bg: "bg-orange-500/10 border-orange-500/20 text-orange-400",
      label: "Review",
    },
  }

  const { bg, label } = config[status]

  return (
    <span className={`inline-flex items-center rounded-full border px-2.5 py-1 text-xs font-medium ${bg}`}>
      {label}
    </span>
  )
}
