# Kasparro AI Agentic Content Generation System

## Overview
A modular **agentic automation system** that converts structured product data into multiple **machine-readable content pages** using a multi-agent pipeline.

The project demonstrates **system design, agent orchestration, reusable logic blocks, and template-based generation**.

---

## Generated Outputs
- FAQ Page (`faq.json`)
- Product Description Page (`product_page.json`)
- Comparison Page with a fictional product (`comparison_page.json`)

All outputs are generated as clean JSON.

---

## Architecture (High Level)
Product Data
→ Parser Agent
→ Question Generation Agent (internal)
→ FAQ Agent
→ Content Agent
→ Comparison Agent
→ JSON Outputs

yaml
Copy code

---

## Key Design Principles
- Single-responsibility agents
- No global shared state
- Reusable content logic blocks
- Template-driven output structure
- Fully automated pipeline

---

## How to Run
```bash
python main.py
Generated files appear in the outputs/ folder.
