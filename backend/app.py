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

    # Allow local development and deployed frontend URLs
    allowed_origins = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5174"
    ]

    frontend_urls = os.environ.get("FRONTEND_URL", "")
    if frontend_urls:
        for u in frontend_urls.split(","):
            cleaned = u.strip().rstrip("/")
            if cleaned and cleaned not in allowed_origins:
                allowed_origins.append(cleaned)

    # In production with separate domain or preview branches, allow wildcard or listed origins
    cors_origins = "*" if ("*" in allowed_origins or os.environ.get("CORS_ALLOW_ALL") == "true") else allowed_origins

    cors.init_app(
        app,
        resources={
            r"/api/*": {
                "origins": cors_origins,
                "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
                "allow_headers": ["Content-Type", "Authorization"]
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

with app.app_context():
    try:
        from seed import seed_database
        seed_database()
    except Exception as e:
        app.logger.warning(f"Database initialization note: {e}")


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False,
        use_reloader=False
    )