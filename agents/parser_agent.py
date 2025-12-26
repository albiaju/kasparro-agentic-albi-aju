# Parser Agent
# Responsible for parsing and processing input data
# agents/parser_agent.py

class ParserAgent:
    def __init__(self, raw_data: dict):
        self.raw_data = raw_data

    def parse(self) -> dict:
        """
        Converts raw product input into a clean internal representation.
        """
        parsed_data = {
            "product_name": self.raw_data["name"],
            "concentration": self.raw_data["concentration"],
            "skin_type": self.raw_data["skin_type"],
            "ingredients": self.raw_data["key_ingredients"],
            "benefits": self.raw_data["benefits"],
            "usage": self.raw_data["how_to_use"],
            "side_effects": self.raw_data["side_effects"],
            "price": self.raw_data["price"]
        }
        return parsed_data
