from decimal import Decimal
from flask import request, jsonify
from sqlalchemy.exc import IntegrityError


@app.route('/api/products', methods=['POST'])
def create_product():
    """
    Improved version of create_product endpoint.

    Fixes applied:
    - input validation
    - SKU uniqueness enforcement
    - decimal-safe price handling
    - transaction safety
    - optional warehouse support
    - negative quantity prevention
    - rollback support
    """

    # FIX 1: Validate JSON input exists
    data = request.get_json()
    if not data:
        return jsonify({"error": "Invalid JSON payload"}), 400

    # FIX 2: Validate required fields
    required_fields = ["name", "sku", "price"]
    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"{field} is required"}), 400

    # FIX 3: Enforce SKU uniqueness
    existing_product = Product.query.filter_by(sku=data["sku"]).first()
    if existing_product:
        return jsonify({"error": "SKU already exists"}), 409

    try:
        # FIX 4: Use Decimal instead of float for price accuracy
        product = Product(
            name=data["name"],
            sku=data["sku"],
            price=Decimal(str(data["price"]))
        )

        db.session.add(product)

        # FIX 5: Flush session instead of committing early
        # ensures product.id is available while staying inside transaction
        db.session.flush()

        # FIX 6: Support optional warehouse inventory creation
        if "warehouse_id" in data and "initial_quantity" in data:

            # FIX 7: Prevent negative inventory values
            if data["initial_quantity"] < 0:
                return jsonify({"error": "Quantity cannot be negative"}), 400

            inventory = Inventory(
                product_id=product.id,
                warehouse_id=data["warehouse_id"],
                quantity=data["initial_quantity"]
            )

            db.session.add(inventory)

        # FIX 8: Single commit ensures atomic transaction safety
        db.session.commit()

        return jsonify({
            "message": "Product created successfully",
            "product_id": product.id
        }), 201

    # FIX 9: Handle DB integrity failures safely
    except IntegrityError:
        db.session.rollback()
        return jsonify({"error": "Database integrity error"}), 500

    # FIX 10: Catch unexpected runtime failures
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500