# Part 3: Low Stock Alerts API

## Endpoint

GET /api/companies/{company_id}/alerts/low-stock

This endpoint returns products that are below their stock threshold across company warehouses and require restocking attention.

---

## Assumptions Made

Since some implementation details were not specified, I made the following reasonable assumptions:

- Each product has a product_type that determines its stock threshold
- Threshold values are stored in a product_thresholds table
- Recent sales activity means at least one sale in the last 30 days
- A product can exist in multiple warehouses
- A product may have multiple suppliers, but the primary supplier is returned
- Days until stockout is calculated using average daily sales

---

## Logic Used

The endpoint:

1. Filters products belonging to the company
2. Checks inventory levels per warehouse
3. Matches stock against threshold per product type
4. Includes only products with recent sales activity
5. Attatches supplier details
6. Estimates days until stockout
7. Returns structured alert response

---

## Edge Cases Considered

Handled cases where:

- company does not exist
- no recent sales activity
- missing supplier information
- zero daily sales rate
- multiple warehouses per product
- missing threshold configuration

These cases return safe fallback values instead of breaking the API.

## Edge Cases Handled

- returns 404 if company does not exist
- skips products without recent sales
- skips products already above threshold
- handles missing supplier gracefully
- avoids divide-by-zero errors
- supports multiple warehouses per product