from intelligence.trend_analyzer import (
    TrendAnalyzer
)

analyzer = (
    TrendAnalyzer()
)

result = (
    analyzer.compare_latest_runs()
)

print(result)