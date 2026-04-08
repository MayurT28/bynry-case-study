from flask import jsonify
from datetime import datetime, timedelta
from sqlalchemy import func


@app.route("/api/companies/<int:company_id>/alerts/low-stock", methods=["GET"])
def get_low_stock_alerts(company_id):
    """
    Returns low-stock alerts for a company across all warehouses.

    Business rules applied:
    - threshold depends on product type
    - only products with recent sales activity included
    - handles multiple warehouses
    - includes supplier info
    """

    alerts = []

    # Check if company exists
    company = Company.query.get(company_id)
    if not company:
        return jsonify({"error": "Company not found"}), 404

    # Define recent sales window
    recent_window = datetime.utcnow() - timedelta(days=30)

    # Query inventory joined with related tables
    results = (
        db.session.query(
            Product.id,
            Product.name,
            Product.sku,
            Warehouse.id,
            Warehouse.name,
            Inventory.quantity,
            ProductThreshold.threshold,
            Supplier.id,
            Supplier.name,
            Supplier.contact_email
        )
        .join(Inventory, Inventory.product_id == Product.id)
        .join(Warehouse, Warehouse.id == Inventory.warehouse_id)
        .join(ProductThreshold, ProductThreshold.product_type == Product.product_type)
        .outerjoin(SupplierProduct, SupplierProduct.product_id == Product.id)
        .outerjoin(Supplier, Supplier.id == SupplierProduct.supplier_id)
        .filter(Product.company_id == company_id)
        .all()
    )

    for row in results:

        product_id = row[0]
        warehouse_id = row[3]
        current_stock = row[5]
        threshold = row[6]

        # Check recent sales activity
        recent_sales = (
            db.session.query(func.sum(Sales.quantity))
            .filter(
                Sales.product_id == product_id,
                Sales.sale_date >= recent_window
            )
            .scalar()
        )

        if not recent_sales:
            continue

        # Skip if stock level is healthy
        if current_stock >= threshold:
            continue

        # Calculate average daily sales
        avg_daily_sales = recent_sales / 30

        if avg_daily_sales == 0:
            days_until_stockout = None
        else:
            days_until_stockout = round(current_stock / avg_daily_sales)

        alerts.append({
            "product_id": product_id,
            "product_name": row[1],
            "sku": row[2],
            "warehouse_id": warehouse_id,
            "warehouse_name": row[4],
            "current_stock": current_stock,
            "threshold": threshold,
            "days_until_stockout": days_until_stockout,
            "supplier": {
                "id": row[7],
                "name": row[8],
                "contact_email": row[9]
            } if row[7] else None
        })

    return jsonify({
        "alerts": alerts,
        "total_alerts": len(alerts)
    }), 200