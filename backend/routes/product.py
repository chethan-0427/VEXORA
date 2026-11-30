import math

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from extensions import db
from models import Product, Category, User, ProductImage

product_bp = Blueprint("product", __name__)


def get_admin_user():
    current_user_id = int(get_jwt_identity())
    user = db.session.get(User, current_user_id)

    if not user or user.role != "admin":
        return None

    return user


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


def parse_price(value):
    if isinstance(value, bool):
        return None

    try:
        price = float(value)
    except (ValueError, TypeError):
        return None

    if not math.isfinite(price):
        return None

    return price


def product_to_dict(product):
    images = []

    if product.image_url:
        images.append(product.image_url)

    for product_image in product.images:
        if product_image.image_url not in images:
            images.append(product_image.image_url)

    return {
        "id": product.id,
        "name": product.name,
        "description": product.description,
        "price": product.price,
        "image_url": product.image_url,
        "images": images,
        "stock_quantity": product.stock_quantity,
        "sku": product.sku,
        "category_id": product.category_id
    }


# ADD PRODUCT
@product_bp.route("/", methods=["POST"])
@jwt_required()
def add_product():

    admin = get_admin_user()

    if not admin:
        return jsonify({"message": "Admin access required"}), 403

    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({"message": "Invalid request"}), 400

    name = data.get("name")
    description = data.get("description", "")
    image_url = data.get("image_url", "")
    sku = data.get("sku")
    price = parse_price(data.get("price"))
    stock_quantity = parse_integer(data.get("stock_quantity"))
    category_id = parse_integer(data.get("category_id"))

    if not isinstance(name, str) or not isinstance(description, str):
        return jsonify({"message": "Product name and description must be text"}), 400

    if not isinstance(image_url, str) or not isinstance(sku, str):
        return jsonify({"message": "Image URL and SKU must be text"}), 400

    name = name.strip()
    description = description.strip()
    image_url = image_url.strip()
    sku = sku.strip()

    if not name or not sku or price is None or stock_quantity is None or category_id is None:
        return jsonify({
            "message": "Name, price, stock quantity, SKU and category are required and must be valid"
        }), 400

    if price <= 0 or stock_quantity < 0 or category_id <= 0:
        return jsonify({
            "message": "Price must be positive, stock cannot be negative and category ID must be positive"
        }), 400

    category = db.session.get(Category, category_id)

    if not category:
        return jsonify({"message": "Category not found"}), 404

    existing_product = Product.query.filter_by(sku=sku).first()

    if existing_product:
        return jsonify({"message": "Product SKU already exists"}), 409

    new_product = Product()
    new_product.name = name
    new_product.description = description
    new_product.price = price
    new_product.image_url = image_url
    new_product.stock_quantity = stock_quantity
    new_product.sku = sku
    new_product.category_id = category_id

    db.session.add(new_product)
    db.session.commit()

    return jsonify({
        "status": "success",
        "message": "Product created successfully!",
        "product": product_to_dict(new_product)
    }), 201


# GET ALL PRODUCTS
@product_bp.route("/", methods=["GET"])
def get_products():

    products = Product.query.filter_by(is_active=True).all()

    product_list = [
        product_to_dict(product)
        for product in products
    ]

    return jsonify({
        "status": "success",
        "products": product_list
    }), 200


# GET SINGLE PRODUCT
@product_bp.route("/<int:product_id>", methods=["GET"])
def get_product(product_id):

    product = db.session.get(Product, product_id)

    if not product or not product.is_active:
        return jsonify({"message": "Product not found"}), 404

    return jsonify({
        "status": "success",
        "product": product_to_dict(product)
    }), 200


# ADD ADDITIONAL PRODUCT IMAGE
@product_bp.route("/<int:product_id>/images", methods=["POST"])
@jwt_required()
def add_product_image(product_id):

    admin = get_admin_user()

    if not admin:
        return jsonify({"message": "Admin access required"}), 403

    product = db.session.get(Product, product_id)

    if not product:
        return jsonify({"message": "Product not found"}), 404

    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({"message": "Invalid request"}), 400

    image_url = data.get("image_url")

    if not isinstance(image_url, str) or not image_url.strip():
        return jsonify({"message": "Image URL is required"}), 400

    image_url = image_url.strip()

    existing_image = ProductImage.query.filter_by(
        product_id=product_id,
        image_url=image_url
    ).first()

    if image_url == product.image_url or existing_image:
        return jsonify({"message": "Image already exists"}), 409

    new_image = ProductImage()
    new_image.product_id = product_id
    new_image.image_url = image_url

    db.session.add(new_image)
    db.session.commit()

    return jsonify({
        "status": "success",
        "message": "Product image added successfully!",
        "images": product_to_dict(product)["images"]
    }), 201


# UPDATE PRODUCT
@product_bp.route("/<int:product_id>", methods=["PUT"])
@jwt_required()
def update_product(product_id):

    admin = get_admin_user()

    if not admin:
        return jsonify({"message": "Admin access required"}), 403

    product = db.session.get(Product, product_id)

    if not product:
        return jsonify({"message": "Product not found"}), 404

    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({"message": "Invalid request"}), 400

    if not data:
        return jsonify({"message": "Provide product details to update"}), 400

    updates = {}

    if "name" in data:
        name = data["name"]

        if not isinstance(name, str) or not name.strip():
            return jsonify({"message": "Product name cannot be empty"}), 400

        updates["name"] = name.strip()

    if "description" in data:
        description = data["description"]

        if not isinstance(description, str):
            return jsonify({"message": "Description must be text"}), 400

        updates["description"] = description.strip()

    if "price" in data:
        price = parse_price(data["price"])

        if price is None or price <= 0:
            return jsonify({"message": "Price must be a valid positive number"}), 400

        updates["price"] = price

    if "image_url" in data:
        image_url = data["image_url"]

        if not isinstance(image_url, str):
            return jsonify({"message": "Image URL must be text"}), 400

        updates["image_url"] = image_url.strip()

    if "stock_quantity" in data:
        stock_quantity = parse_integer(data["stock_quantity"])

        if stock_quantity is None or stock_quantity < 0:
            return jsonify({"message": "Stock must be a non-negative whole number"}), 400

        updates["stock_quantity"] = stock_quantity

    if "sku" in data:
        sku = data["sku"]

        if not isinstance(sku, str) or not sku.strip():
            return jsonify({"message": "SKU cannot be empty"}), 400

        sku = sku.strip()

        existing_product = Product.query.filter(
            Product.sku == sku,
            Product.id != product_id
        ).first()

        if existing_product:
            return jsonify({"message": "SKU already exists"}), 409

        updates["sku"] = sku

    if "category_id" in data:
        category_id = parse_integer(data["category_id"])

        if category_id is None or category_id <= 0:
            return jsonify({"message": "Invalid category ID"}), 400

        category = db.session.get(Category, category_id)

        if not category:
            return jsonify({"message": "Category not found"}), 404

        updates["category_id"] = category_id

    for field, value in updates.items():
        setattr(product, field, value)

    db.session.commit()

    return jsonify({
        "status": "success",
        "message": "Product updated successfully!",
        "product": product_to_dict(product)
    }), 200


# SOFT DELETE PRODUCT
@product_bp.route("/<int:product_id>", methods=["DELETE"])
@jwt_required()
def delete_product(product_id):

    admin = get_admin_user()

    if not admin:
        return jsonify({"message": "Admin access required"}), 403

    product = db.session.get(Product, product_id)

    if not product:
        return jsonify({"message": "Product not found"}), 404

    product.is_active = False
    db.session.commit()

    return jsonify({
        "status": "success",
        "message": "Product deactivated successfully!"
    }), 200