# Content Agent
# Responsible for generating content
# agents/content_agent.py

from logic_blocks.benefits_block import generate_benefits_block
from logic_blocks.usage_block import generate_usage_block
from logic_blocks.safety_block import generate_safety_block

class ContentAgent:
    def __init__(self, product_data: dict):
        self.product_data = product_data

    def build_product_page(self) -> dict:
        return {
            "product_name": self.product_data["product_name"],
            "concentration": self.product_data["concentration"],
            "skin_type": self.product_data["skin_type"],
            "ingredients": self.product_data["ingredients"],
            "benefits": generate_benefits_block(self.product_data["benefits"]),
            "usage": generate_usage_block(self.product_data["usage"]),
            "safety": generate_safety_block(self.product_data["side_effects"]),
            "price": self.product_data["price"]
        }
