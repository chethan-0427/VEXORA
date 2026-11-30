# Implementation & Tech Stack Analysis

**Project Title:** VEXORA: Smart E-Commerce & Inventory Management System  
**Project Type:** Individual / Solo Major Project  
**Developer Name:** Chethan S  
**University Seat Number (USN):** 1MJ24CD012  
**College:** MVJ College of Engineering  
**Department:** Computer Science and Engineering – Data Science  
**Project Guide / Faculty:** Not Applicable (No project guide assigned)  
**Submission Guideline:** Elytespark Major Project Guidelines  
**Document:** Implementation & Technology Stack Justification  

---

## 1. Overview of Technology Stack

The VEXORA architecture leverages modern, industry-standard technologies selected to optimize developer efficiency, computational performance, data consistency, and user experience.

| Layer | Technology | Version | Purpose in VEXORA |
| :--- | :--- | :--- | :--- |
| **Frontend Framework** | React.js | `19.3.1` | Declarative UI state management, component tree rendering |
| **Build & Tooling** | Vite | `8.3.6` | Ultra-fast HMR (Hot Module Replacement) and optimized bundling |
| **Styling & UX** | Pure Vanilla CSS | CSS3 | Lightweight, zero-dependency design system with responsive layouts |
| **Payment SDK** | Cashfree Web JS SDK | `@cashfreepayments/cashfree-js` `^1.0.7` | Client-side modal/popup checkout rendering |
| **Backend Framework** | Flask | `3.1.3` | Lightweight, scalable Python micro-framework with Blueprint routing |
| **Database ORM** | Flask-SQLAlchemy / SQLAlchemy | `3.1.1` / `2.1.9` | Object-Relational Mapping, relational integrity, migrations |
| **Authentication** | Flask-JWT-Extended / PyJWT | `4.7.4` / `2.15.1` | Stateless JSON Web Token authentication & claim validation |
| **Security & Hashing** | Werkzeug Security | `3.1.9` | Cryptographic password hashing and verification |
| **Cross-Origin Access** | Flask-CORS | `6.0.5` | Strict Origin header verification between React and Flask |
| **External HTTP** | Requests | `2.34.2` | Communicating with the Cashfree Payment Gateway REST API |
| **Environment Config** | Python-Dotenv | `1.2.4` | Loading runtime configurations safely from `.env` |
| **Database** | SQLite (Dev) / PostgreSQL (Prod) | 3.x | Zero-config relational database for evaluation; SQL standard |

---

## 2. Technology Choices & Justifications

### 2.1 Backend: Python & Flask 3
- **Why Flask?** Unlike opinionated frameworks like Django, Flask provides micro-framework flexibility. For an API-driven architecture, Flask allows precise control over endpoints, HTTP headers, serialization, and middleware without unnecessary boilerplate.
- **Blueprint Modularity:** VEXORA utilizes Flask Blueprints to cleanly separate business concerns (`auth_bp`, `category_bp`, `product_bp`, `cart_bp`, `order_bp`, `payment_bp`, `admin_bp`, `review_bp`, `wishlist_bp`). Each domain owns its logic, ensuring high maintainability, clean modular isolation, and systematic individual development.
- **Werkzeug Security:** Built-in PBKDF2/SHA-256 cryptographic password hashing eliminates the vulnerability of storing plaintext or weakly hashed user credentials.

### 2.2 Relational Data Modeling: SQLAlchemy & SQLite
- **Why Relational (SQL) over NoSQL?** E-commerce systems fundamentally require strict ACID transactions, foreign key constraints (e.g., an `OrderItem` must reference a valid `Order` and `Product`), and transactional integrity (e.g., inventory deduction must be atomic with payment confirmation).
- **SQLAlchemy ORM:** Provides an abstraction layer so business logic interacts with standard Python objects while SQLAlchemy generates optimized SQL queries. It also ensures seamless portability: switching from SQLite in development to PostgreSQL in production only requires altering `DATABASE_URL` in `.env`.
- **SQLite for Project Demonstration:** Self-contained, zero-configuration file-based database that requires no external server setup, making evaluation and demonstration completely painless.

### 2.3 Authentication & Authorization: JWT & Role-Based Access Control
- **Stateless Tokens:** Using `Flask-JWT-Extended`, authenticated sessions are represented via signed JWT tokens passed in the `Authorization: Bearer <token>` header. This eliminates server-side session memory overhead and provides seamless scalability.
- **Role-Based Protection:** Custom decorators verify user claims (e.g., `role == 'admin'`). Regular users can browse, purchase, and review, while administrative functions (stock alteration, order status updates, metrics retrieval) are strictly protected.

### 2.4 Payment Gateway Integration: Cashfree Payments
- **Why Cashfree?** Cashfree provides modern payment APIs tailored for the Indian and global fintech landscape, supporting UPI, credit/debit cards, net banking, and digital wallets.
- **Secure 2-Step Payment Lifecycle:**
  1. *Backend Order Creation & Session ID:* The backend securely requests a payment session from Cashfree's `/pg/orders` endpoint using private API credentials (`CASHFREE_CLIENT_ID` and `CASHFREE_CLIENT_SECRET`).
  2. *Frontend Seamless SDK Rendering:* The React frontend initializes the Cashfree JS SDK using the retrieved session ID to display a secure payment window.
  3. *Verification & Webhook/Endpoint Check:* After payment completion, the backend verifies the status directly with Cashfree's API before transitioning the order to `paid` and decrementing inventory, preventing any client-side tampering.

### 2.5 Frontend: React 19 & Vite 8
- **Why React 19?** React's declarative state model makes managing dynamic shopping carts, live inventory counts, review submission forms, and admin dashboard charts responsive and intuitive.
- **Why Vite?** Replaces legacy Webpack with native ES modules, providing instant server boot, sub-millisecond Hot Module Replacement (HMR), and optimized production builds.
- **Pure CSS Design System:** Instead of heavyweight third-party component libraries that introduce dependency bloat, VEXORA uses custom, responsive CSS (`App.css`, `AdminDashboard.css`). This guarantees clean aesthetics, fast render times, and full visual customization.

---

## 3. Implementation Workflow & Flow of Data

### 3.1 Customer Purchase & Checkout Workflow

```
Customer                    Frontend (React)           Backend (Flask)          Cashfree Gateway
   |                               |                          |                         |
   |--- 1. Selects Product ------->|                          |                         |
   |--- 2. Adds to Cart ---------->|--- POST /api/cart ------>|                         |
   |                               |                          |-- Validates Stock       |
   |                               |<-- 200 OK (Cart Saved) --|                         |
   |                               |                          |                         |
   |--- 3. Clicks Checkout ------->|                          |                         |
   |--- 4. Enters Address -------->|--- POST /api/orders ---->|                         |
   |                               |                          |-- Creates Order Record  |
   |<-- 5. Prompts Payment --------|<-- 201 Created (Order) --|                         |
   |                               |                          |                         |
   |--- 6. Confirms Payment ------>|--- POST /api/payments -->|                         |
   |                               |                          |--- Request Session ---->|
   |                               |                          |<-- Session ID & Token --|
   |                               |<-- Cashfree Session -----|                         |
   |                               |                          |                         |
   |                               |--- Mounts Cashfree SDK ->|                         |
   |--- 7. Completes Payment ----->|                          |                         |
   |    (Card / UPI / NetBanking)  |                          |                         |
   |                               |<-- Payment Done ---------|                         |
   |                               |                          |                         |
   |                               |--- POST /verify -------->|                         |
   |                               |                          |--- Verify with PG ----->|
   |                               |                          |<-- Payment Verified ----|
   |                               |                          |-- Decrements Stock      |
   |                               |                          |-- Status = 'paid'       |
   |                               |<-- Order Complete -------|                         |
   |<-- 8. Displays Confirmation --|                          |                         |
```

### 3.2 Admin Inventory & Fulfillment Workflow

1. **Dashboard Initialization:** Admin logs into VEXORA with administrative credentials. The system verifies `role == 'admin'` and loads `AdminDashboard.jsx`.
2. **Metrics Fetch:** Admin component dispatches parallel GET requests to `/api/admin/dashboard`, `/api/admin/inventory`, `/api/admin/low-stock`, and `/api/admin/orders`.
3. **Stock Management:** Admin alters stock values for any product; backend validates input and writes updates to the database immediately.
4. **Order Status Progression:** Admin updates status from `paid` to `shipped` and `delivered`.

---

## 4. Setup, Configuration & Deployment Guidelines

### 4.1 Prerequisites
- **Python:** 3.10+ (Codebase tested on Python 3.13)
- **Node.js:** v18.x or v20.x+
- **npm:** v9.x or v10.x+
- **Git:** 2.x+

### 4.2 Backend Environment Setup
1. Navigate to the backend directory:
   ```bash
   cd backend
   ```
2. Create and activate a virtual environment:
   ```bash
   # Windows (PowerShell)
   python -m venv venv
   .\venv\Scripts\Activate.ps1

   # Linux / macOS
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Configure environment variables:
   ```bash
   cp .env.example .env
   ```
   *Edit `.env` to set your desired `SECRET_KEY`, `JWT_SECRET_KEY`, and Cashfree Sandbox credentials.*
5. Run the backend service:
   ```bash
   python app.py
   ```
   *Backend runs on `http://127.0.0.1:5000` by default.*

### 4.3 Frontend Environment Setup
1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```
2. Install npm packages:
   ```bash
   npm install
   ```
3. Start the Vite development server:
   ```bash
   npm run dev
   ```
   *Frontend opens at `http://localhost:5173`.*
