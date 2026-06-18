from intelligence.rule_based_extractor import (
    RuleBasedExtractor
)

from intelligence.llm_issue_extractor import (
    LLMIssueExtractor
)


class HybridExtractor:

    def __init__(self):

        self.rule_engine = (
            RuleBasedExtractor()
        )

        self.llm = (
            LLMIssueExtractor()
        )

    def extract(
        self,
        review_text
    ):

        rule_result = (
            self.rule_engine.extract(
                review_text
            )
        )

        rule_issues = {

            issue["issue_id"]

            for issue in
            rule_result["issues"]

            if issue["issue_id"]
            != "NO_ISSUE"
        }

        if len(rule_issues) > 0:

            return rule_result

        return self.llm.extract(
            review_text
        )