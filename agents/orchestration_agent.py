# agents/orchestration_agent.py

import json

from agents.parser_agent import ParserAgent
from agents.question_generation_agent import QuestionGenerationAgent
from agents.content_agent import ContentAgent
from agents.comparison_agent import ComparisonAgent
from agents.faq_agent import FAQAgent


class OrchestrationAgent:
    def __init__(self, raw_product_data: dict):
        self.raw_product_data = raw_product_data

    def run(self):
        # Step 1: Parse raw input
        parsed_data = ParserAgent(self.raw_product_data).parse()

        # Step 2: Generate internal questions (planning stage)
        _ = QuestionGenerationAgent(parsed_data).generate_questions()

        # Step 3: Generate FAQ page
        faq_page = FAQAgent(parsed_data).generate_faq_page()

        # Step 4: Generate product page
        product_page = ContentAgent(parsed_data).build_product_page()

        # Step 5: Generate comparison page
        comparison_page = ComparisonAgent(parsed_data).generate_comparison_page()

        # Step 6: Write outputs
        with open("outputs/faq.json", "w") as f:
            json.dump(faq_page, f, indent=4)

        with open("outputs/product_page.json", "w") as f:
            json.dump(product_page, f, indent=4)

        with open("outputs/comparison_page.json", "w") as f:
            json.dump(comparison_page, f, indent=4)
