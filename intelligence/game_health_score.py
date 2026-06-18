class GameHealthScore:

    def calculate(
        self,
        report,
        known_reviews
    ):

        scores = {

            "anti_cheat_health": 100,

            "matchmaking_health": 100,

            "performance_health": 100,

            "community_health": 100,

            "economy_health": 100
        }

        for issue in report:

            count = issue["count"]

            percentage = (
                count
                /
                max(known_reviews, 1)
            )

            penalty = min(

                percentage * 30,

                25

            )   

            issue_id = issue["issue_id"]

            if (
                "CRASHES" in issue_id
                or
                "BUGS" in issue_id
                or
                "PERFORMANCE" in issue_id
            ):

                scores[
                    "performance_health"
                ] -= penalty

            elif (
                "COMMUNITY"
                in issue_id
            ):

                scores[
                    "community_health"
                ] -= penalty

            elif (
                "ANTI_CHEAT"
                in issue_id
            ):

                scores[
                    "anti_cheat_health"
                ] -= penalty

            elif (
                "MATCHMAKING"
                in issue_id
            ):

                scores[
                    "matchmaking_health"
                ] -= penalty

            elif (
                "SKIN"
                in issue_id
            ):

                scores[
                    "economy_health"
                ] -= penalty

        for key in scores:

            scores[key] = round(

                max(
                    0,
                    min(
                        100,
                        scores[key]
                    )
                ),

                1
            )

        scores[
            "overall_health"
        ] = round(

            sum(scores.values())

            /

            len(scores),

            1
        )

        return scores