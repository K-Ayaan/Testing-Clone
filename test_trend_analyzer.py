from intelligence.trend_analyzer import (
    TrendAnalyzer
)

analyzer = (
    TrendAnalyzer()
)

runs = (
    analyzer.load_health_scores()
)

for run in runs:

    print()

    print(
        run["run"]
    )

    print(
        run["scores"]
    )