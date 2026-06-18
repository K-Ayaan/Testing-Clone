from intelligence.game_health_score import (
    GameHealthScore
)

engine = (
    GameHealthScore()
)

sample = [

    {
        "issue_id":
        "ANTI_CHEAT_CHEATERS",

        "severity":
        "CRITICAL"
    },

    {
        "issue_id":
        "PERFORMANCE_FPS",

        "severity":
        "HIGH"
    }
]

print(
    engine.calculate(
        sample
    )
)