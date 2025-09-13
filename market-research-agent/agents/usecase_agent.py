class UseCaseAgent:
    def __init__(self, company_facts, trends):
        self.company_facts = company_facts
        self.trends = trends

    def run(self):
        usecases = [
            {
                "title": "AI-powered demand forecasting",
                "value": "Optimize inventory & reduce stockouts",
                "feasibility": "High",
                "data_needs": "Historical sales, product metadata"
            },
            {
                "title": "GenAI-based customer support",
                "value": "24/7 support with reduced costs",
                "feasibility": "Medium",
                "data_needs": "Customer queries, FAQs"
            }
        ]

        with open("outputs/usecases.md", "w") as f:
            for u in usecases:
                f.write(f"### {u['title']}\n")
                f.write(f"- Business Value: {u['value']}\n")
                f.write(f"- Feasibility: {u['feasibility']}\n")
                f.write(f"- Data Needs: {u['data_needs']}\n\n")
        return usecases
