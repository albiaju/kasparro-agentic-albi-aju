# agents/comparison_agent.py

from logic_blocks.comparison_block import compare_products
from templates.comparison_template import COMPARISON_PAGE_TEMPLATE
import copy

class ComparisonAgent:
    def __init__(self, product_a: dict):
        self.product_a = product_a
        self.product_b = self._create_fictional_product()

    def _create_fictional_product(self) -> dict:
        return {
            "product_name": "RadiantGlow Serum",
            "ingredients": ["Vitamin C", "Niacinamide"],
            "benefits": ["Skin Brightening", "Even tone"],
            "price": 799
        }

    def generate_comparison_page(self) -> dict:
        comparison_result = compare_products(self.product_a, self.product_b)

        page = copy.deepcopy(COMPARISON_PAGE_TEMPLATE)

        page["products"]["product_a"] = {
            "name": comparison_result["product_a_name"]
        }

        page["products"]["product_b"] = {
            "name": comparison_result["product_b_name"]
        }

        page["comparison"]["price"] = comparison_result["price_comparison"]
        page["comparison"]["ingredients"] = comparison_result["ingredient_comparison"]
        page["comparison"]["benefits"] = comparison_result["benefit_comparison"]

        return page
