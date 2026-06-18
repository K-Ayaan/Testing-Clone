from intelligence.rule_based_extractor import (
    RuleBasedExtractor
)

extractor = (
    RuleBasedExtractor()
)

tests = [

    "Too many cheaters in every match",

    "VAC cannot verify game session",

    "Russian teammates every game",

    "Subtick ruined the game",

    "FPS drops after update",

    "Game crashes constantly",

    "Too many bugs",

    "Cases are gambling",

    "I love this game"
]

for review in tests:

    print("\n")
    print(review)

    print(
        extractor.extract(
            review
        )
    )