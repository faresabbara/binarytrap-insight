export interface SecurityAlert {
  source: string
  rule_id: string
  event_id: string
  severity: number
  description: string
  source_ip: string
  destination_host: string
  target_user: string
  timestamp: string
}

export interface MitreMapping {
  tactic: string
  technique_id: string
  technique: string
}

export interface RiskAssessment {
  severity: string
  score: number
}

export interface AIAnalysis {
  executive_summary: string
  what_happened: string
  why_it_matters: string
  evidence_observed: string[]
  mitre_explanation: string
  investigation_steps: string[]
  recommended_containment: string[]
  false_positive_considerations: string[]
}

export interface AnalysisResponse {
  status: string
  alert: SecurityAlert
  mitre: MitreMapping
  risk: RiskAssessment
  analysis: AIAnalysis
}