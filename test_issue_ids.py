import pandas as pd
import json 

from intelligence.llm_issue_extractor import (
    LLMIssueExtractor
)
from intelligence.review_compressor import (
    ReviewCompressor
)

df = pd.read_csv(
    "data/language_reviews.csv"
)

extractor = LLMIssueExtractor()
compressor = ReviewCompressor()

positive_reviews = (
    df[df["is_positive"] == True]
    .sample(n=5, random_state=42)
)

negative_reviews = (
    df[df["is_positive"] == False]
    .sample(n=5, random_state=42)
)

sample_reviews = pd.concat(
    [
        positive_reviews,
        negative_reviews
    ]
)

for idx, row in sample_reviews.iterrows():

    print("\n" + "=" * 80)

    print(f"REVIEW {idx}")

    review_text = row["review_text"]

    print("\nORIGINAL:\n")
    print(review_text[:500])

    compressed = (
        compressor.compress(
            review_text
        )
    )

    print("\nCOMPRESSED:\n")
    print(compressed)

    result = extractor.extract(
        compressed
    )

    print("\nISSUES:\n")
    print(result)