from intelligence.developer_agent import (
    DeveloperAgent
)


class DeveloperReportGenerator:

    def __init__(self):

        self.agent = (
            DeveloperAgent()
        )

    def generate(
        self,
        report
    ):

        lines = []

        lines.append(
            "GAME INTELLIGENCE REPORT"
        )

        lines.append(
            "=" * 60
        )

        rank = 1

        for issue in report:

            lines.append("")

            lines.append(
                f"TOP ISSUE #{rank}"
            )

            lines.append(
                f"Issue: {issue['issue_id']}"
            )

            lines.append(
                f"Severity: {issue['severity']}"
            )

            lines.append(
                f"Priority: {issue['priority']}"
            )

            lines.append(
                f"Department: {issue['department']}"
            )

            lines.append(
                f"Team: {issue['team']}"
            )

            lines.append(
                f"Category: {issue['category']}"
            )

            lines.append(
                f"Mentions: {issue['count']}"
            )

            lines.append(
                f"Impact Score: {issue['impact_score']}"
            )

            lines.append(
                f"Helpful Votes: {issue['helpful_count']}"
            )

            lines.append(
                f"Business Impact: {issue['business_impact']}"
            )

            lines.append(
                f"Top Language: {issue['top_language']}"
            )

            lines.append(
                f"Top Player Segment: {issue['top_player_segment']}"
            )

            lines.append("")
            lines.append(
                "Recommended Actions:"
            )

            actions = self.agent.recommend(
                issue["issue_id"]
            )

            for action in actions:

                lines.append(
                    f" - {action}"
                )

            lines.append(
                "-" * 60
            )

            rank += 1

        return "\n".join(
            lines
        )