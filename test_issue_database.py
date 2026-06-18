from intelligence.issue_database import (
    IssueDatabase
)

db = IssueDatabase()

reviews = [

    {
        "issues": [
            {
                "issue_id":
                "ANTI_CHEAT_CHEATERS"
            }
        ]
    },

    {
        "issues": [
            {
                "issue_id":
                "ANTI_CHEAT_CHEATERS"
            }
        ]
    },

    {
        "issues": [
            {
                "issue_id":
                "CRASHES"
            }
        ]
    }
]

for review in reviews:

    db.add_review_issues(
        review["issues"]
    )

print(
    db.get_summary()
)
