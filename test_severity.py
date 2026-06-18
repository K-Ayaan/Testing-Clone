from intelligence.severity_engine import (
    SeverityEngine
)

engine = SeverityEngine()

issue = {

    "count": 50,

    "impact_score": 97581,

    "helpful_count": 26930
}

print(

    engine.calculate(
        issue
    )

)