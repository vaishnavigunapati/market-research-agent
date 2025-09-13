from agents.industry_agent import IndustryAgent
from agents.trends_agent import TrendsAgent
from agents.usecase_agent import UseCaseAgent
from agents.resource_agent import ResourceAgent
from agents.final_agent import FinalAgent

def main(company_name):
    facts = IndustryAgent(company_name).run()
    trends = TrendsAgent(facts).run()
    usecases = UseCaseAgent(facts, trends).run()
    resources = ResourceAgent(usecases).run()
    report = FinalAgent(facts, trends, usecases, resources).run()
    print("✅ Final Report generated at:", report)

if __name__ == "__main__":
    main("Walmart")
