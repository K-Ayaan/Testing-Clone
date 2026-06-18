import requests
import json
from intelligence.issue_validator import (
    IssueValidator
)


class LLMIssueExtractor:

    def __init__(self):

        self.url = "http://localhost:11434/api/generate"

        self.model = "qwen2.5:3b"

        self.validator = IssueValidator()

    def extract(self, review):

        prompt = prompt = f"""
Classify the game review.

Allowed issue IDs:

BUGS
CRASHES
PERFORMANCE_FPS
SERVER_CONNECTIVITY
SERVER_LATENCY
MULTIPLAYER_CONNECTIVITY
MULTIPLAYER_FUN
HORROR_EXPERIENCE
HORROR_EFFECTIVENESS
IMMERSION
AUDIO_IMMERSION
CONTENT_REQUESTS
REPLAYABILITY
GAMEPLAY_CLARITY
TUTORIAL_ONBOARDING
UI_UX_PROBLEMS
LOCALIZATION
GAMEPLAY_BALANCE
COMMUNITY_TOXICITY
NO_ISSUE

Rules:

- Return JSON only.
- Maximum 3 issues.
- Do not invent issue IDs.
- If no actionable issue exists return NO_ISSUE.
- NO_ISSUE cannot appear together with other issues.

Format:

{{
  "issues":[
    {{
      "issue_id":"BUGS",
      "sentiment":"negative"
    }}
  ]
}}
========================================
REVIEW
========================================
"""
        prompt += review

        response = requests.post(

          self.url,

          json={

            "model": self.model,

            "prompt": prompt,

            "stream": False,

            "options": {

                "temperature": 0,

                "num_predict": 150

            }
          }
        )

        result = response.json()

        raw_output = result["response"]

        print(raw_output)
        print("-" * 80)

        try:

            parsed = json.loads(
            raw_output
        )

        except:

            parsed = {
                "issues": [
                    {
                        "issue_id": "NO_ISSUE",
                        "sentiment": "neutral"
                    }
                ]
            }

        validated = (
            self.validator.validate(
                parsed
            )
        )

        issues = validated.get(
            "issues",
            []
        )

        real_issues = [

            issue

            for issue in issues

            if issue["issue_id"]
            != "NO_ISSUE"
        ]

        if real_issues:

            validated["issues"] = (
                real_issues
            )

        

        return validated