from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from extensions import db
from models import User, Product, Order, Payment

admin_bp = Blueprint("admin", __name__)


# ADMIN ACCESS CHECK
def get_admin_user():
    current_user_id = int(get_jwt_identity())
    user = db.session.get(User, current_user_id)

    if not user or user.role != "admin":
        return None

    return user


# ADMIN DASHBOARD STATISTICS
@admin_bp.route("/dashboard", methods=["GET"])
@jwt_required()
def get_dashboard_stats():

    admin = get_admin_user()

    if not admin:
        return jsonify({"message": "Admin access required"}), 403

    total_customers = User.query.filter_by(role="customer").count()
    total_products = Product.query.count()
    total_orders = Order.query.count()

    total_revenue = db.session.query(
        db.func.sum(Payment.amount)
    ).join(
        Order, Payment.order_id == Order.id
    ).filter(
        Payment.status == "success",
        Payment.payment_method != "test",
        Order.payment_status == "paid"
    ).scalar() or 0
    
    return jsonify({
        "status": "success",
        "dashboard": {
            "total_customers": total_customers,
            "total_products": total_products,
            "total_orders": total_orders,
            "total_revenue": float(total_revenue)
        }
    }), 200


# LOW STOCK ALERTS
@admin_bp.route("/low-stock", methods=["GET"])
@jwt_required()
def get_low_stock_products():

    admin = get_admin_user()

    if not admin:
        return jsonify({"message": "Admin access required"}), 403

    products = Product.query.filter(
        Product.stock_quantity <= 5
    ).all()

    products_list = []

    for product in products:
        products_list.append({
            "id": product.id,
            "name": product.name,
            "stock_quantity": product.stock_quantity,
            "sku": product.sku
        })

    return jsonify({
        "status": "success",
        "total_low_stock_products": len(products_list),
        "products": products_list
    }), 200


# RECENT ORDERS
@admin_bp.route("/recent-orders", methods=["GET"])
@jwt_required()
def get_recent_orders():

    admin = get_admin_user()

    if not admin:
        return jsonify({"message": "Admin access required"}), 403

    orders = Order.query.order_by(
        Order.created_at.desc()
    ).limit(10).all()

    orders_list = []

    for order in orders:
        orders_list.append({
            "id": order.id,
            "order_number": order.order_number,
            "customer_name": order.user.full_name,
            "customer_email": order.user.email,
            "total_amount": order.total_amount,
            "status": order.status,
            "payment_status": order.payment_status,
            "created_at": order.created_at.isoformat()
        })

    return jsonify({
        "status": "success",
        "total_recent_orders": len(orders_list),
        "orders": orders_list
    }), 200


# CUSTOMER MANAGEMENT
@admin_bp.route("/customers", methods=["GET"])
@jwt_required()
def get_all_customers():

    admin = get_admin_user()

    if not admin:
        return jsonify({"message": "Admin access required"}), 403

    customers = User.query.filter_by(
        role="customer"
    ).order_by(User.created_at.desc()).all()

    customers_list = []

    for customer in customers:
        customers_list.append({
            "id": customer.id,
            "full_name": customer.full_name,
            "email": customer.email,
            "phone": customer.phone,
            "is_verified": customer.is_verified,
            "created_at": customer.created_at.isoformat()
        })

    return jsonify({
        "status": "success",
        "total_customers": len(customers_list),
        "customers": customers_list
    }), 200


# VIEW INDIVIDUAL CUSTOMER
@admin_bp.route("/customers/<int:customer_id>", methods=["GET"])
@jwt_required()
def get_customer_details(customer_id):

    admin = get_admin_user()

    if not admin:
        return jsonify({"message": "Admin access required"}), 403

    customer = User.query.filter_by(
        id=customer_id,
        role="customer"
    ).first()

    if not customer:
        return jsonify({"message": "Customer not found"}), 404

    return jsonify({
        "status": "success",
        "customer": {
            "id": customer.id,
            "full_name": customer.full_name,
            "email": customer.email,
            "phone": customer.phone,
            "is_verified": customer.is_verified,
            "created_at": customer.created_at.isoformat()
        }
    }), 200

# VIEW PRODUCT INVENTORY
@admin_bp.route("/inventory", methods=["GET"])
@jwt_required()
def get_inventory():

    admin = get_admin_user()

    if not admin:
        return jsonify({"message": "Admin access required"}), 403

    products = Product.query.order_by(Product.id.asc()).all()

    inventory = []

    for product in products:
        inventory.append({
            "id": product.id,
            "name": product.name,
            "sku": product.sku,
            "category": product.category.name if product.category else "Uncategorized",
            "price": product.price,
            "stock_quantity": product.stock_quantity
        })

    return jsonify({
        "status": "success",
        "inventory": inventory
    }), 200

# UPDATE PRODUCT STOCK
@admin_bp.route("/inventory/<int:product_id>", methods=["PUT"])
@jwt_required()
def update_product_stock(product_id):

    admin = get_admin_user()

    if not admin:
        return jsonify({"message": "Admin access required"}), 403

    product = db.session.get(Product, product_id)

    if not product:
        return jsonify({"message": "Product not found"}), 404

    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({
            "message": "Request body must be a JSON object"
        }), 400

    if "stock_quantity" not in data:
        return jsonify({"message": "Stock quantity is required"}), 400

    stock_quantity = data["stock_quantity"]

    if not isinstance(stock_quantity, int) or isinstance(stock_quantity, bool):
        return jsonify({"message": "Stock quantity must be a whole number"}), 400

    if stock_quantity < 0:
        return jsonify({"message": "Stock quantity cannot be negative"}), 400

    product.stock_quantity = stock_quantity
    db.session.commit()

    return jsonify({
        "status": "success",
        "message": "Product stock updated successfully",
        "product": {
            "id": product.id,
            "name": product.name,
            "stock_quantity": product.stock_quantity
        }
    }), 200


# ADMIN VIEW ALL ORDERS
@admin_bp.route("/orders", methods=["GET"])
@jwt_required()
def get_all_orders():

    admin = get_admin_user()

    if not admin:
        return jsonify({"message": "Admin access required"}), 403

    orders = Order.query.order_by(
        Order.created_at.desc()
    ).all()

    orders_list = []

    for order in orders:
        orders_list.append({
            "id": order.id,
            "order_number": order.order_number,
            "customer_name": order.user.full_name,
            "customer_email": order.user.email,
            "total_amount": order.total_amount,
            "shipping_address": order.shipping_address,
            "status": order.status,
            "payment_status": order.payment_status,
            "created_at": order.created_at.isoformat()
        })

    return jsonify({
        "status": "success",
        "total_orders": len(orders_list),
        "orders": orders_list
    }), 200


# ADMIN VIEW INDIVIDUAL ORDER
@admin_bp.route("/orders/<int:order_id>", methods=["GET"])
@jwt_required()
def get_admin_order_details(order_id):

    admin = get_admin_user()

    if not admin:
        return jsonify({"message": "Admin access required"}), 403

    order = db.session.get(Order, order_id)

    if not order:
        return jsonify({"message": "Order not found"}), 404

    return jsonify({
        "status": "success",
        "order": {
            "id": order.id,
            "order_number": order.order_number,
            "customer_name": order.user.full_name,
            "customer_email": order.user.email,
            "total_amount": order.total_amount,
            "shipping_address": order.shipping_address,
            "status": order.status,
            "payment_status": order.payment_status,
            "created_at": order.created_at.isoformat(),
            "items": [
                {
                    "product_id": item.product_id,
                    "product_name": item.product.name,
                    "quantity": item.quantity,
                    "price": item.price_at_purchase
                }
                for item in order.items
            ]
        }
    }), 200


# ADMIN UPDATE ORDER STATUS
@admin_bp.route("/orders/<int:order_id>/status", methods=["PUT"])
@jwt_required()
def update_order_status(order_id):

    admin = get_admin_user()

    if not admin:
        return jsonify({"message": "Admin access required"}), 403

    order = db.session.get(Order, order_id)

    if not order:
        return jsonify({"message": "Order not found"}), 404

    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({
            "message": "Request body must be a JSON object"
        }), 400

        new_status = data.get("status")

    if not isinstance(new_status, str):
        return jsonify({"message": "A valid order status is required"}), 400

    allowed_transitions = {
        "pending": ["processing", "cancelled"],
        "processing": ["shipped", "cancelled"],
        "shipped": ["delivered"],
        "delivered": [],
        "cancelled": []
    }

    if new_status not in allowed_transitions.get(order.status, []):
        return jsonify({
            "message": "Invalid order status transition",
            "current_status": order.status,
            "allowed_next_statuses": allowed_transitions.get(order.status, [])
        }), 400

    if new_status == "cancelled":

        if order.payment_status == "paid":
            return jsonify({
                "message": "Paid orders require a refund process before cancellation"
            }), 400

        for item in order.items:
            product = db.session.get(Product, item.product_id)

            if product:
                product.stock_quantity += item.quantity

    order.status = new_status
    db.session.commit()

    return jsonify({
        "status": "success",
        "message": "Order status updated successfully",
        "order": {
            "id": order.id,
            "order_number": order.order_number,
            "status": order.status
        }
    }), 200