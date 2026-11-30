import os
from flask import Flask, jsonify
from config import Config
from extensions import db, jwt, cors

from models import (
    User, Category, Product, Cart, CartItem,
    Order, OrderItem, Payment, Wishlist, Review,
    ProductImage
)

from routes.auth import auth_bp
from routes.category import category_bp
from routes.product import product_bp
from routes.cart import cart_bp
from routes.wishlist import wishlist_bp
from routes.order import order_bp
from routes.payment import payment_bp
from routes.admin import admin_bp
from routes.review import review_bp


def create_app():

    app = Flask(__name__)

    # Load configuration
    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    jwt.init_app(app)

    allowed_origins = [
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ]

    frontend_url = os.environ.get("FRONTEND_URL")

    if frontend_url:
        allowed_origins.append(frontend_url.rstrip("/"))

    cors.init_app(
        app,
        resources={
            r"/api/*": {
                "origins": allowed_origins
            }
        }
    )
    # Register routes
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(category_bp, url_prefix="/api/categories")
    app.register_blueprint(product_bp, url_prefix="/api/products")
    app.register_blueprint(cart_bp, url_prefix="/api/cart")
    app.register_blueprint(wishlist_bp, url_prefix="/api/wishlist")
    app.register_blueprint(order_bp, url_prefix="/api/orders")
    app.register_blueprint(payment_bp, url_prefix="/api/payments")
    app.register_blueprint(admin_bp, url_prefix="/api/admin")
    app.register_blueprint(review_bp, url_prefix="/api/reviews")

    @app.route("/", methods=["GET"])
    def home():
        return jsonify({
            "status": "success",
            "message": "Welcome to VEXORA API!",
            "project": "Smart E-Commerce & Inventory Management System"
        })

    @app.route("/api/health", methods=["GET"])
    def health():
        return jsonify({
            "status": "healthy",
            "message": "VEXORA backend is running!"
        })

    return app


app = create_app()


if __name__ == "__main__":

    with app.app_context():
        db.create_all()
        app.logger.info("VEXORA database created successfully!")

    app.run(
    host="0.0.0.0",
    port=int(os.environ.get("PORT", 5000)),
    debug=False,
    use_reloader=False
)