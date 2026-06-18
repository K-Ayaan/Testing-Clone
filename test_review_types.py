import pandas as pd

from ontology.review_type_classifier import (
    ReviewTypeClassifier
)

classifier = (
    ReviewTypeClassifier()
)

df = pd.read_csv(
    "data/unknown_reviews.csv"
)

counts = {}

for _, row in df.iterrows():

    category = (
        classifier.classify(
            row["review_text"]
        )
    )

    counts[
        category
    ] = counts.get(
        category,
        0
    ) + 1

print(counts)