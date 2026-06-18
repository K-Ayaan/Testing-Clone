from intelligence.issue_mapper import (
    IssueMapper
)

mapper = IssueMapper(
    "data/language_reviews.csv",
    "intelligence/issue_ontology.json"
)

df = mapper.process()

print(
    df["issues"]
    .value_counts()
    .head(20)
)

df.to_csv(
    "data/issues_reviews.csv",
    index=False
)