from flask import Blueprint, request, jsonify
from extensions import db
from models import Cart, CartItem, Product
from flask_jwt_extended import jwt_required, get_jwt_identity

cart_bp = Blueprint("cart", __name__)


def parse_integer(value):
    if isinstance(value, bool):
        return None

    if isinstance(value, int):
        return value

    if isinstance(value, str):
        try:
            return int(value.strip())
        except ValueError:
            return None

    return None


# ADD PRODUCT TO CART
@cart_bp.route("/items", methods=["POST"])
@jwt_required()
def add_to_cart():

    current_user_id = int(get_jwt_identity())
    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({"message": "Invalid request"}), 400

    product_id = parse_integer(data.get("product_id"))
    quantity = parse_integer(data.get("quantity", 1))

    if product_id is None or quantity is None:
        return jsonify({"message": "Invalid product ID or quantity"}), 400

    if product_id <= 0 or quantity <= 0:
        return jsonify({"message": "Product ID and quantity must be positive"}), 400

    product = db.session.get(Product, product_id)

    if not product or not product.is_active:
        return jsonify({"message": "Product not found"}), 404

    if quantity > product.stock_quantity:
        return jsonify({"message": "Insufficient stock"}), 400

    cart = Cart.query.filter_by(user_id=current_user_id).first()

    if not cart:
        cart = Cart()
        cart.user_id = current_user_id
        db.session.add(cart)
        db.session.flush()

    cart_item = CartItem.query.filter_by(
        cart_id=cart.id,
        product_id=product_id
    ).first()

    if cart_item:
        new_quantity = cart_item.quantity + quantity

        if new_quantity > product.stock_quantity:
            return jsonify({"message": "Insufficient stock"}), 400

        cart_item.quantity = new_quantity

    else:
        cart_item = CartItem()
        cart_item.cart_id = cart.id
        cart_item.product_id = product_id
        cart_item.quantity = quantity
        db.session.add(cart_item)

    db.session.commit()

    return jsonify({
        "status": "success",
        "message": "Product added to cart successfully!",
        "cart_item": {
            "product_id": product.id,
            "product_name": product.name,
            "quantity": cart_item.quantity,
            "price": product.price
        }
    }), 201


# VIEW CART
@cart_bp.route("/", methods=["GET"])
@jwt_required()
def get_cart():

    current_user_id = int(get_jwt_identity())

    cart = Cart.query.filter_by(user_id=current_user_id).first()

    if not cart:
        return jsonify({
            "status": "success",
            "items": [],
            "total_amount": 0
        }), 200

    cart_items = []
    total_amount = 0

    for item in cart.items:
        product = item.product

        if not product or not product.is_active:
            continue

        item_total = product.price * item.quantity
        total_amount += item_total

        cart_items.append({
            "product_id": product.id,
            "product_name": product.name,
            "image_url": product.image_url,
            "price": product.price,
            "quantity": item.quantity,
            "stock_quantity": product.stock_quantity,
            "item_total": item_total
        })

    return jsonify({
        "status": "success",
        "items": cart_items,
        "total_amount": total_amount
    }), 200


# UPDATE CART ITEM QUANTITY
@cart_bp.route("/items/<int:product_id>", methods=["PUT"])
@jwt_required()
def update_cart_item(product_id):

    current_user_id = int(get_jwt_identity())
    data = request.get_json()

    if not isinstance(data, dict) or "quantity" not in data:
        return jsonify({"message": "Quantity is required"}), 400

    quantity = parse_integer(data["quantity"])

    if quantity is None or quantity <= 0:
        return jsonify({"message": "Invalid quantity"}), 400

    cart = Cart.query.filter_by(user_id=current_user_id).first()

    if not cart:
        return jsonify({"message": "Cart not found"}), 404

    cart_item = CartItem.query.filter_by(
        cart_id=cart.id,
        product_id=product_id
    ).first()

    if not cart_item:
        return jsonify({"message": "Cart item not found"}), 404

    product = db.session.get(Product, product_id)

    if not product or not product.is_active:
        return jsonify({"message": "Product not available"}), 404

    if quantity > product.stock_quantity:
        return jsonify({"message": "Insufficient stock"}), 400

    cart_item.quantity = quantity
    db.session.commit()

    return jsonify({
        "status": "success",
        "message": "Cart quantity updated successfully!",
        "product_id": product_id,
        "quantity": cart_item.quantity
    }), 200


# REMOVE ITEM FROM CART
@cart_bp.route("/items/<int:product_id>", methods=["DELETE"])
@jwt_required()
def remove_cart_item(product_id):

    current_user_id = int(get_jwt_identity())

    cart = Cart.query.filter_by(user_id=current_user_id).first()

    if not cart:
        return jsonify({"message": "Cart not found"}), 404

    cart_item = CartItem.query.filter_by(
        cart_id=cart.id,
        product_id=product_id
    ).first()

    if not cart_item:
        return jsonify({"message": "Cart item not found"}), 404

    db.session.delete(cart_item)
    db.session.commit()

    return jsonify({
        "status": "success",
        "message": "Product removed from cart successfully!"
    }), 200


# CLEAR ENTIRE CART
@cart_bp.route("/clear", methods=["DELETE"])
@jwt_required()
def clear_cart():

    current_user_id = int(get_jwt_identity())

    cart = Cart.query.filter_by(user_id=current_user_id).first()

    if not cart:
        return jsonify({"message": "Cart not found"}), 404

    CartItem.query.filter_by(cart_id=cart.id).delete()
    db.session.commit()

    return jsonify({
        "status": "success",
        "message": "Cart cleared successfully!"
    }), 200