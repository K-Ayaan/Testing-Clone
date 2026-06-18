from reports.developer_report_generator import (
    DeveloperReportGenerator
)

sample = [

    {
        "issue_id":
        "ANTI_CHEAT_CHEATERS",

        "severity":
        "CRITICAL",

        "priority":
        "P1",

        "department":
        "Development",

        "team":
        "Anti-Cheat",

        "category":
        "Technical",

        "count":
        105,

        "impact_score":
        176872,

        "helpful_count":
        25000
    }
]

generator = (
    DeveloperReportGenerator()
)

report = (
    generator.generate(
        sample
    )
)

print(report)