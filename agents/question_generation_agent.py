# Question Generation Agent
# Responsible for generating questions for content
# agents/question_generation_agent.py

class QuestionGenerationAgent:
    def __init__(self, product_data: dict):
        self.product_data = product_data

    def generate_questions(self) -> dict:
        return {
            "Informational": [
                f"What is {self.product_data['product_name']}?",
                "What type of product is this?",
                "What are the key ingredients?",
                "What benefits does this product provide?"
            ],
            "Usage": [
                "How should the serum be applied?",
                "When should it be used?",
                "How many drops are recommended per use?"
            ],
            "Safety": [
                "Does it cause side effects?",
                "Is it suitable for sensitive skin?",
                "Is a patch test recommended?"
            ],
            "Purchase": [
                "What is the price of the product?",
                "Is it worth the cost?",
                "What value does it offer at this price?"
            ],
            "Comparison": [
                "How does it compare with other vitamin C serums?",
                "Is it better than similar products?",
                "How does the price compare with competitors?"
            ]
        }
