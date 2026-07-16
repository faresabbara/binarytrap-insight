import json
import os

from dotenv import load_dotenv
from openai import OpenAI

from app.models.analysis import AIAnalysis
from app.prompts.soc_analyst_prompt import SOC_ANALYST_PROMPT

load_dotenv()


class AIAnalyzer:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def analyze(
        self,
        alert: dict,
        mitre_mapping: dict,
        risk: dict
    ) -> AIAnalysis:
        context = {
            "alert": alert,
            "mitre_mapping": mitre_mapping,
            "risk": risk
        }

        completion = self.client.beta.chat.completions.parse(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": SOC_ANALYST_PROMPT
                },
                {
                    "role": "user",
                    "content": json.dumps(context, indent=2)
                }
            ],
            response_format=AIAnalysis
        )

        analysis = completion.choices[0].message.parsed

        if analysis is None:
            raise RuntimeError("The AI model did not return a valid analysis.")

        return analysis