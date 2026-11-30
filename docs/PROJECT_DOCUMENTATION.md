# VEXORA — Project Documentation Report

**Project Title:** VEXORA: Smart E-Commerce & Inventory Management System  
**Project Type:** Individual / Solo Major Project  
**Developer Name:** Chethan S  
**University Seat Number (USN):** 1MJ24CD012  
**College:** MVJ College of Engineering  
**Department:** Computer Science and Engineering – Data Science  
**Project Guide / Faculty:** Not Applicable (No project guide assigned)  
**Submission Guideline:** Elytespark Major Project Guidelines  
**Academic Year / Cycle:** 2025–2026  
**Document Version:** 1.0.0 (Final Submission)

---

## 1. Executive Summary & Problem Statement

### 1.1 Background & Motivation
In contemporary retail ecosystems, seamless digital commerce operations demand both consumer-friendly interfaces and robust backend inventory tracking. Many conventional e-commerce systems suffer from fragmented architectures where front-facing product catalogs, real-time inventory levels, dynamic cart operations, customer review systems, and payment gateway synchronizations are loosely coupled, resulting in order discrepancies, overselling, and disjointed administrator workflows.

### 1.2 Problem Statement
Traditional retail portals often face the following hurdles:
1. **Overselling & Stale Stock Data:** Lack of synchronized inventory decrement upon payment verification leads to unfulfillable customer orders.
2. **Payment Lifecycle Disconnect:** Inability to securely generate payment sessions, track transaction IDs, and verify payment authenticity in real-time.
3. **Complex Administrative Overheads:** Admins struggle without unified dashboards providing live low-stock alerts, customer profiles, order status progression, and product management.
4. **Poor Separation of Concerns:** Rigid monoliths that do not decouple frontend client interactions from backend business logic and relational database schemas.

### 1.3 Proposed Solution: VEXORA
**VEXORA** is a full-stack, modular e-commerce and real-time inventory management platform engineered to resolve these challenges. The entire platform was planned, designed, implemented, integrated, and evaluated end-to-end as an **Individual / Solo Major Project**.

Key technical pillars of the system:
- **Frontend Client:** High-performance, single-page application built with React 19 and Vite, incorporating modular UI states for product discovery, multi-image product inspection, responsive shopping cart, wishlist persistence, and customer reviews.
- **Backend Service:** RESTful API built on Flask 3 with SQLAlchemy ORM, securing endpoints via JSON Web Tokens (JWT) and enforcing role-based access control (Admin vs. Customer).
- **Payment Gateway Integration:** Direct integration with **Cashfree Payment Gateway** (Sandbox & Production ready), enabling dynamic session generation, client-side checkout handling, and server-side signature/status verification.
- **Inventory & Order Management:** Automated inventory decrements upon verified payments, low-stock threshold monitoring, and lifecycle tracking for customer orders (`pending` $\rightarrow$ `paid` $\rightarrow$ `shipped` $\rightarrow$ `delivered` $\rightarrow$ `cancelled`).

---

## 2. Individual Project Development Methodology

As a solo major project, all engineering phases—from initial conceptualization to final deployment readiness—were carried out independently:

### 2.1 Independent Planning & Requirement Analysis
- Conducted comprehensive analysis of e-commerce workflows, identifying edge cases in inventory race conditions, partial checkout failures, and customer review moderation.
- Formulated system functional specifications covering public shoppers, registered customers, and administrative personnel.
- Modeled the complete data dictionary and relational boundaries across 11 core entities prior to implementation.

### 2.2 Individual System Design & Architecture
- Architected the 3-tier decoupled client-server paradigm with RESTful communication over HTTP/JSON.
- Structured the Flask application utilizing Blueprint modularity (`auth_bp`, `category_bp`, `product_bp`, `cart_bp`, `order_bp`, `payment_bp`, `admin_bp`, `review_bp`, `wishlist_bp`), isolating each business domain into dedicated controllers.
- Formulated security strategies including PBKDF2 cryptographic password hashing, stateless JWT issuance with 2-hour validity, role authorization decorators (`@admin_required`), and CORS origin whitelisting.

### 2.3 Independent Frontend & Backend Implementation
- **Backend API:** Authored 35+ RESTful endpoints in Python/Flask handling registration, profile updates, catalog querying, dynamic cart manipulation, order lifecycle, payment sessions, and admin dashboard analytics.
- **Frontend SPA:** Developed the complete client application in React 19 and Vite without relying on heavy third-party UI component libraries, creating a custom, high-speed Vanilla CSS design system (`App.css`, `AdminDashboard.css`) with responsive grids, interactive modals, drawers, and carousels.

### 2.4 Database Design & Relational Integration
- Built relational models using SQLAlchemy ORM with foreign key integrity, cascade delete behaviors (`cascade="all, delete-orphan"` on cart items, order items, and product images), unique constraints (preventing duplicate wishlists and emails), and automatic UTC timestamps.
- Configured SQLite for lightweight, reproducible academic demonstration while maintaining strict PostgreSQL dialect compliance.

### 2.5 Payment Gateway Implementation & Lifecycle
- Implemented Cashfree Payment Gateway integration (API version `2025-01-01`), securing merchant credentials via environment variables.
- Programmed the full payment cycle: backend order initiation $\rightarrow$ session ID generation $\rightarrow$ frontend checkout mount via `@cashfreepayments/cashfree-js` $\rightarrow$ server-side status verification $\rightarrow$ atomic inventory deduction.

### 2.6 Testing & Debugging Performed Individually
- Designed and executed manual test suites across authentication edge cases, stock limit boundaries, order cancellations, and simulated Cashfree sandbox payments.
- Debugged and verified clean compilation across all Python files and production frontend builds (`vite build`).

### 2.7 Project Outcomes & Achievements
- Delivered an integrated, production-grade e-commerce application capable of managing products, stock, customer orders, and financial transactions.
- Established clean, modular source code governance adhering to standard Git branching and academic submission standards.

---

## 3. System Architecture & High-Level Design

### 3.1 Decoupled Client-Server Architecture
The system follows a 3-tier architectural design consisting of:
1. **Presentation Layer (Frontend):** React 19 SPA running on Vite dev/production server, communicating over asynchronous HTTP/JSON fetch calls.
2. **Application & Business Logic Layer (Backend API):** Flask Application utilizing Blueprint architecture to isolate modular domains (`auth`, `product`, `category`, `cart`, `order`, `payment`, `review`, `wishlist`, `admin`).
3. **Data Layer (Relational Storage):** SQLAlchemy Object-Relational Mapper backed by SQLite for development/evaluation, fully convertible to PostgreSQL in production environments.

```
+-------------------------------------------------------------+
|                     Client Browser                          |
|  React 19 SPA + Vite + Cashfree Web Checkout SDK            |
+-------------------------------------------------------------+
                                |
                   HTTPS / JSON | REST Requests
                                v
+-------------------------------------------------------------+
|                     Flask REST API                          |
|                                                             |
|  +--------------+  +--------------+  +-------------------+  |
|  |   Auth BP    |  |  Product BP  |  |     Cart BP       |  |
|  +--------------+  +--------------+  +-------------------+  |
|  |   Order BP   |  |  Payment BP  |  |    Review BP      |  |
|  +--------------+  +--------------+  +-------------------+  |
|  |  Category BP |  | Wishlist BP  |  |    Admin BP       |  |
|  +--------------+  +--------------+  +-------------------+  |
|                                                             |
|           [Flask-JWT-Extended]  [Flask-CORS]                |
+-------------------------------------------------------------+
               |                               |
               v                               v
+-------------------------------+  +--------------------------+
|       SQLAlchemy ORM          |  |  Cashfree Payment API    |
| (SQLite / PostgreSQL Storage) |  |   (PG Sandbox / Live)    |
+-------------------------------+  +--------------------------+
```

---

## 4. Database Schema & Data Models

The database schema is designed with full relational integrity, foreign key constraints, cascade delete behaviors, and timestamps across 11 core entities:

```
+------------------+         1:N         +--------------------+
|     Category     | ------------------->|      Product       |
+------------------+                     +--------------------+
         |                                         | 1:N
         |                                         v
         |                               +--------------------+
         |                               |    ProductImage    |
         |                               +--------------------+
         |                                         | 1:N
         |                                         v
+------------------+         1:1         +--------------------+
|       User       | ------------------->|        Cart        |
+------------------+                     +--------------------+
  | 1:N        | 1:N                               | 1:N
  v            v                                   v
+-------+   +----------+                 +--------------------+
| Order |   | Wishlist |                 |      CartItem      |
+-------+   +----------+                 +--------------------+
  | 1:1        | 1:N
  v            v
+---------+ +--------+
| Payment | | Review |
+---------+ +--------+
```

### 4.1 Data Model Specifications

1. **User (`users`)**:
   - `id` (Integer, Primary Key)
   - `full_name` (String 100, Not Null)
   - `email` (String 120, Unique, Not Null)
   - `password_hash` (String 255, Not Null, Werkzeug SHA256 hashed)
   - `phone` (String 15, Unique, Nullable)
   - `role` (String 20, Default: `customer`, e.g. `admin` or `customer`)
   - `is_verified` (Boolean, Default: `False`)
   - `created_at` (DateTime, Default: UTC now)

2. **Category (`categories`)**:
   - `id` (Integer, Primary Key)
   - `name` (String 100, Unique, Not Null)
   - `description` (Text)
   - `created_at` (DateTime)

3. **Product (`products`)**:
   - `id` (Integer, Primary Key)
   - `name` (String 150, Not Null)
   - `description` (Text)
   - `price` (Float, Not Null)
   - `image_url` (String 255)
   - `stock_quantity` (Integer, Default: 0)
   - `sku` (String 50, Unique)
   - `is_active` (Boolean, Default: `True`)
   - `category_id` (Integer, Foreign Key $\rightarrow$ `categories.id`)
   - `created_at` (DateTime)

4. **ProductImage (`product_images`)**:
   - `id` (Integer, Primary Key)
   - `product_id` (Integer, Foreign Key $\rightarrow$ `products.id`, Cascade Delete)
   - `image_url` (String 500, Not Null)
   - `created_at` (DateTime)

5. **Cart (`carts`)**:
   - `id` (Integer, Primary Key)
   - `user_id` (Integer, Foreign Key $\rightarrow$ `users.id`, Unique)
   - `created_at` (DateTime)

6. **CartItem (`cart_items`)**:
   - `id` (Integer, Primary Key)
   - `cart_id` (Integer, Foreign Key $\rightarrow$ `carts.id`, Cascade Delete)
   - `product_id` (Integer, Foreign Key $\rightarrow$ `products.id`)
   - `quantity` (Integer, Default: 1, Not Null)

7. **Order (`orders`)**:
   - `id` (Integer, Primary Key)
   - `order_number` (String 50, Unique, Not Null)
   - `user_id` (Integer, Foreign Key $\rightarrow$ `users.id`, Not Null)
   - `total_amount` (Float, Not Null)
   - `shipping_address` (Text, Not Null)
   - `status` (String 30, Default: `pending`)
   - `payment_status` (String 30, Default: `pending`)
   - `created_at` (DateTime)

8. **OrderItem (`order_items`)**:
   - `id` (Integer, Primary Key)
   - `order_id` (Integer, Foreign Key $\rightarrow$ `orders.id`, Cascade Delete)
   - `product_id` (Integer, Foreign Key $\rightarrow$ `products.id`)
   - `quantity` (Integer, Not Null)
   - `price_at_purchase` (Float, Not Null)

9. **Payment (`payments`)**:
   - `id` (Integer, Primary Key)
   - `order_id` (Integer, Foreign Key $\rightarrow$ `orders.id`, Unique)
   - `payment_id` (String 150, Unique)
   - `payment_method` (String 50)
   - `amount` (Float, Not Null)
   - `status` (String 30, Default: `pending`)
   - `transaction_reference` (String 150)
   - `cashfree_order_id` (String 150, Unique)
   - `cashfree_payment_session_id` (Text)
   - `created_at` (DateTime)

10. **Wishlist (`wishlists`)**:
    - `id` (Integer, Primary Key)
    - `user_id` (Integer, Foreign Key $\rightarrow$ `users.id`, Not Null)
    - `product_id` (Integer, Foreign Key $\rightarrow$ `products.id`, Not Null)
    - `created_at` (DateTime)
    - *Constraint:* `UniqueConstraint('user_id', 'product_id')`

11. **Review (`reviews`)**:
    - `id` (Integer, Primary Key)
    - `user_id` (Integer, Foreign Key $\rightarrow$ `users.id`, Not Null)
    - `product_id` (Integer, Foreign Key $\rightarrow$ `products.id`, Not Null)
    - `rating` (Integer, Not Null)
    - `comment` (Text)
    - `created_at` (DateTime)

---

## 5. System Modules & Functional Breakdown

### 5.1 Authentication & Profile Module (`routes/auth.py`)
- **User Registration:** Creates customers with bcrypt/PBKDF2 hashed passwords, validating uniqueness of email and phone.
- **User Login:** Authenticates credentials and issues signed JWT access tokens with a 2-hour expiration.
- **Password Reset Flow:** Requests reset tokens via email using SMTP (Google Workspace/Gmail integration), verifying token authenticity before committing new password hashes.
- **User Profile Management:** Allows viewing and updating user name, contact number, and delivery address.

### 5.2 Product & Catalog Module (`routes/product.py`, `routes/category.py`)
- **Category Organization:** Hierarchical categorizations (e.g., Mobiles, Laptops, Electronics, Fashion, Home & Kitchen).
- **Product Retrieval & Search:** Dynamic keyword searching, category-based filtering, and stock availability checks.
- **Multi-Image Support:** Gallery views with secondary images stored in `ProductImage`.
- **Product Administration:** Secure endpoints for creating, editing SKU/price/stock, and soft/hard deletion.

### 5.3 Shopping Cart & Wishlist Module (`routes/cart.py`, `routes/wishlist.py`)
- **Cart Operations:** Persistent cart attached to authenticated user identity; supports adding items, incrementing/decrementing quantities, removing items, and clearing the cart.
- **Stock Guard:** Real-time stock validation prevents adding quantities higher than current inventory availability.
- **Wishlist:** Quick toggle for favorite items, ensuring unique pair constraint per user/product.

### 5.4 Order Processing & Checkout Module (`routes/order.py`)
- **Order Placement:** Converts either current cart contents or a "Buy Now" direct checkout item into an `Order` and associated `OrderItem` records.
- **Order Tracking:** Generates unique order numbers (e.g., `ORD-20261130-XXXX`).
- **Order Cancellation:** Customers can cancel orders in `pending` status, returning items to available stock if already reserved.

### 5.5 Cashfree Payment Gateway Module (`routes/payment.py`)
- **Payment Session Creation:** Invokes Cashfree Payments API (`v2025-01-01`) using client ID and client secret, generating a `payment_session_id`.
- **SDK Checkout:** Passes session token to `@cashfreepayments/cashfree-js` on the React frontend to mount the Cashfree checkout modal.
- **Payment Verification:** Queries Cashfree API order status (`PAID` / `FAILED` / `USER_DROPPED`). Upon successful payment confirmation, transitions order status to `paid`, decrements inventory, and records transaction reference.

### 5.6 Product Reviews & Ratings Module (`routes/review.py`)
- **Review Submission:** Allows verified customers to submit 1–5 star ratings accompanied by textual feedback.
- **Aggregation:** Automatically calculates real-time average product ratings and total review counts displayed on catalog cards.
- **Moderation & Editing:** Review authors can update or remove their feedback.

### 5.7 Admin Inventory & Business Analytics Module (`routes/admin.py`, `AdminDashboard.jsx`)
- **Executive Dashboard:** Live metrics displaying total revenue, completed orders count, registered customers, total catalog products, and pending orders.
- **Low Stock Alerts:** Automatically highlights items with stock below threshold levels (e.g., $\le 5$ units).
- **Inventory Management:** Instant stock quantity updates, inline product editing, and category management.
- **Order Fulfillment Pipeline:** Live status transition controls (`pending` $\rightarrow$ `paid` $\rightarrow$ `shipped` $\rightarrow$ `delivered` $\rightarrow$ `cancelled`).

---

## 6. Comprehensive REST API Reference

| Endpoint | Method | Access | Description |
| :--- | :---: | :---: | :--- |
| **System** | | | |
| `/` | `GET` | Public | API welcome banner and service description |
| `/api/health` | `GET` | Public | Service health check |
| **Authentication** | | | |
| `/api/auth/register` | `POST` | Public | Register a new user |
| `/api/auth/login` | `POST` | Public | Authenticate user and receive JWT |
| `/api/auth/forgot-password` | `POST` | Public | Request password reset email via SMTP |
| `/api/auth/reset-password` | `POST` | Public | Reset password with verification token |
| `/api/auth/profile` | `GET` | Bearer Token | Retrieve authenticated user profile |
| `/api/auth/profile` | `PUT` | Bearer Token | Update user profile data |
| **Categories** | | | |
| `/api/categories/` | `GET` | Public | List all product categories |
| `/api/categories/` | `POST` | Admin | Create a new category |
| `/api/categories/<id>` | `PUT` | Admin | Update an existing category |
| `/api/categories/<id>` | `DELETE` | Admin | Delete a category |
| **Products** | | | |
| `/api/products/` | `GET` | Public | List products (supports query params & category) |
| `/api/products/<id>` | `GET` | Public | Retrieve product details with images |
| `/api/products/` | `POST` | Admin | Create new product |
| `/api/products/<id>` | `PUT` | Admin | Update product details |
| `/api/products/<id>` | `DELETE` | Admin | Delete a product |
| `/api/products/<id>/images` | `POST` | Admin | Attach secondary image URLs to product |
| **Cart** | | | |
| `/api/cart/` | `GET` | Bearer Token | Get user's active cart with calculated totals |
| `/api/cart/items` | `POST` | Bearer Token | Add an item to cart (with stock check) |
| `/api/cart/items/<product_id>` | `PUT` | Bearer Token | Update quantity of a cart item |
| `/api/cart/items/<product_id>` | `DELETE` | Bearer Token | Remove specific item from cart |
| `/api/cart/clear` | `DELETE` | Bearer Token | Empty user's cart |
| **Wishlist** | | | |
| `/api/wishlist/` | `GET` | Bearer Token | Get user's wishlist products |
| `/api/wishlist/<product_id>` | `POST` | Bearer Token | Add product to wishlist |
| `/api/wishlist/<product_id>` | `DELETE` | Bearer Token | Remove product from wishlist |
| **Orders** | | | |
| `/api/orders/` | `POST` | Bearer Token | Create order from cart or direct checkout |
| `/api/orders/` | `GET` | Bearer Token | Get list of user orders |
| `/api/orders/<id>` | `GET` | Bearer Token | Retrieve single order details |
| `/api/orders/<id>/cancel` | `PUT` | Bearer Token | Cancel a pending order |
| **Cashfree Payments** | | | |
| `/api/payments/<order_id>` | `POST` | Bearer Token | Create Cashfree payment session |
| `/api/payments/<order_id>` | `GET` | Bearer Token | Get current payment record for order |
| `/api/payments/<order_id>/verify` | `POST` | Bearer Token | Verify payment status from Cashfree and finalize order |
| **Reviews** | | | |
| `/api/reviews/<product_id>` | `GET` | Public | Get product reviews & aggregated rating |
| `/api/reviews/<product_id>` | `POST` | Bearer Token | Post a rating and review |
| `/api/reviews/<review_id>` | `PUT` | Bearer Token | Update review comment/rating |
| `/api/reviews/<review_id>` | `DELETE` | Bearer Token | Delete a review |
| **Admin Operations** | | | |
| `/api/admin/dashboard` | `GET` | Admin | Key business metrics & summary stats |
| `/api/admin/low-stock` | `GET` | Admin | Products with critical stock levels |
| `/api/admin/recent-orders` | `GET` | Admin | Most recent orders across platform |
| `/api/admin/customers` | `GET` | Admin | List registered customers |
| `/api/admin/customers/<id>` | `GET` | Admin | Customer details and order history |
| `/api/admin/inventory` | `GET` | Admin | Full inventory listing |
| `/api/admin/inventory/<id>` | `PUT` | Admin | Update product stock quantity directly |
| `/api/admin/orders` | `GET` | Admin | List all orders with filters |
| `/api/admin/orders/<id>` | `GET` | Admin | Order details & customer information |
| `/api/admin/orders/<id>/status`| `PUT` | Admin | Advance order status (`pending`, `paid`, `shipped`, etc.) |

---

## 7. Testing, Quality Assurance & Security

### 7.1 Security Best Practices Implemented
- **Password Protection:** Passwords are never stored in plaintext; salted hashes are generated via `werkzeug.security.generate_password_hash`.
- **JWT Protection:** State-less JWT tokens authenticated on every restricted endpoint using `@jwt_required()`.
- **Role Verification:** Critical endpoints enforce `@admin_required` decorators checking `User.role == 'admin'`.
- **Environment Confidentiality:** All database URIs, JWT keys, SMTP credentials, and Cashfree API secrets are isolated in `.env` and kept out of version control.
- **CORS Configuration:** Flask-CORS restricts access strictly to allowed frontend origins (`localhost:5173`, `127.0.0.1:5173`, and production `FRONTEND_URL`).

### 7.2 Manual Test Scenarios Performed Individually
1. **User Authentication Flow:**
   - Registration with valid data $\rightarrow$ 201 Created.
   - Registration with duplicate email $\rightarrow$ 409 Conflict.
   - Login with invalid password $\rightarrow$ 401 Unauthorized.
   - Login with valid credentials $\rightarrow$ 200 OK with JWT token.
2. **Product & Inventory Operations:**
   - Catalog fetch with query parameter filtering $\rightarrow$ 200 OK.
   - Admin adding product with valid fields $\rightarrow$ 201 Created.
   - Customer attempting admin-only inventory update $\rightarrow$ 403 Forbidden.
3. **Cart & Stock Integrity:**
   - Adding product with stock $\ge 1$ $\rightarrow$ Successful cart addition.
   - Adding item exceeding available stock $\rightarrow$ 400 Bad Request with stock limit warning.
4. **Payment Gateway Integration:**
   - Order creation $\rightarrow$ Initial order status `pending`.
   - Cashfree session initialization $\rightarrow$ Cashfree order created with valid `payment_session_id`.
   - Mocked/Sandbox payment success verification $\rightarrow$ Order updated to `paid`, inventory decremented, payment record persisted.

---

## 8. Future Enhancements & Scope

1. **Automated Unit & Integration Test Suites:** Integrating `pytest` and `Vitest` for CI/CD test automation.
2. **PostgreSQL / Cloud Database Migration:** Deploying database instances to hosted cloud solutions (e.g., Supabase or AWS RDS).
3. **Automated Invoicing & PDF Receipts:** Dynamic PDF generation and email delivery upon order status transition to `delivered`.
4. **Direct Cloud Media Storage:** Replacing URL string references with Amazon S3 or Cloudinary direct file uploads.
5. **Real-time Order WebSockets:** Live push updates for order status transitions using Socket.IO.
