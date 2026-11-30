import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

output_dir = os.path.abspath("Project_Report/diagrams")
os.makedirs(output_dir, exist_ok=True)

# -------------------------------------------------------------
# 1. SYSTEM ARCHITECTURE DIAGRAM
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(14, 9), dpi=300)
ax.set_xlim(0, 14)
ax.set_ylim(0, 9)
ax.axis("off")

# Title
ax.text(7, 8.5, "VEXORA: System Architecture & Data Flow", ha="center", va="center", fontsize=16, fontweight="bold", color="#1e293b")

# Outer Containers
# Client Layer
client_box = patches.FancyBboxPatch((0.5, 3.8), 3.5, 3.8, boxstyle="round,pad=0.3", ec="#3b82f6", fc="#eff6ff", lw=2)
ax.add_patch(client_box)
ax.text(2.25, 7.3, "CLIENT LAYER (SPA)", ha="center", va="center", fontsize=11, fontweight="bold", color="#1d4ed8")
ax.text(2.25, 6.5, "• Customer Storefront\n• Product Search & Filter\n• Shopping Cart & Wishlist\n• Cashfree JS SDK v3\n• Admin Dashboard SPA", ha="center", va="center", fontsize=9.5, color="#334155")
ax.text(2.25, 4.3, "[React 19 + Vite + Pure CSS]\nDeployed: Render Static Site", ha="center", va="center", fontsize=8.5, fontstyle="italic", color="#2563eb")

# Backend API Layer
api_box = patches.FancyBboxPatch((5.2, 2.5), 4.2, 5.1, boxstyle="round,pad=0.3", ec="#10b981", fc="#ecfdf5", lw=2)
ax.add_patch(api_box)
ax.text(7.3, 7.3, "API & BUSINESS LOGIC LAYER", ha="center", va="center", fontsize=11, fontweight="bold", color="#047857")
ax.text(7.3, 6.2, "• 9 Modular Blueprints\n  - Auth, Products, Orders, Cart,\n    Payments, Admin, Reviews...\n• JWT Stateless Security\n• CORS & Input Validation\n• Gunicorn WSGI Server", ha="center", va="center", fontsize=9.5, color="#1e293b")
ax.text(7.3, 4.3, "• Cashfree PG Service (HMAC)\n• Auto-Database Seeder\n• Role-based Access Control", ha="center", va="center", fontsize=9, color="#065f46")
ax.text(7.3, 3.0, "[Python 3 + Flask 3.1 + SQLAlchemy]\nDeployed: Render Web Service", ha="center", va="center", fontsize=8.5, fontstyle="italic", color="#059669")

# Database Layer
db_box = patches.FancyBboxPatch((10.6, 5.0), 3.0, 2.6, boxstyle="round,pad=0.3", ec="#8b5cf6", fc="#f5f3ff", lw=2)
ax.add_patch(db_box)
ax.text(12.1, 7.3, "PERSISTENCE LAYER", ha="center", va="center", fontsize=11, fontweight="bold", color="#6d28d9")
ax.text(12.1, 6.2, "• Managed PostgreSQL 16\n• 11 Relational Entities\n• Foreign Keys & Cascades\n• ACID Transactions", ha="center", va="center", fontsize=9.5, color="#334155")
ax.text(12.1, 5.3, "[Render Managed PostgreSQL]", ha="center", va="center", fontsize=8.5, fontstyle="italic", color="#7c3aed")

# Payment Gateway External
pg_box = patches.FancyBboxPatch((10.6, 1.5), 3.0, 2.8, boxstyle="round,pad=0.3", ec="#f59e0b", fc="#fffbeb", lw=2)
ax.add_patch(pg_box)
ax.text(12.1, 3.9, "PAYMENT GATEWAY", ha="center", va="center", fontsize=11, fontweight="bold", color="#b45309")
ax.text(12.1, 2.8, "• Cashfree Payments API\n  (Version 2025-01-01)\n• Hosted / Modal Checkout\n• UPI, Cards, Net Banking\n• Webhook / API Verify", ha="center", va="center", fontsize=9, color="#334155")
ax.text(12.1, 1.8, "[Cashfree Sandbox Gateway]", ha="center", va="center", fontsize=8.5, fontstyle="italic", color="#d97706")

# Connecting Arrows
# Client -> API
ax.annotate("", xy=(5.2, 5.7), xytext=(4.0, 5.7), arrowprops=dict(arrowstyle="<->", color="#2563eb", lw=2.5))
ax.text(4.6, 6.0, "HTTPS / JSON\nREST APIs", ha="center", va="center", fontsize=8, fontweight="bold", color="#1e40af")

# API -> Database
ax.annotate("", xy=(10.6, 6.3), xytext=(9.4, 6.3), arrowprops=dict(arrowstyle="<->", color="#059669", lw=2.5))
ax.text(10.0, 6.6, "SQLAlchemy\nTCP Pool", ha="center", va="center", fontsize=8, fontweight="bold", color="#047857")

# API -> Cashfree
ax.annotate("", xy=(10.6, 2.9), xytext=(9.4, 3.2), arrowprops=dict(arrowstyle="<->", color="#d97706", lw=2.5))
ax.text(10.0, 3.4, "Order Creation\n& Verification", ha="center", va="center", fontsize=8, fontweight="bold", color="#b45309")

# Client -> Cashfree (direct SDK redirection)
ax.annotate("", xy=(10.6, 2.2), xytext=(3.0, 3.8), arrowprops=dict(arrowstyle="->", color="#f59e0b", lw=2, linestyle="dashed"))
ax.text(6.0, 2.0, "Client-Side SDK Payment Redirection & OTP Verification", ha="center", va="center", fontsize=8.5, color="#92400e", fontstyle="italic")

arch_path = os.path.join(output_dir, "architecture_diagram.png")
plt.savefig(arch_path, bbox_inches="tight")
plt.close()
print(f"[GENERATED] Architecture Diagram -> {arch_path}")

# -------------------------------------------------------------
# 2. ENTITY RELATIONSHIP (ER) DIAGRAM
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(15, 10), dpi=300)
ax.set_xlim(0, 15)
ax.set_ylim(0, 10)
ax.axis("off")

ax.text(7.5, 9.6, "VEXORA: Relational Database Schema (11 Entities)", ha="center", va="center", fontsize=15, fontweight="bold", color="#1e293b")

def draw_entity(ax, x, y, w, h, title, fields, color="#1e293b", bg="#f8fafc", ec="#cbd5e1"):
    box = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.15", ec=ec, fc=bg, lw=1.5)
    ax.add_patch(box)
    header_box = patches.Rectangle((x, y + h - 0.45), w, 0.45, fc=color, ec=ec)
    ax.add_patch(header_box)
    ax.text(x + w/2, y + h - 0.22, title, ha="center", va="center", fontsize=9, fontweight="bold", color="#ffffff")
    text_content = "\n".join(fields)
    ax.text(x + 0.15, y + h - 0.65, text_content, ha="left", va="top", fontsize=7.5, family="monospace", color="#334155")

# Core Entities
draw_entity(ax, 0.5, 5.8, 2.7, 3.2, "users", ["PK id (INT)", "full_name (VARCHAR)", "email (VARCHAR UNIQUE)", "password_hash (VARCHAR)", "phone (VARCHAR)", "role (VARCHAR)", "is_verified (BOOL)", "created_at (TIMESTAMP)"], color="#2563eb", bg="#eff6ff", ec="#93c5fd")
draw_entity(ax, 3.8, 5.8, 2.5, 3.2, "categories", ["PK id (INT)", "name (VARCHAR UNIQUE)", "description (TEXT)", "created_at (TIMESTAMP)"], color="#059669", bg="#ecfdf5", ec="#a7f3d0")
draw_entity(ax, 6.8, 5.8, 2.7, 3.2, "products", ["PK id (INT)", "name (VARCHAR)", "description (TEXT)", "price (FLOAT)", "image_url (VARCHAR)", "stock_quantity (INT)", "sku (VARCHAR UNIQUE)", "is_active (BOOL)", "FK category_id (INT)"], color="#0891b2", bg="#ecfeff", ec="#a5f3fc")
draw_entity(ax, 10.0, 7.0, 2.4, 2.0, "product_images", ["PK id (INT)", "image_url (VARCHAR)", "is_primary (BOOL)", "FK product_id (INT)"], color="#0284c7", bg="#f0f9ff", ec="#bae6fd")
draw_entity(ax, 10.0, 4.5, 2.4, 2.2, "reviews", ["PK id (INT)", "rating (INT)", "comment (TEXT)", "created_at (TIMESTAMP)", "FK product_id (INT)", "FK user_id (INT)"], color="#d97706", bg="#fffbeb", ec="#fde68a")

draw_entity(ax, 0.5, 2.0, 2.7, 3.0, "carts", ["PK id (INT)", "created_at (TIMESTAMP)", "FK user_id (INT UNIQUE)"], color="#4f46e5", bg="#eef2ff", ec="#c7d2fe")
draw_entity(ax, 3.8, 2.0, 2.5, 3.0, "cart_items", ["PK id (INT)", "quantity (INT)", "added_at (TIMESTAMP)", "FK cart_id (INT)", "FK product_id (INT)"], color="#6366f1", bg="#eef2ff", ec="#c7d2fe")
draw_entity(ax, 6.8, 2.0, 2.7, 3.0, "wishlists", ["PK id (INT)", "created_at (TIMESTAMP)", "FK user_id (INT)", "FK product_id (INT)"], color="#ec4899", bg="#fdf2f8", ec="#fbcfe8")

draw_entity(ax, 10.0, 1.5, 2.3, 2.6, "orders", ["PK id (INT)", "order_number (VARCHAR)", "total_amount (FLOAT)", "order_status (VARCHAR)", "payment_status (VARCHAR)", "shipping_address (TEXT)", "created_at (TIMESTAMP)", "FK user_id (INT)"], color="#dc2626", bg="#fef2f2", ec="#fecaca")
draw_entity(ax, 12.6, 1.5, 2.1, 2.2, "order_items", ["PK id (INT)", "quantity (INT)", "price_at_purchase (FLOAT)", "FK order_id (INT)", "FK product_id (INT)"], color="#e11d48", bg="#fff1f2", ec="#fecdd3")
draw_entity(ax, 12.6, 4.2, 2.1, 2.5, "payments", ["PK id (INT)", "cashfree_order_id (VARCHAR)", "payment_session_id (VARCHAR)", "payment_status (VARCHAR)", "amount (FLOAT)", "payment_method (VARCHAR)", "FK order_id (INT UNIQUE)"], color="#b45309", bg="#fffbeb", ec="#fde68a")

# Relationship connectors
ax.annotate("", xy=(3.8, 7.5), xytext=(3.2, 7.5), arrowprops=dict(arrowstyle="->", color="#64748b", lw=1.2))
ax.annotate("", xy=(6.8, 7.5), xytext=(6.3, 7.5), arrowprops=dict(arrowstyle="->", color="#64748b", lw=1.2))
ax.annotate("", xy=(10.0, 8.0), xytext=(9.5, 8.0), arrowprops=dict(arrowstyle="->", color="#64748b", lw=1.2))
ax.annotate("", xy=(3.8, 3.5), xytext=(3.2, 3.5), arrowprops=dict(arrowstyle="->", color="#64748b", lw=1.2))
ax.annotate("", xy=(6.8, 3.5), xytext=(6.3, 3.5), arrowprops=dict(arrowstyle="->", color="#64748b", lw=1.2))
ax.annotate("", xy=(12.6, 2.5), xytext=(12.3, 2.5), arrowprops=dict(arrowstyle="->", color="#64748b", lw=1.2))
ax.annotate("", xy=(12.6, 4.5), xytext=(12.0, 3.5), arrowprops=dict(arrowstyle="->", color="#64748b", lw=1.2))

er_path = os.path.join(output_dir, "er_diagram.png")
plt.savefig(er_path, bbox_inches="tight")
plt.close()
print(f"[GENERATED] ER Diagram -> {er_path}")

# -------------------------------------------------------------
# 3. CASHFREE PAYMENT FLOW DIAGRAM
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(13, 8), dpi=300)
ax.set_xlim(0, 13)
ax.set_ylim(0, 8)
ax.axis("off")

ax.text(6.5, 7.5, "VEXORA: Cashfree Payment Gateway 2-Step Verification Lifecycle", ha="center", va="center", fontsize=15, fontweight="bold", color="#1e293b")

actors = [
    ("Customer / React UI", 1.8),
    ("Flask Backend API", 5.5),
    ("Cashfree Sandbox PG", 9.2),
    ("PostgreSQL Database", 11.8)
]

for name, x in actors:
    box = patches.FancyBboxPatch((x-1.0, 6.4), 2.0, 0.6, boxstyle="round,pad=0.1", ec="#334155", fc="#f1f5f9", lw=1.5)
    ax.add_patch(box)
    ax.text(x, 6.7, name, ha="center", va="center", fontsize=9.5, fontweight="bold", color="#1e293b")
    ax.plot([x, x], [0.8, 6.4], color="#cbd5e1", linestyle="--", lw=1.2)

def draw_msg(ax, x1, x2, y, label, is_response=False, color="#2563eb"):
    style = "<--" if is_response else "-->"
    ax.annotate("", xy=(x2, y), xytext=(x1, y), arrowprops=dict(arrowstyle="->", color=color, lw=1.5, linestyle="--" if is_response else "-"))
    ax.text((x1 + x2)/2, y + 0.18, label, ha="center", va="bottom", fontsize=8.2, fontweight="bold", color=color)

draw_msg(ax, 1.8, 5.5, 5.8, "1. Click 'BUY NOW' / POST /api/orders (Address, Phone)", color="#2563eb")
draw_msg(ax, 5.5, 11.8, 5.3, "2. Create Order (status='pending', payment='pending')", color="#059669")
draw_msg(ax, 5.5, 9.2, 4.7, "3. POST /orders (Amount, OrderID, ReturnURL) with API Keys", color="#b45309")
draw_msg(ax, 9.2, 5.5, 4.2, "4. Return payment_session_id & order token", is_response=True, color="#b45309")
draw_msg(ax, 5.5, 1.8, 3.7, "5. Return session_id to React Frontend", is_response=True, color="#2563eb")
draw_msg(ax, 1.8, 9.2, 3.1, "6. cashfree.checkout({ paymentSessionId }) -> Render Sandbox Modal", color="#d97706")
draw_msg(ax, 9.2, 1.8, 2.5, "7. Customer enters test OTP & completes Simulation -> Redirect to ReturnURL", is_response=True, color="#d97706")
draw_msg(ax, 1.8, 5.5, 1.9, "8. POST /api/payments/{order_id}/verify with Bearer Token", color="#2563eb")
draw_msg(ax, 5.5, 9.2, 1.4, "9. GET /orders/{order_id}/payments -> Confirm Gateway Status == SUCCESS", color="#b45309")
draw_msg(ax, 5.5, 11.8, 0.9, "10. Update Order='paid' & Automatically Deduct Product Inventory Stock", color="#059669")

flow_path = os.path.join(output_dir, "payment_flow_diagram.png")
plt.savefig(flow_path, bbox_inches="tight")
plt.close()
print(f"[GENERATED] Payment Flow Diagram -> {flow_path}")
