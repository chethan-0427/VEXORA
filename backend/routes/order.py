from flask import Blueprint, request, jsonify
from extensions import db
from models import Order, OrderItem, Cart, CartItem, Product
from flask_jwt_extended import jwt_required, get_jwt_identity
import uuid

order_bp = Blueprint("order", __name__)


# PLACE ORDER
@order_bp.route("/", methods=["POST"])
@jwt_required()
def place_order():
    current_user_id = int(get_jwt_identity())
    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({"message": "Invalid request"}), 400

    shipping_address = str(
        data.get("shipping_address") or ""
    ).strip()

    if not shipping_address:
        return jsonify({
            "message": "Shipping address is required"
        }), 400

    order_items_data = []
    cart = None

    # BUY NOW: purchase only the selected product
    if data.get("product_id") is not None:
        try:
            product_id = int(data.get("product_id"))
            quantity = int(data.get("quantity", 1))
        except (ValueError, TypeError):
            return jsonify({
                "message": "Invalid product or quantity"
            }), 400

        if quantity < 1:
            return jsonify({
                "message": "Quantity must be at least 1"
            }), 400

        product = db.session.get(Product, product_id)

        if not product or not product.is_active:
            return jsonify({
                "message": "Product is unavailable"
            }), 400

        if product.stock_quantity < quantity:
            return jsonify({
                "message": f"Insufficient stock for {product.name}"
            }), 400

        order_items_data.append({
            "product": product,
            "quantity": quantity,
            "price": product.price
        })

    # CART CHECKOUT: purchase all cart items
    else:
        cart = Cart.query.filter_by(
            user_id=current_user_id
        ).first()

        if not cart or not cart.items:
            return jsonify({
                "message": "Your cart is empty"
            }), 400

        for cart_item in cart.items:
            product = db.session.get(
                Product, cart_item.product_id
            )

            if not product or not product.is_active:
                return jsonify({
                    "message": "A product in your cart is unavailable"
                }), 400

            if (
                cart_item.quantity <= 0
                or product.stock_quantity < cart_item.quantity
            ):
                return jsonify({
                    "message": f"Insufficient stock for {product.name}"
                }), 400

            order_items_data.append({
                "product": product,
                "quantity": cart_item.quantity,
                "price": product.price
            })

    total_amount = sum(
        item["price"] * item["quantity"]
        for item in order_items_data
    )

    new_order = Order()
    new_order.order_number = (
        "VEX-" + uuid.uuid4().hex[:10].upper()
    )
    new_order.user_id = current_user_id
    new_order.total_amount = total_amount
    new_order.shipping_address = shipping_address
    new_order.status = "pending"
    new_order.payment_status = "pending"

    db.session.add(new_order)
    db.session.flush()

    for item in order_items_data:
        order_item = OrderItem()
        order_item.order_id = new_order.id
        order_item.product_id = item["product"].id
        order_item.quantity = item["quantity"]
        order_item.price_at_purchase = item["price"]

        item["product"].stock_quantity -= item["quantity"]

        db.session.add(order_item)

    # Clear cart only for Cart Checkout
    if cart:
        CartItem.query.filter_by(
            cart_id=cart.id
        ).delete()

    db.session.commit()

    return jsonify({
        "status": "success",
        "message": "Order placed successfully!",
        "order": {
            "id": new_order.id,
            "order_number": new_order.order_number,
            "total_amount": new_order.total_amount,
            "status": new_order.status,
            "payment_status": new_order.payment_status
        }
    }), 201


# VIEW ORDER DETAILS
@order_bp.route("/<int:order_id>", methods=["GET"])
@jwt_required()
def get_order_details(order_id):
    current_user_id = int(get_jwt_identity())

    order = Order.query.filter_by(
        id=order_id,
        user_id=current_user_id
    ).first()

    if not order:
        return jsonify({
            "message": "Order not found"
        }), 404

    return jsonify({
        "status": "success",
        "order": {
            "id": order.id,
            "order_number": order.order_number,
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


# CANCEL ORDER
@order_bp.route("/<int:order_id>/cancel", methods=["PUT"])
@jwt_required()
def cancel_order(order_id):
    current_user_id = int(get_jwt_identity())

    order = Order.query.filter_by(
        id=order_id,
        user_id=current_user_id
    ).first()

    if not order:
        return jsonify({
            "message": "Order not found"
        }), 404

    if order.status != "pending":
        return jsonify({
            "message": "Only pending orders can be cancelled"
        }), 400

    if order.payment_status == "paid":
        return jsonify({
            "message": "This order has already been paid. Please contact support for a refund."
        }), 400

    # Restore product stock
    for item in order.items:
        product = db.session.get(Product, item.product_id)

        if product:
            product.stock_quantity += item.quantity

    order.status = "cancelled"

    db.session.commit()

    return jsonify({
        "status": "success",
        "message": "Order cancelled successfully",
        "order": {
            "id": order.id,
            "order_number": order.order_number,
            "status": order.status
        }
    }), 200


# CUSTOMER ORDER HISTORY
@order_bp.route("/", methods=["GET"])
@jwt_required()
def get_my_orders():
    current_user_id = int(get_jwt_identity())

    orders = Order.query.filter_by(
        user_id=current_user_id
    ).order_by(Order.created_at.desc()).all()

    return jsonify({
        "status": "success",
        "orders": [
            {
                "id": order.id,
                "order_number": order.order_number,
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
            for order in orders
        ]
    }), 200    
