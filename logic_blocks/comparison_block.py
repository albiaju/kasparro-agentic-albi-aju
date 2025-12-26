# Comparison Logic Block
# Handles comparison-related logic
# logic_blocks/comparison_block.py

def compare_products(product_a: dict, product_b: dict) -> dict:
    """
    Compares two products and returns structured differences.
    """
    return {
        "product_a_name": product_a["product_name"],
        "product_b_name": product_b["product_name"],
        "price_comparison": {
            product_a["product_name"]: product_a["price"],
            product_b["product_name"]: product_b["price"]
        },
        "ingredient_comparison": {
            product_a["product_name"]: product_a["ingredients"],
            product_b["product_name"]: product_b["ingredients"]
        },
        "benefit_comparison": {
            product_a["product_name"]: product_a["benefits"],
            product_b["product_name"]: product_b["benefits"]
        }
    }
