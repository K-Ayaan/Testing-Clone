from intelligence.hybrid_extractor import (
    HybridExtractor
)

extractor = (
    HybridExtractor()
)

review = """
Too many cheaters.
VAC not working.
"""

print(
    extractor.extract(
        review
    )
)