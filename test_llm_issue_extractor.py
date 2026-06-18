from intelligence.llm_issue_extractor import (
    LLMIssueExtractor
)



review = """
VAC cannot verify game session.
Too many cheaters.
Matchmaking is terrible.
"""

extractor = (
    LLMIssueExtractor()
)

import time

start = time.time()

print(
    extractor.extract("Ghost AI keeps getting stuck in doors and objects float in the air")
)

print(
    time.time() - start
)

result = (
    extractor.extract(review)
)

print(result)