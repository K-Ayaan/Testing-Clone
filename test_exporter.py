from reports.report_exporter import (
    ReportExporter
)

sample_report = [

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

        "count":
        105,

        "impact_score":
        176872
    }
]

exporter = (
    ReportExporter()
)

exporter.export_developer_report(

    sample_report,

    "reports/developer_report.csv"
)