import pandas as pd

from intelligence.issue_database import (
    IssueDatabase
)

db = IssueDatabase()

df = pd.read_csv(
    "data/language_reviews.csv"
)

for _, row in df.head(50).iterrows():

    issues = [

        {
            "issue_id":
            "ANTI_CHEAT_CHEATERS"
        }
    ]

    db.add_review(

        issues=issues,

        language=row[
            "language"
        ],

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

summary = db.summary()

print(

    summary[
        "ANTI_CHEAT_CHEATERS"
    ]

)