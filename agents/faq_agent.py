 # agents/faq_agent.py

class FAQAgent:
    def __init__(self, product_data: dict):
        self.product_data = product_data

    def generate_faq_page(self) -> dict:
        return {
            "page_type": "FAQ",
            "items": [
                {
                    "question": "What skin types is this product suitable for?",
                    "answer": ", ".join(self.product_data["skin_type"])
                },
                {
                    "question": "What are the key ingredients?",
                    "answer": ", ".join(self.product_data["ingredients"])
                },
                {
                    "question": "How should the product be used?",
                    "answer": self.product_data["usage"]
                },
                {
                    "question": "Does it have side effects?",
                    "answer": self.product_data["side_effects"]
                },
                {
                    "question": "What is the price of the product?",
                    "answer": f"₹{self.product_data['price']}"
                }
            ]
        }
