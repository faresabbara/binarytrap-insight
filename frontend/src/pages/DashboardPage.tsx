import { useState } from 'react'

import { useAnalysis } from '../hooks/useAnalysis'

const SAMPLE_ALERT = `{
  "rule_id": "60122",
  "rule_level": 10,
  "description": "Logon Failure - Unknown user or bad password",
  "event_id": "4625",
  "source_ip": "192.168.116.130",
  "destination_host": "DESKTOP-8TEVS6L",
  "target_user": "administrator",
  "timestamp": "2026-07-16T14:32:10Z"
}`

export function DashboardPage() {
  const [alertJson, setAlertJson] = useState(SAMPLE_ALERT)
  const [jsonError, setJsonError] = useState<string | null>(null)

  const { analysis, isLoading, error, runAnalysis } = useAnalysis()

  async function handleAnalyze() {
    try {
      const parsedAlert = JSON.parse(alertJson) as Record<string, unknown>
      setJsonError(null)
      await runAnalysis(parsedAlert)
    } catch {
      setJsonError('The alert must contain valid JSON.')
    }
  }

  return (
    <main>
      <h1>BinaryTrap Insight</h1>
      <p>AI-assisted security alert analysis.</p>

      <section>
        <h2>Analyze Alert</h2>

        <textarea
          value={alertJson}
          onChange={(event) => setAlertJson(event.target.value)}
          rows={14}
          spellCheck={false}
        />

        <button type="button" onClick={handleAnalyze} disabled={isLoading}>
          {isLoading ? 'Analyzing...' : 'Analyze Alert'}
        </button>

        {jsonError && <p>{jsonError}</p>}
        {error && <p>{error}</p>}
      </section>

      {analysis && (
        <section>
          <h2>Analysis Result</h2>

          <h3>Risk</h3>
          <p>
            {analysis.risk.severity} — {analysis.risk.score}/100
          </p>

          <h3>MITRE ATT&CK</h3>
          <p>
            {analysis.mitre.tactic} — {analysis.mitre.technique_id}{' '}
            {analysis.mitre.technique}
          </p>

          <h3>Executive Summary</h3>
          <p>{analysis.analysis.executive_summary}</p>

          <h3>Investigation Steps</h3>
          <ul>
            {analysis.analysis.investigation_steps.map((step) => (
              <li key={step}>{step}</li>
            ))}
          </ul>

          <h3>Recommended Containment</h3>
          <ul>
            {analysis.analysis.recommended_containment.map((action) => (
              <li key={action}>{action}</li>
            ))}
          </ul>
        </section>
      )}
    </main>
  )
}