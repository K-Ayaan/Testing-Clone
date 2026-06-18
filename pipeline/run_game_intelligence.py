from pipeline.run_full_analysis import (
    run_analysis
)


class GameIntelligencePipeline:

    def __init__(self):

        print(
            "\nGame Intelligence System"
        )

    def collect(self):

        print(
            "\n[1/4] Collection Stage"
        )

        print(
            "Using existing dataset..."
        )

    def preprocess(self):

        print(
            "\n[2/4] Preprocessing Stage"
        )

        print(
            "Dataset already processed."
        )

    def analyze(self):

        print(
            "\n[3/4] Analysis Stage"
        )

        run_analysis()

    def generate_reports(self):

        print(
            "\n[4/4] Reports Generated"
        )

        print(
            "Developer Report"
        )

        print(
            "Evidence Report"
        )

        print(
            "CSV Export"
        )

    def run(self):

        self.collect()

        self.preprocess()

        self.analyze()

        self.generate_reports()


if __name__ == "__main__":

    pipeline = (
        GameIntelligencePipeline()
    )

    pipeline.run()