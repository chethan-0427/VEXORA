# VEXORA — Project Screenshots & Results Guide

**Project Title:** VEXORA: Smart E-Commerce & Inventory Management System  
**Project Type:** Individual / Solo Major Project  
**Developer Name:** Chethan S  
**University Seat Number (USN):** 1MJ24CD012  
**College:** MVJ College of Engineering  
**Department:** Computer Science and Engineering – Data Science  
**Project Guide / Faculty:** Not Applicable (No project guide assigned)  
**Submission Guideline:** Elytespark Major Project Guidelines  
**Verification Status:** All 27 application screenshots have been captured from the live running VEXORA full-stack application and verified.  

> **Directory:** `docs/screenshots/` (All 27 PNG screenshots captured and verified)

---

## Table of Contents
1. [Customer Storefront & Catalog](#1-customer-storefront--catalog)
2. [Product Details & Customer Reviews](#2-product-details--customer-reviews)
3. [User Authentication & Profile](#3-user-authentication--profile)
4. [Shopping Cart & Wishlist](#4-shopping-cart--wishlist)
5. [Cashfree Checkout & Payment Verification](#5-cashfree-checkout--payment-verification)
6. [Admin Executive Dashboard](#6-admin-executive-dashboard)
7. [Inventory & Category Management](#7-inventory--category-management)
8. [Order Management & Fulfillment](#8-order-management--fulfillment)
9. [Server Terminals & Build Logs](#9-server-terminals--build-logs)
10. [REST API Testing & Verification](#10-rest-api-testing--verification)

---

## 1. Customer Storefront & Catalog

### 1.1 Landing Page & Hero Section
*Description:* The main hero banner showcasing promotional products, navigation bar, search bar, and primary category shortcuts.

![Landing Page & Hero Section](screenshots/01_storefront_hero.png)
*(Verified: Captured from live application at `docs/screenshots/01_storefront_hero.png`)*

---

### 1.2 Product Grid & Category Filtering
*Description:* The dynamic product grid displaying product cards, pricing, category badges, stock indicators, and category tabs (Mobiles, Electronics, Laptops, Fashion, etc.).

![Product Grid & Filtering](screenshots/02_product_grid_filtering.png)
*(Verified: Captured from live application at `docs/screenshots/02_product_grid_filtering.png`)*

---

### 1.3 Real-Time Search Results
*Description:* Instant search query results filtering items matching keywords across title and description.

![Product Search Results](screenshots/03_search_results.png)
*(Verified: Captured from live application at `docs/screenshots/03_search_results.png`)*

---

## 2. Product Details & Customer Reviews

### 2.1 Product Details Modal & Multi-Image Gallery
*Description:* In-depth view of a selected product displaying high-resolution image gallery, SKU, price, stock availability, and "Add to Cart" / "Buy Now" controls.

![Product Details Modal](screenshots/04_product_details_modal.png)
*(Verified: Captured from live application at `docs/screenshots/04_product_details_modal.png`)*

---

### 2.2 Customer Rating & Review Section
*Description:* Aggregated average rating (stars), review breakdown, and list of customer testimonials with timestamp and author names.

![Product Reviews Section](screenshots/05_customer_reviews.png)
*(Verified: Captured from live application at `docs/screenshots/05_customer_reviews.png`)*

---

### 2.3 Submitting a Review
*Description:* Review submission form where an authenticated user enters a 1–5 star rating and comment.

![Submit Review Form](screenshots/06_submit_review_form.png)
*(Verified: Captured from live application at `docs/screenshots/06_submit_review_form.png`)*

---

## 3. User Authentication & Profile

### 3.1 Customer Login Modal
*Description:* Secure modal for customer authentication via email and password, with links for registration and password recovery.

![User Login Modal](screenshots/07_login_modal.png)
*(Verified: Captured from live application at `docs/screenshots/07_login_modal.png`)*

---

### 3.2 Registration Form
*Description:* New customer registration capturing full name, email address, phone number, and password.

![User Registration Form](screenshots/08_register_modal.png)
*(Verified: Captured from live application at `docs/screenshots/08_register_modal.png`)*

---

### 3.3 Customer Profile & Order History
*Description:* User profile drawer/modal displaying personal details, phone number, saved addresses, and previous order history with order statuses.

![Customer Profile & History](screenshots/09_customer_profile.png)
*(Verified: Captured from live application at `docs/screenshots/09_customer_profile.png`)*

---

## 4. Shopping Cart & Wishlist

### 4.1 Shopping Cart Drawer
*Description:* The interactive shopping cart drawer showing added items, unit prices, quantity increment/decrement controls, subtotal, and "Proceed to Checkout" button.

![Shopping Cart Drawer](screenshots/10_cart_drawer.png)
*(Verified: Captured from live application at `docs/screenshots/10_cart_drawer.png`)*

---

### 4.2 Wishlist Drawer / Saved Items
*Description:* Wishlist view displaying saved favorite products with quick "Move to Cart" or "Remove" options.

![Wishlist View](screenshots/11_wishlist_drawer.png)
*(Verified: Captured from live application at `docs/screenshots/11_wishlist_drawer.png`)*

---

## 5. Cashfree Checkout & Payment Verification Flow

### 5.1 Checkout & Shipping Address Input
*Description:* Checkout modal prompting the customer for shipping address and phone number before initiating the payment gateway session.

![Checkout Address Form](screenshots/12_checkout_address.png)
*(Verified: Captured from live application at `docs/screenshots/12_checkout_address.png`)*

---

### 5.2 Cashfree Payment Redirect
*Description:* Seamless redirect handshake from VEXORA checkout to the Cashfree Sandbox secure checkout gateway with session token.

![Cashfree Payment Redirect](screenshots/13a_cashfree_payment_redirect.png)
*(Verified: Captured from live application at `docs/screenshots/13a_cashfree_payment_redirect.png`)*

---

### 5.3 Cashfree Payment Methods
*Description:* Genuine Cashfree Sandbox checkout page displaying available test payment methods: UPI, Net Banking, QR, and Test Wallet.

![Cashfree Payment Methods](screenshots/13b_cashfree_payment_methods.png)
*(Verified: Captured from live application at `docs/screenshots/13b_cashfree_payment_methods.png` / `docs/screenshots/13_cashfree_payment_modal.png`)*

---

### 5.4 Cashfree Payment Selection & Simulator
*Description:* Cashfree Payment Gateway simulator page with selected payment method, phone number verification, and OTP challenge screen.

![Cashfree Payment Selection](screenshots/13c_cashfree_payment_selection.png)
*(Verified: Captured from live application at `docs/screenshots/13c_cashfree_payment_selection.png`)*

---

### 5.5 Cashfree Sandbox Successful Payment Simulation
*Description:* Cashfree Sandbox simulation confirmation showing test OTP verification and SUCCESS simulation state triggered.

![Cashfree Successful Payment](screenshots/13d_cashfree_payment_success.png)
*(Verified: Captured from live application at `docs/screenshots/13d_cashfree_payment_success.png`)*

---

### 5.6 VEXORA Payment Success Confirmation
*Description:* Browser returning to VEXORA after successful backend cryptographic verification (`/api/payments/{order_id}/verify`), rendering the confirmed Order Number and success confirmation.

![Order Payment Success](screenshots/14_order_success.png)
*(Verified: Captured from live application at `docs/screenshots/14_order_success.png`)*

---

### 5.7 VEXORA Updated Order in Customer Orders
*Description:* Customer "My Orders" interface showing the newly completed order with updated payment status (`paid`) and order status (`processing`).

![VEXORA Updated Order](screenshots/14b_vexora_updated_order.png)
*(Verified: Captured from live application at `docs/screenshots/14b_vexora_updated_order.png`)*

---

## 6. Admin Executive Dashboard

### 6.1 Admin Analytics & KPI Metrics
*Description:* Executive dashboard showing summary cards: Total Revenue (₹), Total Completed Orders, Registered Customers, Active Catalog Products, and Low Stock Alerts.

![Admin Overview Dashboard](screenshots/15_admin_dashboard_overview.png)
*(Verified: Captured from live application at `docs/screenshots/15_admin_dashboard_overview.png`)*

---

### 6.2 Low Stock Alert Panel
*Description:* Automated alert table highlighting products whose stock has dropped below minimum threshold levels ($\le 5$ units).

![Low Stock Alerts](screenshots/16_admin_low_stock.png)
*(Verified: Captured from live application at `docs/screenshots/16_admin_low_stock.png`)*

---

## 7. Inventory & Category Management

### 7.1 Inventory Table & Live Stock Editor
*Description:* Complete inventory list displaying SKU, product title, category, price, and current stock with instant update buttons.

![Inventory Stock Management](screenshots/17_admin_inventory_list.png)
*(Verified: Captured from live application at `docs/screenshots/17_admin_inventory_list.png`)*

---

### 7.2 Add / Edit Product Modal
*Description:* Admin modal for creating or updating a product, specifying name, category, SKU, price, stock, primary image URL, and secondary image URLs.

![Add Edit Product Form](screenshots/18_admin_product_form.png)
*(Verified: Captured from live application at `docs/screenshots/18_admin_product_form.png`)*

---

### 7.3 Category Management Panel
*Description:* Interface for creating, viewing, and modifying product categories and descriptions.

![Category Management](screenshots/19_admin_category_management.png)
*(Verified: Captured from live application at `docs/screenshots/19_admin_category_management.png`)*

---

## 8. Order Management & Fulfillment

### 8.1 Admin Orders List
*Description:* Table of all customer orders displaying order ID, customer name, date, total amount, payment status, and order status.

![Admin Orders Table](screenshots/20_admin_orders_list.png)
*(Verified: Captured from live application at `docs/screenshots/20_admin_orders_list.png`)*

---

### 8.2 Order Status Workflow Progression
*Description:* Changing order status through the fulfillment pipeline (`pending` $\rightarrow$ `paid` $\rightarrow$ `shipped` $\rightarrow$ `delivered`).

![Order Status Update](screenshots/21_admin_order_status_update.png)
*(Verified: Captured from live application at `docs/screenshots/21_admin_order_status_update.png`)*

---

### 8.3 Customer Directory
*Description:* List of registered users, their contact info, verification status, and registration date.

![Customer Directory](screenshots/22_admin_customer_directory.png)
*(Verified: Captured from live application at `docs/screenshots/22_admin_customer_directory.png`)*

---

## 9. Server Terminals & Build Logs

### 9.1 Backend Flask Server Startup
*Description:* PowerShell / Terminal log showing Flask starting on `http://127.0.0.1:5000` and database connection initialization.

![Flask Server Terminal](screenshots/23_flask_server_terminal.png)
*(Verified: Captured from live application at `docs/screenshots/23_flask_server_terminal.png`)*

---

### 9.2 Frontend Vite Dev Server Startup
*Description:* Terminal showing Vite startup on `http://localhost:5173` with network URLs and fast HMR ready.

![Vite Server Terminal](screenshots/24_vite_server_terminal.png)
*(Verified: Captured from live application at `docs/screenshots/24_vite_server_terminal.png`)*

---

## 10. REST API Testing & Verification

### 10.1 API Health & Welcome Endpoint
*Description:* Browser / Postman response for `GET /` and `GET /api/health` returning JSON confirmation.

![API Health Check Response](screenshots/25_api_health_check.png)
*(Verified: Captured from live application at `docs/screenshots/25_api_health_check.png`)*

---

### 10.2 JWT Authentication & Token Issuance
*Description:* Postman / ThunderClient response for `POST /api/auth/login` returning JWT bearer token.

![Auth Login API Response](screenshots/26_api_auth_token.png)
*(Verified: Captured from live application at `docs/screenshots/26_api_auth_token.png`)*

---

### 10.3 Cashfree Payment Verification Response
*Description:* API response for `POST /api/payments/<order_id>/verify` demonstrating successful verification and order update.

![Payment Verify API Response](screenshots/27_api_payment_verify.png)
*(Verified: Captured from live application at `docs/screenshots/27_api_payment_verify.png`)*
