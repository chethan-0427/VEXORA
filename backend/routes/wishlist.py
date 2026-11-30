from flask import Blueprint, jsonify
from extensions import db
from models import Wishlist, Product
from flask_jwt_extended import jwt_required, get_jwt_identity

wishlist_bp = Blueprint("wishlist", __name__)


# ADD PRODUCT TO WISHLIST
@wishlist_bp.route("/<int:product_id>", methods=["POST"])
@jwt_required()
def add_to_wishlist(product_id):

    current_user_id = int(get_jwt_identity())

    product = db.session.get(Product, product_id)

    if not product or not product.is_active:
        return jsonify({
            "message": "Product not found"
        }), 404

    existing_item = Wishlist.query.filter_by(
        user_id=current_user_id,
        product_id=product_id
    ).first()

    if existing_item:
        return jsonify({
            "message": "Product already in wishlist"
        }), 409

    wishlist_item = Wishlist()
    wishlist_item.user_id = current_user_id
    wishlist_item.product_id = product_id

    db.session.add(wishlist_item)
    db.session.commit()

    return jsonify({
        "status": "success",
        "message": "Product added to wishlist successfully!",
        "product_id": product_id,
        "product_name": product.name
    }), 201


# VIEW WISHLIST
@wishlist_bp.route("/", methods=["GET"])
@jwt_required()
def get_wishlist():

    current_user_id = int(get_jwt_identity())

    wishlist_items = Wishlist.query.filter_by(
        user_id=current_user_id
    ).all()

    wishlist = []

    for item in wishlist_items:

        product = item.product

        wishlist.append({
            "product_id": product.id,
            "product_name": product.name,
            "description": product.description,
            "price": product.price,
            "image_url": product.image_url,
            "stock_quantity": product.stock_quantity
        })

    return jsonify({
        "status": "success",
        "wishlist": wishlist,
        "total_items": len(wishlist)
    }), 200


# REMOVE PRODUCT FROM WISHLIST
@wishlist_bp.route("/<int:product_id>", methods=["DELETE"])
@jwt_required()
def remove_from_wishlist(product_id):

    current_user_id = int(get_jwt_identity())

    wishlist_item = Wishlist.query.filter_by(
        user_id=current_user_id,
        product_id=product_id
    ).first()

    if not wishlist_item:
        return jsonify({
            "message": "Product not found in wishlist"
        }), 404

    db.session.delete(wishlist_item)
    db.session.commit()

    return jsonify({
        "status": "success",
        "message": "Product removed from wishlist successfully!"
    }), 200