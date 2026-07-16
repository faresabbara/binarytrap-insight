import type { AnalysisResponse } from '../types/analysis'

const API_BASE_URL = '/api'

export async function analyzeAlert(
  alert: Record<string, unknown>,
): Promise<AnalysisResponse> {
  const response = await fetch(`${API_BASE_URL}/analyze`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(alert),
  })

  if (!response.ok) {
    const errorBody = await response.text()
    throw new Error(
      `Analysis request failed with status ${response.status}: ${errorBody}`,
    )
  }

  return response.json() as Promise<AnalysisResponse>
}