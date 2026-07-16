import { useState } from 'react'

import { analyzeAlert } from '../services/analysisApi'
import type { AnalysisResponse } from '../types/analysis'

export function useAnalysis() {
  const [analysis, setAnalysis] = useState<AnalysisResponse | null>(null)
  const [isLoading, setIsLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  async function runAnalysis(alert: Record<string, unknown>) {
    setIsLoading(true)
    setError(null)

    try {
      const result = await analyzeAlert(alert)
      setAnalysis(result)
    } catch (requestError) {
      const message =
        requestError instanceof Error
          ? requestError.message
          : 'An unexpected error occurred.'

      setError(message)
      setAnalysis(null)
    } finally {
      setIsLoading(false)
    }
  }

  return {
    analysis,
    isLoading,
    error,
    runAnalysis,
  }
}