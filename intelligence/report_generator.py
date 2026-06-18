from intelligence.severity_engine import (
    SeverityEngine
)

from ontology.issue_catalog import (
    ISSUE_CATALOG
)

from intelligence.business_impact_engine import (
    BusinessImpactEngine
)


class ReportGenerator:

    def __init__(self):

        self.severity_engine = (
            SeverityEngine()
        )

        self.business_engine = (
            BusinessImpactEngine()
        )

    def generate(
        self,
        issue_database
    ):

        report = []

        for issue_id, data in (
            issue_database.items()
        ):

            if issue_id == "NO_ISSUE":
                continue

            catalog_data = ISSUE_CATALOG.get(

                issue_id,

                {

                    "department":
                    "Unknown",

                    "team":
                    "Unknown",

                    "priority":
                    "P3",

                    "category":
                    "Unknown"
                }
            )

            severity = (

                self.severity_engine.calculate(

                    issue_id,

                    data
                )
            )

            top_player_segment = max(

                data["player_segments"],

                key=data["player_segments"].get
            )

            business_impact = (

                self.business_engine.calculate(

                    {

                        "count":
                        data["count"],

                        "impact_score":
                        data["impact_score"],

                        "helpful_count":
                        data["helpful_count"],

                        "top_player_segment":
                        top_player_segment
                    }
                )
            )

            report.append({

                "issue_id":
                issue_id,

                "count":
                data["count"],

                "impact_score":
                data["impact_score"],

                "helpful_count":
                data["helpful_count"],

                "severity":
                severity,

                "department":
                catalog_data["department"],

                "team":
                catalog_data["team"],

                "priority":
                catalog_data["priority"],

                "category":
                catalog_data["category"],

                "top_language":
                max(
                    data["languages"],
                    key=data["languages"].get
                ),

                "top_player_segment":
                top_player_segment,

                "business_impact":
                business_impact,

                "signal_type":
                catalog_data.get(
                    "signal_type",
                    "negative"
                ),
            })

        report = sorted(

            report,

            key=lambda x: (

                x["impact_score"],

                x["count"]
            ),

            reverse=True
        )

        return report