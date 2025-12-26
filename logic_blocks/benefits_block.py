# Benefits Logic Block
# Handles benefits-related logic
# logic_blocks/benefits_block.py

def generate_benefits_block(benefits: list) -> dict:
    """
    Transforms raw benefits into structured benefit content.
    """
    return {
        "primary_benefits": benefits,
        "summary": " and ".join(benefits)
    }
