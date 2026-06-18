from intelligence.report_generator import (
    ReportGenerator
)

generator = (
    ReportGenerator()
)

sample_db = {

    "ANTI_CHEAT_CHEATERS": {

        "count": 50,

        "impact_score": 97581,

        "helpful_count": 26930
    },

    "CRASHES": {

        "count": 10,

        "impact_score": 5000,

        "helpful_count": 800
    }
}

report = (
    generator.generate(
        sample_db
    )
)

for row in report:

    print(row)