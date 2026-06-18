import pandas as pd
from collections import Counter
import re

STOP_WORDS = {

    "game",
    "product",
    "free",
    "received",
    "play",
    "playing",
    "hours",
    "good",
    "this",
    "that",
    "very",
    "with",
    "have",
    "will",
    "from",
    "only",
    "just",
    "here",
    "like",
    "could",
    "would"
}

df = pd.read_csv(
    "data/unknown_reviews.csv"
)

words = []

for text in df["review_text"]:

    tokens = re.findall(
        r"\b[a-zA-Z]{4,}\b",
        str(text).lower()
    )

    for token in tokens:

        if token not in STOP_WORDS:

            words.append(token)

counter = Counter(words)

print("\nTOP UNKNOWN TERMS\n")
print("=" * 50)

for word, count in counter.most_common(100):

    print(
        f"{word}: {count}"
    )