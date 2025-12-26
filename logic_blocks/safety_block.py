# Safety Logic Block
# Handles safety-related logic
# logic_blocks/safety_block.py

def generate_safety_block(side_effects: str) -> dict:
    return {
        "possible_side_effects": side_effects,
        "precaution": "Patch test recommended for sensitive skin"
    }
