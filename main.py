# Kasparro AI Agentic Content Generation System
# Main entry point for the application
# main.py

from data.product_data import PRODUCT_DATA
from agents.orchestration_agent import OrchestrationAgent

if __name__ == "__main__":
    system = OrchestrationAgent(PRODUCT_DATA)
    system.run()
