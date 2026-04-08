# Database Schema Design

Based on the requirements, I designed the schema around five main entities:

1.companies
2.warehouses
3.products
4.inventory
5.suppliers
6.bundle relationships
7.inventory history tracking

## Companies

| Column     | Type      | Description                     |
|------------|-----------|---------------------------------|
| id (PK)    | INTEGER   | Unique company identifier       |
| name       | VARCHAR   | Company name                    |
| created_at | TIMESTAMP | Record creation timestamp       |

Each company can manage multiple warehouses and products.

---

## Warehouses

| Column        | Type      | Description                          |
|---------------|-----------|--------------------------------------|
| id (PK)       | INTEGER   | Unique warehouse identifier           |
| company_id FK | INTEGER   | References companies.id               |
| name          | VARCHAR   | Warehouse name                        |
| location      | VARCHAR   | Physical warehouse location           |
| created_at    | TIMESTAMP | Record creation timestamp             |

Relationship: One company → many warehouses

---

## Products

| Column        | Type      | Description                          |
|---------------|-----------|--------------------------------------|
| id (PK)       | INTEGER   | Unique product identifier             |
| company_id FK | INTEGER   | References companies.id               |
| name          | VARCHAR   | Product name                          |
| sku           | VARCHAR   | Unique stock keeping unit             |
| price         | DECIMAL   | Product price                         |
| is_bundle     | BOOLEAN   | Indicates bundle product              |
| created_at    | TIMESTAMP | Record creation timestamp             |

Constraint: SKU must be unique across the platform.

---

## Inventory

| Column           | Type      | Description                          |
|------------------|-----------|--------------------------------------|
| id (PK)          | INTEGER   | Unique inventory entry                |
| product_id FK    | INTEGER   | References products.id                |
| warehouse_id FK  | INTEGER   | References warehouses.id              |
| quantity         | INTEGER   | Current stock quantity                |
| updated_at       | TIMESTAMP | Last inventory update timestamp       |

Supports storing the same product across multiple warehouses.

---

## Inventory History

| Column            | Type      | Description                          |
|-------------------|-----------|--------------------------------------|
| id (PK)           | INTEGER   | Unique change record                  |
| product_id FK     | INTEGER   | References products.id                |
| warehouse_id FK   | INTEGER   | References warehouses.id              |
| change_type       | VARCHAR   | Type of stock update                  |
| quantity_changed  | INTEGER   | Change amount                         |
| previous_quantity | INTEGER   | Quantity before change                |
| new_quantity      | INTEGER   | Quantity after change                 |
| changed_at        | TIMESTAMP | Change timestamp                      |

Used for audit logs and stock movement tracking.

Example change types:

- stock_added
- stock_removed
- transfer
- manual_adjustment

---

## Suppliers

| Column        | Type      | Description                          |
|---------------|-----------|--------------------------------------|
| id (PK)       | INTEGER   | Unique supplier identifier            |
| name          | VARCHAR   | Supplier name                         |
| contact_email | VARCHAR   | Supplier contact email                |
| phone         | VARCHAR   | Supplier contact phone                |
| created_at    | TIMESTAMP | Record creation timestamp             |

Stores supplier details.

---

## Supplier Products

| Column         | Type    | Description                          |
|----------------|---------|--------------------------------------|
| id (PK)        | INTEGER | Unique mapping identifier             |
| supplier_id FK | INTEGER | References suppliers.id               |
| product_id FK  | INTEGER | References products.id                |
| cost_price     | DECIMAL | Supplier-specific product price       |
| lead_time_days | INTEGER | Delivery lead time                    |

Supports multiple suppliers per product.

---

## Product Bundles

| Column               | Type    | Description                          |
|----------------------|---------|--------------------------------------|
| id (PK)              | INTEGER | Unique bundle mapping identifier      |
| bundle_product_id FK | INTEGER | References products.id                |
| child_product_id FK  | INTEGER | References products.id                |
| quantity             | INTEGER | Quantity inside bundle                |

Supports bundle products made from multiple individual products.


## ERD

Companies
   |
   ├── Warehouses
   |        |
   |        └── Inventory ─── Products ─── Supplier_Products ─── Suppliers
   |                         |
   |                         └── Product_Bundles (self-reference)
   |
   └── Products
            |
            └── Inventory_History