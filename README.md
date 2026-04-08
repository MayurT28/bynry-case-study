# Bynry Backend Engineering Case Study

This repository contains my solution for the Backend Engineering Intern case study.

## Part 1: Code Review & Debugging

Reviewed an existing product creation endpoint and identified issues affecting validation, transaction safety, SKU uniqueness, and production stability.

Implemented a corrected version with proper error handling and database consistency guarantees.

File:
app/create_product_fixed.py

Documentation:
docs/part1_code_review.md

---

## Part 2: Database Schema Design

Designed a normalized schema supporting:

- multi-company warehouse systems
- multi-warehouse inventory tracking
- supplier relationships
- bundle products
- inventory history auditing

File:
docs/part2_database_design.md

---

## Part 3: Low Stock Alerts API

Implemented:

GET /api/companies/{company_id}/alerts/low-stock

Features:

- warehouse-level stock monitoring
- product-type threshold logic
- recent sales filtering
- supplier information for reordering
- stockout prediction

File:
app/low_stock_alerts.py

Documentation:
docs/part3_low_stock_api.md

## Tech Stack
- Python
- Flask
- SQLAlchemy