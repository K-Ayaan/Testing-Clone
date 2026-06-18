from collections import defaultdict


class IssueDatabase:

    def __init__(self):

        self.issues = defaultdict(

            lambda: {

                "count": 0,

                "impact_score": 0,

                "helpful_count": 0,

                "languages": defaultdict(int),

                "player_segments": defaultdict(int),

                "positive_count": 0,

                "negative_count": 0,

                "reviews": []
            }
        )

    def add_review(
        self,
        issues,
        review_text,
        language,
        player_segment,
        impact_score,
        helpful_count
    ):

        for issue in issues:

            issue_id = issue["issue_id"]

            sentiment = issue.get(

                "sentiment",

                "unknown"
            )

            self.issues[
                issue_id
            ]["count"] += 1

            if sentiment == "positive":

                self.issues[
                    issue_id
                ][
                    "positive_count"
                ] += 1

            elif sentiment == "negative":

                self.issues[
                    issue_id
                ][
                    "negative_count"
                ] += 1



            self.issues[
                issue_id
            ]["impact_score"] += (
                impact_score
            )

            self.issues[
                issue_id
            ]["helpful_count"] += (
                helpful_count
            )

            self.issues[
                issue_id
            ]["languages"][
                language
            ] += 1

            self.issues[
                issue_id
            ]["player_segments"][
                player_segment
            ] += 1


            self.issues[issue_id]["reviews"].append({

                "review_text": review_text,

                "impact_score":
                impact_score,

                "helpful_count":
                helpful_count
            })

    def summary(self):

        return self.issues