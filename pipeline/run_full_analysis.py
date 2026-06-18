import pandas as pd
import sys
import os
from utils.run_manager import (
    RunManager
)
from reports.report_exporter import (
    ReportExporter
)
PROJECT_ROOT = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

sys.path.append(
    PROJECT_ROOT
)

import json


from reports.executive_summary_generator import (
    ExecutiveSummaryGenerator
)

from intelligence.game_health_score import (
    GameHealthScore
)

from reports.evidence_report_generator import (
    EvidenceReportGenerator
)

from reports.developer_report_generator import (
    DeveloperReportGenerator
)

# from intelligence.rule_based_extractor import (
#     RuleBasedExtractor
# )

from intelligence.llm_issue_extractor import (
    LLMIssueExtractor
)

from intelligence.issue_database import (
    IssueDatabase
)

from intelligence.report_generator import (
    ReportGenerator
)

from intelligence.developer_agent import (
    DeveloperAgent
)


def run_analysis():

    run_manager = (
        RunManager()
    )

    run_dir = (
        run_manager.create_run_folder()
    )

    print(
        f"Run Directory: {run_dir}"
    )

    df = pd.read_csv(
        "data/language_reviews.csv"
    )

    # rule_engine = (
    #     RuleBasedExtractor()
    # )

    rule_engine = (
        LLMIssueExtractor()
    )

    issue_db = (
        IssueDatabase()
    )

    report_generator = (
        ReportGenerator()
    )

    developer_agent = (
        DeveloperAgent()
    )

    evidence_generator = (
        EvidenceReportGenerator()
    )

    health_engine = (
        GameHealthScore()
    )

    summary_generator = (
        ExecutiveSummaryGenerator()
    )

    run_manager = (
        RunManager()
    )

    print(
        f"Loaded {len(df)} reviews"
    )

    unknown_reviews = []

    for idx, row in df.iterrows():

        print(
            f"Processing {idx + 1}/{len(df)}"
        )

        result = (
            rule_engine.extract(
                row["review_text"]
            )
        )

        for issue in result["issues"]:

            if issue["issue_id"] in [

                "MULTIPLAYER_FUN",
                "HORROR_EXPERIENCE",
                "IMMERSION",
                "AUDIO_IMMERSION",
                "COOP_FEATURES",
                "REPLAYABILITY"

            ]:
                continue

            if issue["issue_id"] == "ANTI_CHEAT_CHEATERS":

                print("\nANTI-CHEAT MATCH")

                print(
                    row["review_text"][:500]
                )

                print("-" * 50)


        if any(
            issue["issue_id"] == "NO_ISSUE"
            for issue in result["issues"]
        ):

            unknown_reviews.append({

                "review_id":
                row["review_id"],

                "game_name":
                row["game_name"],

                "review_text":
                row["review_text"],

                "language":
                row["language"],

                "player_segment":
                row["player_segment"],

                "is_positive":
                row["is_positive"]
            })

        issue_db.add_review(

            issues=result["issues"],

            review_text=row["review_text"],

            language=row["language"],

            player_segment=row[
                "player_segment"
            ],

            impact_score=row[
                "impact_score"
            ],

            helpful_count=row[
                "helpful_count"
            ]
        )

    unknown_df = pd.DataFrame(
        unknown_reviews
    )

    unknown_df.to_csv(

        "data/unknown_reviews.csv",

        index=False
    )

    print(
        f"Saved {len(unknown_df)} unknown reviews"
    )

    report = (
        report_generator.generate(
            issue_db.summary()
        )
    )

    health_engine = (
        GameHealthScore()
    )

    known_reviews = (

        len(df)

        -

        len(unknown_reviews)

    )

    print(
        f"Known Reviews: {known_reviews}"
    )

    print(report[0]),

    health_scores = (

        health_engine.calculate(

            report,

            known_reviews

        )

    )

    print(
        "\nGAME HEALTH"
    )

    summary = (
        summary_generator.generate(
            report,
            health_scores
        )
    )

    with open(

        run_dir /
        "health_scores.json",

        "w"

    ) as f:

        json.dump(

            health_scores,

            f,

            indent=4
        )

    with open(

        str(
            run_dir /
            "executive_summary.txt"
        ),

        "w",

        encoding="utf-8"

    ) as f:

        f.write(
            summary
        )

    for metric, value in (
        health_scores.items()
    ):

        print(
            f"{metric}: {value}"
        )

    evidence_report = (

        evidence_generator.generate(
            issue_db.summary()
        )

    )

    with open(

        "reports/evidence_report.txt",

        "w",

        encoding="utf-8"

    ) as f:

        f.write(
            evidence_report
        )

    developer_report_generator = (
        DeveloperReportGenerator()
    )


    developer_report = (
        developer_report_generator.generate(
            report[:10]
        )

    )

    with open(

        str(
            run_dir /
            "developer_report.txt"
        ),

        "w",

        encoding="utf-8"

    ) as f:

        f.write(
            developer_report
        )

    exporter = (
        ReportExporter()
    )

    exporter.export_developer_report(

        report,

        str(
            run_dir /
            "developer_report.csv"
        )
    )

    for issue in report[:10]:

        print("\n" + "=" * 50)

        print(
            f"Issue: {issue['issue_id']}"
        )

        print(
            f"Severity: {issue['severity']}"
        )

        print(
            f"Priority: {issue['priority']}"
        )

        print(
            f"Department: {issue['department']}"
        )

        print(
            f"Team: {issue['team']}"
        )

        print(
            f"Category: {issue['category']}"
        )

        print(
            f"Mentions: {issue['count']}"
        )

        print(
            f"Impact: {issue['impact_score']}"
        )

        print(
            f"Helpful Votes: {issue['helpful_count']}"
        )

        print(
            "Developer Actions:"
        )

        for action in developer_agent.recommend(
            issue["issue_id"]
        ):

            print(
                f" - {action}"
            )
        
    return report

if __name__ == "__main__":

    run_analysis()


    