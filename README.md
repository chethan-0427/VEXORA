# VEXORA: Smart E-Commerce & Inventory Management System

**Project Type:** Individual / Solo Major Project  
**Submission Guideline:** Elytespark Major Project Guidelines  
**Academic Batch / Cycle:** 2025 – 2026  

[![Project Status](https://img.shields.io/badge/Status-Completed%20%2F%20Submission%20Ready-success.svg)](#)
[![Project Type](https://img.shields.io/badge/Project%20Type-Individual%20%2F%20Solo%20Major%20Project-brightgreen.svg)](#)
[![Python Version](https://img.shields.io/badge/Python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-blue.svg)](https://python.org)
[![Backend Framework](https://img.shields.io/badge/Backend-Flask%203.1-orange.svg)](https://flask.palletsprojects.com/)
[![Frontend Framework](https://img.shields.io/badge/Frontend-React%2019%20%2B%20Vite-61dafb.svg)](https://react.dev)
[![Payment Gateway](https://img.shields.io/badge/Payments-Cashfree%20PG-purple.svg)](https://www.cashfree.com/)
[![Database](https://img.shields.io/badge/Database-SQLite%20%2F%20SQLAlchemy-lightgrey.svg)](https://www.sqlite.org/)

**VEXORA** is a full-stack, enterprise-grade e-commerce platform and inventory management system designed and developed entirely as an **Individual / Solo Major Project**.

The platform bridges modern consumer shopping experiences with backend inventory controls, role-based administrative dashboards, dynamic product reviews, wishlists, and payments powered by the **Cashfree Payment Gateway**.

---

## 📑 Project Documentation Index

All formal project documentation reports required for evaluation are located in the [`docs/`](docs/) directory:

- 📘 **[Full Project Documentation Report (docs/PROJECT_DOCUMENTATION.md)](docs/PROJECT_DOCUMENTATION.md)**: Problem statement, solo development methodology, high-level architecture, complete entity relationship schema, module breakdowns, REST API reference tables, and security details.
- ⚙️ **[Implementation & Technology Stack Guide (docs/IMPLEMENTATION_AND_TECH_STACK.md)](docs/IMPLEMENTATION_AND_TECH_STACK.md)**: In-depth technical justifications for Flask, React 19, SQLite/PostgreSQL, JWT, Cashfree PG, and the end-to-end payment workflow.
- 📸 **[Screenshots & Results Guide (docs/SCREENSHOTS.md)](docs/SCREENSHOTS.md)**: Structured catalog and image placeholders for all 27 key screens, user workflows, admin views, terminal logs, and API verifications.

---

## 👤 Developer Information

> **Academic Submission Statement:** This major project is an individual / solo work completed end-to-end by the sole developer below. I independently planned, designed, developed, implemented, tested, and documented the complete VEXORA system.

| Parameter | Details |
| :--- | :--- |
| **Developer Name** | Chethan S |
| **University Seat Number (USN)** | 1MJ24CD012 |
| **College** | MVJ College of Engineering |
| **Department** | Computer Science and Engineering – Data Science |
| **Project Guide / Faculty** | Not Applicable (No project guide assigned) |
| **Project Role** | Sole Full-Stack Architect & Developer |

### Individual Module Implementation & Ownership

All architecture, business logic, user interfaces, database entities, and external integrations in VEXORA were implemented by the individual developer:

- **React Frontend and UI:** Architected a modular single-page application (SPA) using React 19 and Vite with a custom, zero-dependency Vanilla CSS design system, responsive product grids, category shortcuts, detail modals, and hero banners.
- **Flask Backend and REST APIs:** Built a scalable Python backend structured into 9 modular Flask Blueprints (`auth`, `product`, `category`, `cart`, `order`, `payment`, `review`, `wishlist`, `admin`) exposing 35+ RESTful endpoints.
- **Database Models and Integration:** Designed and implemented 11 relational SQLAlchemy data models with foreign key constraints, cascade delete behaviors, and timestamps using SQLite for rapid evaluation and a clear path to PostgreSQL.
- **Authentication and Authorization:** Developed stateless JSON Web Token (JWT) issuance, PBKDF2/SHA-256 cryptographic password hashing with Werkzeug, role-based access decorators (`@admin_required`), and CORS origin controls.
- **Product Catalogue, Cart and Wishlist:** Implemented dynamic keyword search, category filtering, real-time stock availability verification, persistent shopping cart operations, and user wishlist collections.
- **Order Management:** Built end-to-end order placement workflows, automated unique order number generation, status lifecycle transitions (`pending` $\rightarrow$ `paid` $\rightarrow$ `shipped` $\rightarrow$ `delivered` $\rightarrow$ `cancelled`), and cancellation guards.
- **Cashfree Payment Gateway Integration:** Implemented the secure 2-step payment lifecycle with Cashfree Payments API (v2025-01-01), client-side modal checkout rendering via `@cashfreepayments/cashfree-js`, backend status verification, and automated inventory deduction upon payment confirmation.
- **Admin Dashboard and Inventory Management:** Developed an executive administration dashboard (`AdminDashboard.jsx`) featuring live business KPI cards, automated low-stock warnings ($\le 5$ units), inline inventory/stock editor, customer directory, and order fulfillment status updates.
- **Testing, Debugging and Documentation:** Conducted end-to-end API verification, manual test cases across authentication, cart, order, and payment flows, and authored the comprehensive Elytespark-compliant project documentation.

---

## 🛠️ Technology Stack Summary

### Frontend Architecture
- **Framework:** React 19 (`^19.3.1`)
- **Build Tool:** Vite 8 (`^8.3.6`)
- **Styling:** Modular Pure Vanilla CSS (`App.css`, `AdminDashboard.css`)
- **Payment Integration:** `@cashfreepayments/cashfree-js` (`^1.0.7`)

### Backend Architecture
- **Language:** Python 3.10+ (Tested on Python 3.13)
- **Framework:** Flask 3 (`3.1.3`)
- **ORM & Data Layer:** Flask-SQLAlchemy (`3.1.1`) / SQLAlchemy (`2.1.9`)
- **Security & Tokens:** Flask-JWT-Extended (`4.7.4`), PyJWT (`2.15.1`), Werkzeug Security (`3.1.9`)
- **CORS Handling:** Flask-CORS (`6.0.5`)
- **HTTP Client:** Requests (`2.34.2`) for Cashfree PG interactions
- **Email/SMTP:** Python standard library `smtplib` / `email.message`

### Database
- **Development/Evaluation:** SQLite 3 (stored locally in `backend/instance/vexora.db`)
- **Production Ready:** PostgreSQL / MySQL compatible via SQLAlchemy connection strings

---

## 📁 Repository Folder Structure

```
VEXORA/
├── .gitignore                      # Comprehensive Git exclusion rules
├── README.md                       # Master project overview & guide
├── docs/                           # Formal major project documentation
│   ├── PROJECT_DOCUMENTATION.md    # Detailed project report
│   ├── IMPLEMENTATION_AND_TECH_STACK.md # Tech stack & design justification
│   ├── SCREENSHOTS.md              # Screenshot submission placeholders
│   └── screenshots/                # Image drop folder (01_*.png to 27_*.png)
│       └── README.md
├── backend/                        # Flask RESTful API service
│   ├── .env.example                # Sample environment template (safe)
│   ├── app.py                      # Flask application factory & entrypoint
│   ├── config.py                   # Centralized configuration class
│   ├── extensions.py               # Extension instances (db, jwt, cors)
│   ├── requirements.txt            # Python dependencies
│   ├── models/
│   │   └── __init__.py             # 11 relational SQLAlchemy data models
│   ├── routes/                     # Modular Flask Blueprints
│   │   ├── admin.py                # Admin dashboard & inventory endpoints
│   │   ├── auth.py                 # JWT login, register, profile, reset
│   │   ├── cart.py                 # Cart items and calculations
│   │   ├── category.py             # Category CRUD operations
│   │   ├── order.py                # Order placement, tracking, cancel
│   │   ├── payment.py              # Cashfree session & verification
│   │   ├── product.py              # Product catalog & multi-image
│   │   ├── review.py               # Customer reviews and ratings
│   │   └── wishlist.py             # User wishlist favorites
│   └── instance/                   # SQLite database storage (gitignored)
└── frontend/                       # React 19 + Vite client application
    ├── index.html                  # HTML entry template
    ├── package.json                # Frontend package dependencies & scripts
    ├── vite.config.js              # Vite server & bundler settings
    ├── public/                     # Static icons & vectors
    └── src/
        ├── main.jsx                # React root mount
        ├── App.jsx                 # Customer storefront application
        ├── App.css                 # Storefront design stylesheet
        ├── AdminDashboard.jsx      # Admin executive portal component
        ├── AdminDashboard.css      # Admin styling & dashboard layout
        ├── api.js                  # Centralized API base URL config
        └── assets/                 # Brand assets & hero banners
```

---

## ⚡ Quick Start & Local Setup

### 1. Prerequisites
Ensure the following tools are installed:
- [Python 3.10+](https://www.python.org/downloads/)
- [Node.js v18+ & npm](https://nodejs.org/)
- [Git](https://git-scm.com/)

---

### 2. Backend Setup
1. Open a terminal and enter the `backend` directory:
   ```bash
   cd backend
   ```
2. Create and activate a Python virtual environment:
   ```bash
   # Windows (PowerShell)
   python -m venv venv
   .\venv\Scripts\Activate.ps1

   # Linux / macOS
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install required Python packages:
   ```bash
   pip install -r requirements.txt
   ```
4. Create your local environment file:
   ```bash
   # Windows (PowerShell)
   Copy-Item .env.example .env

   # Linux / macOS
   cp .env.example .env
   ```
5. *(Optional)* Update `.env` with your preferred JWT secret and Cashfree Sandbox keys. The default SQLite configuration works out-of-the-box.
6. Start the Flask backend server:
   ```bash
   python app.py
   ```
   *The backend will run at `http://127.0.0.1:5000` (Health check at `http://127.0.0.1:5000/api/health`).*

---

### 3. Frontend Setup
1. In a separate terminal, enter the `frontend` directory:
   ```bash
   cd frontend
   ```
2. Install npm dependencies:
   ```bash
   npm install
   ```
3. Launch the Vite development server:
   ```bash
   npm run dev
   ```
4. Open your browser and navigate to:
   ```
   http://localhost:5173
   ```

---

## 🌿 Structured Git Branching Workflow

This project adheres to professional version control practices using a structured multi-branch workflow tailored for modular solo development:

```
    [feature/backend-api] ---------\
    [feature/frontend] -------------\
    [feature/documentation] ---------> [develop] ---------> [main] (Submission Ready)
```

- **`main`**: The pristine, stable branch containing the final submission codebase, verified documentation, and clean configuration.
- **`develop`**: The primary integration branch where feature modules are consolidated and tested together.
- **`feature/backend-api`**: Dedicated branch containing backend services, blueprints, and data models.
- **`feature/frontend`**: Dedicated branch containing the React storefront, Admin dashboard, and CSS.
- **`feature/documentation`**: Dedicated branch containing project documentation reports and screenshot guides.

---

## ✅ Major Project Final Submission Checklist

- [x] Complete, bug-free full-stack source code (Flask backend + React frontend).
- [x] Secure environment configuration (`.gitignore` protects secrets, `.env.example` provided).
- [x] Database schema initialized with 11 relational entities and cascade constraints.
- [x] Complete REST API endpoints for store, admin, cart, and payment operations.
- [x] Cashfree Payment Gateway integration (Session generation $\rightarrow$ SDK $\rightarrow$ Verification).
- [x] Formal Project Documentation (`docs/PROJECT_DOCUMENTATION.md`).
- [x] Technology Stack Justification Report (`docs/IMPLEMENTATION_AND_TECH_STACK.md`).
- [x] Structured Screenshots Guide with 27 designated placeholders (`docs/SCREENSHOTS.md`).
- [x] Screenshots captured and saved into `docs/screenshots/` (All 27 required screenshots plus complete Cashfree Sandbox payment flow captured and verified).
- [x] Student and academic information (Chethan S, 1MJ24CD012, MVJCE CSE-DS) confirmed.
