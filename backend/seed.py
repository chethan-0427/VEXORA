import os

from extensions import db
from models import User, Category, Product


def seed_database():
    """Initialize the VEXORA database with categories and sample products."""

    db.create_all()

    # OPTIONAL: Create admin only when environment credentials are configured.
    admin_email = os.getenv("ADMIN_EMAIL")
    admin_password = os.getenv("ADMIN_PASSWORD")

    if admin_email and admin_password:
        admin = User.query.filter_by(email=admin_email).first()

        if not admin:
            admin = User()
            admin.full_name = "Admin User"
            admin.email = admin_email
            admin.role = "admin"
            admin.is_verified = True
            admin.set_password(admin_password)

            db.session.add(admin)

    # Seed Categories
    categories = [
        ("Mobiles", "Latest smartphones, flagships, and accessories"),
        ("Electronics", "High-performance tech, audio, and visual devices"),
        ("Laptops", "Productivity ultrabooks, gaming rigs, and workstations"),
        ("Fashion", "Premium apparel, lifestyle accessories, and essentials"),
        ("Home & Kitchen", "Smart living, appliances, and home improvement")
    ]

    cat_map = {}

    for name, desc in categories:
        category = Category.query.filter_by(name=name).first()

        if not category:
            category = Category()
            category.name = name
            category.description = desc

            db.session.add(category)
            db.session.flush()

        cat_map[name] = category.id

    # Seed Products if empty
    if Product.query.count() == 0:

        products = [
            {
                "name": "OnePlus 12 (16GB RAM, 512GB Storage)",
                "description": "Snapdragon 8 Gen 3 flagship, 4th Gen Hasselblad Camera System, 5400mAh battery with 100W SUPERVOOC charging.",
                "price": 64999.0,
                "image_url": "https://images.unsplash.com/photo-1592899677977-9c10ca588bbd?w=800&auto=format&fit=crop",
                "stock_quantity": 25,
                "sku": "MOB-OP12-512",
                "category_id": cat_map["Mobiles"]
            },
            {
                "name": "Apple MacBook Pro 16\" M3 Max",
                "description": "16-core CPU, 40-core GPU, 48GB Unified Memory, 1TB SSD storage, Liquid Retina XDR display.",
                "price": 349900.0,
                "image_url": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=800&auto=format&fit=crop",
                "stock_quantity": 10,
                "sku": "LAP-MBP16-M3M",
                "category_id": cat_map["Laptops"]
            },
            {
                "name": "Sony WH-1000XM5 Wireless Headphones",
                "description": "Industry Leading Noise Canceling with two processors and 8 microphones for unprecedented noise cancellation.",
                "price": 29990.0,
                "image_url": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=800&auto=format&fit=crop",
                "stock_quantity": 30,
                "sku": "ELE-SONY-XM5",
                "category_id": cat_map["Electronics"]
            },
            {
                "name": "Dell XPS 15 9530",
                "description": "13th Gen Intel Core i9-13900H, NVIDIA GeForce RTX 4070, 32GB DDR5, 1TB NVMe SSD, 3.5K OLED Touch.",
                "price": 249999.0,
                "image_url": "https://images.unsplash.com/photo-1593642632823-8f785ba67e45?w=800&auto=format&fit=crop",
                "stock_quantity": 15,
                "sku": "LAP-DELL-XPS15",
                "category_id": cat_map["Laptops"]
            }
        ]

        for p_data in products:
            product = Product()

            product.name = p_data["name"]
            product.description = p_data["description"]
            product.price = p_data["price"]
            product.image_url = p_data["image_url"]
            product.stock_quantity = p_data["stock_quantity"]
            product.sku = p_data["sku"]
            product.category_id = p_data["category_id"]

            db.session.add(product)

    db.session.commit()

    print("[SUCCESS] VEXORA Database initialized and seeded successfully!")


if __name__ == "__main__":
    from app import app

    with app.app_context():
        seed_database()