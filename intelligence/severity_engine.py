class SeverityEngine:

    def calculate(
    self,
    issue_id,
    issue_data
    ):

        if issue_id == "NO_ISSUE":
            return "IGNORE"

        score = 0

        score += issue_data["count"]

        score += (
            issue_data["impact_score"] / 100
        )

        score += (
            issue_data["helpful_count"] / 50
        )

        if score >= 1000:
            return "CRITICAL"

        if score >= 500:
            return "HIGH"

        if score >= 200:
            return "MEDIUM"

        return "LOW"