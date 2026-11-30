from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from extensions import db
from models import Category, Product, User

category_bp = Blueprint("category", __name__)


# ADMIN ACCESS CHECK
def get_admin_user():
    current_user_id = int(get_jwt_identity())
    user = db.session.get(User, current_user_id)

    if not user or user.role != "admin":
        return None

    return user


# ADD CATEGORY
@category_bp.route("/", methods=["POST"])
@jwt_required()
def add_category():

    admin = get_admin_user()

    if not admin:
        return jsonify({"message": "Admin access required"}), 403

    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({"message": "Invalid request"}), 400

    name = data.get("name", "")
    description = data.get("description", "")

    if not isinstance(name, str) or not isinstance(description, str):
        return jsonify({"message": "Category name and description must be text"}), 400

    name = name.strip()
    description = description.strip()

    if not name:
        return jsonify({"message": "Category name is required"}), 400

    existing_category = Category.query.filter_by(name=name).first()

    if existing_category:
        return jsonify({"message": "Category already exists"}), 409

    new_category = Category()
    new_category.name = name
    new_category.description = description

    db.session.add(new_category)
    db.session.commit()

    return jsonify({
        "status": "success",
        "message": "Category created successfully!",
        "category": {
            "id": new_category.id,
            "name": new_category.name,
            "description": new_category.description
        }
    }), 201


# GET ALL CATEGORIES
@category_bp.route("/", methods=["GET"])
def get_categories():

    categories = Category.query.all()

    category_list = [
        {
            "id": category.id,
            "name": category.name,
            "description": category.description
        }
        for category in categories
    ]

    return jsonify({
        "status": "success",
        "categories": category_list
    }), 200


# UPDATE CATEGORY
@category_bp.route("/<int:category_id>", methods=["PUT"])
@jwt_required()
def update_category(category_id):

    admin = get_admin_user()

    if not admin:
        return jsonify({"message": "Admin access required"}), 403

    category = db.session.get(Category, category_id)

    if not category:
        return jsonify({"message": "Category not found"}), 404

    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({"message": "Invalid request"}), 400

    if not data:
        return jsonify({"message": "Provide category details to update"}), 400

    if "name" in data:
        name = data["name"]

        if not isinstance(name, str) or not name.strip():
            return jsonify({"message": "Category name cannot be empty"}), 400

        name = name.strip()

        existing_category = Category.query.filter(
            Category.name == name,
            Category.id != category_id
        ).first()

        if existing_category:
            return jsonify({"message": "Category name already exists"}), 409

        category.name = name

    if "description" in data:
        description = data["description"]

        if not isinstance(description, str):
            return jsonify({"message": "Description must be text"}), 400

        category.description = description.strip()

    db.session.commit()

    return jsonify({
        "status": "success",
        "message": "Category updated successfully!",
        "category": {
            "id": category.id,
            "name": category.name,
            "description": category.description
        }
    }), 200


# DELETE CATEGORY
@category_bp.route("/<int:category_id>", methods=["DELETE"])
@jwt_required()
def delete_category(category_id):

    admin = get_admin_user()

    if not admin:
        return jsonify({"message": "Admin access required"}), 403

    category = db.session.get(Category, category_id)

    if not category:
        return jsonify({"message": "Category not found"}), 404

    existing_products = Product.query.filter_by(
        category_id=category_id
    ).first()

    if existing_products:
        return jsonify({
            "message": "Cannot delete category because products are linked to it"
        }), 409

    db.session.delete(category)
    db.session.commit()

    return jsonify({
        "status": "success",
        "message": "Category deleted successfully!"
    }), 200