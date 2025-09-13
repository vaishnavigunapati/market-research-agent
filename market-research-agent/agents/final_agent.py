from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

class FinalAgent:
    def __init__(self, facts, trends, usecases, resources):
        self.facts = facts
        self.trends = trends
        self.usecases = usecases
        self.resources = resources

    def run(self):
        doc = SimpleDocTemplate("outputs/final_report.pdf")
        styles = getSampleStyleSheet()
        content = []

        content.append(Paragraph("Final AI/GenAI Proposal", styles["Title"]))
        content.append(Spacer(1, 20))

        # Company facts
        content.append(Paragraph("Industry Research", styles["Heading2"]))
        content.append(Paragraph(str(self.facts), styles["Normal"]))
        content.append(Spacer(1, 10))

        # Trends
        content.append(Paragraph("AI Trends", styles["Heading2"]))
        content.append(Paragraph(str(self.trends), styles["Normal"]))
        content.append(Spacer(1, 10))

        # Usecases
        content.append(Paragraph("Use Cases", styles["Heading2"]))
        for u in self.usecases:
            content.append(Paragraph(f"Title: {u['title']}", styles["Heading3"]))
            content.append(Paragraph(f"Value: {u['value']}", styles["Normal"]))
            content.append(Paragraph(f"Feasibility: {u['feasibility']}", styles["Normal"]))
            content.append(Spacer(1, 10))

        # Resources
        content.append(Paragraph("Resources", styles["Heading2"]))
        for k, v in self.resources.items():
            content.append(Paragraph(f"{k}:", styles["Heading3"]))
            for link in v:
                content.append(Paragraph(f"- {link}", styles["Normal"]))

        doc.build(content)
        return "outputs/final_report.pdf"
