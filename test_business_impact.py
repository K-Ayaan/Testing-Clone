from intelligence.business_impact_engine import (
    BusinessImpactEngine
)

engine = (
    BusinessImpactEngine()
)

issue = {

    "count": 105,

    "impact_score": 176872,

    "helpful_count": 52797,

    "top_player_segment":
    "Veteran"
}

print(
    engine.calculate(
        issue
    )
)