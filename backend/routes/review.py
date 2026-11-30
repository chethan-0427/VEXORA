from flask import Blueprint, jsonify, request
from extensions import db
from models import Review, Product
from flask_jwt_extended import jwt_required, get_jwt_identity
from sqlalchemy import func

review_bp = Blueprint("review", __name__)


# COMMENT VALIDATION
def validate_comment(comment):
    if not isinstance(comment, str):
        return False

    if len(comment) > 1000:
        return False

    return True


# ADD PRODUCT REVIEW
@review_bp.route("/<int:product_id>", methods=["POST"])
@jwt_required()
def add_review(product_id):

    current_user_id = int(get_jwt_identity())

    product = db.session.get(Product, product_id)

    if not product or not product.is_active:
        return jsonify({"message": "Product not found"}), 404

    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({"message": "Invalid request"}), 400

    rating = data.get("rating")
    comment = data.get("comment", "")

    if not isinstance(rating, int) or isinstance(rating, bool) or rating < 1 or rating > 5:
        return jsonify({"message": "Rating must be a whole number between 1 and 5"}), 400

    if not validate_comment(comment):
        return jsonify({"message": "Comment must be text and cannot exceed 1000 characters"}), 400

    existing_review = Review.query.filter_by(
        user_id=current_user_id,
        product_id=product_id
    ).first()

    if existing_review:
        return jsonify({"message": "You have already reviewed this product"}), 409

    review = Review()
    review.user_id = current_user_id
    review.product_id = product_id
    review.rating = rating
    review.comment = comment.strip()

    db.session.add(review)
    db.session.commit()

    return jsonify({
        "status": "success",
        "message": "Review added successfully",
        "review_id": review.id
    }), 201


# VIEW PRODUCT REVIEWS AND AVERAGE RATING
@review_bp.route("/<int:product_id>", methods=["GET"])
def get_product_reviews(product_id):

    product = db.session.get(Product, product_id)

    if not product or not product.is_active:
        return jsonify({"message": "Product not found"}), 404

    reviews = Review.query.filter_by(product_id=product_id).order_by(
        Review.created_at.desc()
    ).all()

    average_rating = db.session.query(
        func.avg(Review.rating)
    ).filter_by(product_id=product_id).scalar()

    review_list = []

    for review in reviews:
        review_list.append({
            "review_id": review.id,
            "user_id": review.user_id,
            "customer_name": review.user.full_name,
            "rating": review.rating,
            "comment": review.comment,
            "created_at": review.created_at.isoformat()
        })

    return jsonify({
        "status": "success",
        "product_id": product_id,
        "average_rating": round(float(average_rating), 2) if average_rating is not None else 0,
        "total_reviews": len(review_list),
        "reviews": review_list
    }), 200


# UPDATE OWN REVIEW
@review_bp.route("/<int:review_id>", methods=["PUT"])
@jwt_required()
def update_review(review_id):

    current_user_id = int(get_jwt_identity())

    review = db.session.get(Review, review_id)

    if not review:
        return jsonify({"message": "Review not found"}), 404

    if review.user_id != current_user_id:
        return jsonify({"message": "You can only update your own review"}), 403

    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({"message": "Invalid request"}), 400

    if "rating" not in data and "comment" not in data:
        return jsonify({"message": "Provide a rating or comment to update"}), 400

    if "rating" in data:
        rating = data["rating"]

        if not isinstance(rating, int) or isinstance(rating, bool) or rating < 1 or rating > 5:
            return jsonify({"message": "Rating must be a whole number between 1 and 5"}), 400

        review.rating = rating

    if "comment" in data:
        comment = data["comment"]

        if not validate_comment(comment):
            return jsonify({"message": "Comment must be text and cannot exceed 1000 characters"}), 400

        review.comment = comment.strip()

    db.session.commit()

    return jsonify({
        "status": "success",
        "message": "Review updated successfully"
    }), 200


# DELETE OWN REVIEW
@review_bp.route("/<int:review_id>", methods=["DELETE"])
@jwt_required()
def delete_review(review_id):

    current_user_id = int(get_jwt_identity())

    review = db.session.get(Review, review_id)

    if not review:
        return jsonify({"message": "Review not found"}), 404

    if review.user_id != current_user_id:
        return jsonify({"message": "You can only delete your own review"}), 403

    db.session.delete(review)
    db.session.commit()

    return jsonify({
        "status": "success",
        "message": "Review deleted successfully"
    }), 200