class IssueValidator:

    ALLOWED_IDS = {

        "NO_ISSUE",

        "COMMUNITY_TOXICITY",
        "REGIONAL_MATCHMAKING",
        "SKIN_ECONOMY",

        "ANTI_CHEAT_CHEATERS",
        "ANTI_CHEAT_VAC_VERIFICATION",

        "MATCHMAKING",

        "PERFORMANCE_FPS",

        "SERVER_LATENCY",

        "CONTENT_DROUGHT",

        "GAMEPLAY_BALANCE",

        "UI_UX",

        "CRASHES",

        "BUGS"
    }

    VALID_SENTIMENTS = {
        "positive",
        "negative",
        "neutral"
    }

    def validate(self, llm_result):

        if "issues" not in llm_result:

            return {
                "issues": [
                    {
                        "issue_id": "NO_ISSUE",
                        "sentiment": "neutral"
                    }
                ]
            }

        cleaned_issues = []

        for issue in llm_result["issues"]:

            issue_id = issue.get(
                "issue_id",
                "NO_ISSUE"
            )

            sentiment = issue.get(
                "sentiment",
                "neutral"
            )

            if issue_id not in self.ALLOWED_IDS:

                issue_id = "NO_ISSUE"

            if sentiment not in self.VALID_SENTIMENTS:

                sentiment = "neutral"

            cleaned_issues.append({

                "issue_id": issue_id,

                "sentiment": sentiment

            })

        if len(cleaned_issues) == 0:

            cleaned_issues.append({

                "issue_id": "NO_ISSUE",

                "sentiment": "neutral"

            })

        return {

            "issues": cleaned_issues

        }