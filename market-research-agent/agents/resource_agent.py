class ResourceAgent:
    def __init__(self, usecases):
        self.usecases = usecases

    def run(self):
        resources = {
            "AI-powered demand forecasting": [
                "https://www.kaggle.com/datasets/timoboz/retail-transactional-dataset",
                "https://github.com/rob-med/TimeSeriesForecasting"
            ],
            "GenAI-based customer support": [
                "https://huggingface.co/datasets/customer_support_tickets",
                "https://github.com/microsoft/DialoGPT"
            ]
        }

        with open("outputs/resources.md", "w") as f:
            for usecase, links in resources.items():
                f.write(f"## {usecase}\n")
                for link in links:
                    f.write(f"- [{link}]({link})\n")
                f.write("\n")
        return resources
