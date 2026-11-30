import os
import base64
from playwright.sync_api import sync_playwright

output_pdf = os.path.abspath("Project_Report/VEXORA_Final_Project_Report.pdf")
report_dir = os.path.abspath("Project_Report")

def get_b64_image(rel_path):
    full_path = os.path.join(report_dir, rel_path)
    if os.path.exists(full_path):
        with open(full_path, "rb") as f:
            data = base64.b64encode(f.read()).decode("utf-8")
            ext = os.path.splitext(full_path)[1].lower().replace(".", "")
            if ext == "jpg": ext = "jpeg"
            return f"data:image/{ext};base64,{data}"
    return ""

img_arch = get_b64_image("diagrams/architecture_diagram.png")
img_er = get_b64_image("diagrams/er_diagram.png")
img_seq = get_b64_image("diagrams/payment_flow_diagram.png")

# Screenshots in Chapter 7 with exact Figure 7.x numbering
shots_data = [
    ("VEXORA_Screenshots/01_live_homepage_hero.png", "Figure 7.1: VEXORA Live Storefront Homepage", "Hero banner, brand identity, real-time search bar, category navigation chips, and responsive header."),
    ("VEXORA_Screenshots/02_live_product_catalogue.png", "Figure 7.2: Live Product Catalogue Grid", "Dynamic product grid displaying products loaded directly from the Render-managed PostgreSQL database with live pricing and stock levels."),
    ("VEXORA_Screenshots/03_live_product_search_filter.png", "Figure 7.3: Instant Search & Keyword Filtering", "Client-side substring search filtering active catalog products for keyword 'MacBook' dynamically without full page reload."),
    ("VEXORA_Screenshots/04_live_product_details_modal.png", "Figure 7.4: Product Specifications & Detail Modal", "Interactive modal displaying full technical specifications, SKU codes, pricing, stock levels, and Buy Now / Add to Cart action buttons."),
    ("VEXORA_Screenshots/05_live_customer_reviews.png", "Figure 7.5: Customer Reviews & Rating Section", "Customer review cards showing star ratings, timestamps, and interactive submission form."),
    ("VEXORA_Screenshots/06_live_login_modal.png", "Figure 7.6: Authentication & Sign-In Interface", "Stateless JWT authentication modal supporting customer and administrator login with input validation."),
    ("VEXORA_Screenshots/07_live_register_modal.png", "Figure 7.7: New Customer Registration Form", "Customer account creation form with phone and email uniqueness validation."),
    ("VEXORA_Screenshots/08_live_customer_profile.png", "Figure 7.8: Customer Profile Drawer", "Slide-out profile drawer displaying saved customer contact details, phone number, and address."),
    ("VEXORA_Screenshots/09_live_cart_drawer.png", "Figure 7.9: Interactive Shopping Cart Drawer", "Cart drawer showing itemized selections, dynamic quantity counters, unit prices, and checkout trigger."),
    ("VEXORA_Screenshots/10_live_wishlist_drawer.png", "Figure 7.10: Customer Wishlist Collection", "Wishlist drawer allowing users to bookmark favorite items with quick add-to-cart functionality."),
    ("VEXORA_Screenshots/11_live_checkout_modal.png", "Figure 7.11: Checkout & Shipping Address Input", "Order checkout modal capturing delivery address and customer contact before initiating gateway handshake."),
    ("VEXORA_Screenshots/19_live_cashfree_sandbox_methods.png", "Figure 7.12: Cashfree Sandbox Payment Interface", "Genuine Cashfree hosted checkout page rendering available payment methods (Test Wallet, UPI, Cards, Net Banking)."),
    ("VEXORA_Screenshots/20_live_cashfree_simulation_success.png", "Figure 7.13: Cashfree Sandbox OTP & Success Simulation", "Cashfree payment simulator interface verifying test OTP '111000' and SUCCESS transaction state."),
    ("VEXORA_Screenshots/21_live_order_success_confirmation.png", "Figure 7.14: VEXORA Order Confirmation Screen", "Post-payment verification banner confirming order number, payment reference ID, and success confirmation."),
    ("VEXORA_Screenshots/12_live_orders_history.png", "Figure 7.15: Customer Orders History View", "Customer order history table displaying placed orders, payment status ('paid'), and order fulfillment stage."),
    ("VEXORA_Screenshots/13_live_admin_dashboard_kpis.png", "Figure 7.16: Executive Admin Analytics Dashboard", "Administrative KPI dashboard displaying store revenue (₹), total orders, registered customer counts, and stock alerts."),
    ("VEXORA_Screenshots/14_live_admin_inventory_management.png", "Figure 7.17: Admin Inventory & Stock Management", "Inventory control table featuring inline stock adjusters, product catalog forms, and category taxonomies."),
    ("VEXORA_Screenshots/15_live_admin_orders_management.png", "Figure 7.18: Admin Order Fulfillment Workflow", "Admin order tracking panel enabling status progression (pending → processing → shipped → delivered)."),
    ("VEXORA_Screenshots/16_live_admin_customer_directory.png", "Figure 7.19: Admin Registered Customer Directory", "Directory table listing registered users, email addresses, contact numbers, and account registration dates."),
    ("VEXORA_Screenshots/17_live_mobile_responsive_view.png", "Figure 7.20: Mobile Responsive Viewport (390×844)", "Demonstrates mobile responsiveness with adaptive flex grids, collapsible menus, and touch targets."),
    ("VEXORA_Screenshots/18_live_backend_health_api.png", "Figure 7.21: Production Backend Health Check API", "Live JSON response from https://vexora-api-xy1g.onrender.com/api/health confirming operational status.")
]

rendered_shots_html = ""
for rel_path, caption, explanation in shots_data:
    b64 = get_b64_image(rel_path)
    if b64:
        rendered_shots_html += f"""
        <div class="figure-block page-break-inside-avoid">
            <img src="{b64}" alt="{caption}" class="report-screenshot" />
            <div class="figure-caption">{caption}</div>
            <div class="figure-desc">{explanation}</div>
        </div>
        """

html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>VEXORA Major Project Report</title>
<style>
    @page {{
        size: A4;
        margin: 25mm 20mm 25mm 20mm;
    }}
    body {{
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
        font-size: 10.5pt;
        line-height: 1.6;
        color: #1e293b;
        margin: 0;
        padding: 0;
    }}
    .page-break {{
        page-break-before: always;
    }}
    .page-break-inside-avoid {{
        page-break-inside: avoid;
    }}
    h1.chapter-title {{
        font-size: 18pt;
        font-weight: 800;
        color: #0f172a;
        border-bottom: 2.5px solid #2563eb;
        padding-bottom: 6px;
        margin-top: 0;
        margin-bottom: 18px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }}
    h2.section-title {{
        font-size: 13pt;
        font-weight: 700;
        color: #1e40af;
        margin-top: 22px;
        margin-bottom: 10px;
        border-bottom: 1px solid #e2e8f0;
        padding-bottom: 4px;
    }}
    h3.sub-section-title {{
        font-size: 11pt;
        font-weight: 700;
        color: #334155;
        margin-top: 14px;
        margin-bottom: 6px;
    }}
    p {{
        margin-top: 0;
        margin-bottom: 12px;
        text-align: justify;
    }}
    ul, ol {{
        margin-top: 0;
        margin-bottom: 12px;
        padding-left: 24px;
    }}
    li {{
        margin-bottom: 6px;
        text-align: justify;
    }}
    code {{
        font-family: Consolas, "Courier New", monospace;
        font-size: 9pt;
        background: #f1f5f9;
        color: #0f172a;
        padding: 2px 5px;
        border-radius: 4px;
        border: 1px solid #e2e8f0;
    }}
    table.report-table {{
        width: 100%;
        border-collapse: collapse;
        margin-top: 10px;
        margin-bottom: 18px;
        font-size: 8.5pt;
    }}
    table.report-table th {{
        background-color: #1e293b;
        color: #ffffff;
        font-weight: 700;
        text-align: left;
        padding: 8px 10px;
        border: 1px solid #0f172a;
    }}
    table.report-table td {{
        padding: 7px 10px;
        border: 1px solid #cbd5e1;
        vertical-align: top;
    }}
    table.report-table tr:nth-child(even) td {{
        background-color: #f8fafc;
    }}
    .badge-pass {{
        background: #dcfce7;
        color: #15803d;
        font-weight: 700;
        padding: 2px 6px;
        border-radius: 4px;
        display: inline-block;
    }}
    .method-get {{ color: #1d4ed8; font-weight: 700; }}
    .method-post {{ color: #15803d; font-weight: 700; }}
    .method-put {{ color: #b45309; font-weight: 700; }}
    .method-delete {{ color: #b91c1c; font-weight: 700; }}

    .figure-block {{
        text-align: center;
        margin-top: 18px;
        margin-bottom: 22px;
    }}
    .figure-block img {{
        max-width: 95%;
        height: auto;
        border-radius: 6px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.08);
        border: 1px solid #cbd5e1;
    }}
    .report-screenshot {{
        max-width: 92% !important;
        border: 1px solid #94a3b8;
    }}
    .figure-caption {{
        font-size: 9pt;
        font-weight: 700;
        color: #0f172a;
        margin-top: 6px;
    }}
    .figure-desc {{
        font-size: 8pt;
        font-style: italic;
        color: #64748b;
        margin-top: 2px;
    }}
    .info-card {{
        background-color: #eff6ff;
        border-left: 4px solid #2563eb;
        padding: 12px 16px;
        margin-top: 12px;
        margin-bottom: 16px;
        border-radius: 0 6px 6px 0;
        font-size: 9.5pt;
    }}
    .cover-container {{
        text-align: center;
        padding-top: 25px;
    }}
    .cover-univ {{
        font-size: 13pt;
        font-weight: 800;
        color: #1e293b;
        letter-spacing: 0.8px;
        margin-bottom: 6px;
    }}
    .cover-sub-univ {{
        font-size: 10pt;
        color: #64748b;
        margin-bottom: 35px;
    }}
    .cover-report-tag {{
        font-size: 11pt;
        font-weight: 700;
        color: #64748b;
        letter-spacing: 1px;
        margin-bottom: 12px;
    }}
    .cover-brand {{
        font-size: 38pt;
        font-weight: 900;
        color: #2563eb;
        letter-spacing: 2px;
        margin-bottom: 6px;
    }}
    .cover-proj-title {{
        font-size: 13.5pt;
        font-weight: 600;
        color: #334155;
        max-width: 82%;
        margin: 0 auto 35px auto;
        line-height: 1.4;
    }}
    .cover-degree {{
        font-size: 10pt;
        font-weight: 700;
        color: #475569;
        margin-bottom: 45px;
        line-height: 1.5;
    }}
    .cover-meta-table {{
        width: 100%;
        border-collapse: collapse;
        margin-top: 15px;
        margin-bottom: 35px;
    }}
    .cover-meta-table td {{
        border: none;
        padding: 6px;
        vertical-align: top;
        font-size: 10pt;
    }}
    .cover-college {{
        font-size: 10.5pt;
        font-weight: 800;
        color: #0f172a;
        line-height: 1.5;
    }}
    a {{
        color: #2563eb;
        text-decoration: underline;
    }}
</style>
</head>
<body>

<!-- ========================================================= -->
<!-- COVER PAGE -->
<!-- ========================================================= -->
<div class="cover-container">
    <div class="cover-univ">VISVESVARAYA TECHNOLOGICAL UNIVERSITY</div>
    <div class="cover-sub-univ">“Jnana Sangama”, Belagavi - 590018, Karnataka, India</div>
    
    <div class="cover-report-tag">A MAJOR PROJECT REPORT ON</div>
    
    <div class="cover-brand">VEXORA</div>
    <div class="cover-proj-title">Smart E-Commerce & Real-Time Inventory Management System with Cashfree Sandbox Payment Gateway Integration</div>
    
    <div class="cover-degree">
        Submitted in partial fulfillment of the requirements for the award of degree of<br>
        <strong>BACHELOR OF ENGINEERING</strong><br>
        IN<br>
        <strong>COMPUTER SCIENCE AND ENGINEERING (DATA SCIENCE)</strong>
    </div>

    <table class="cover-meta-table">
        <tr>
            <td style="text-align: left; width: 50%;">
                <strong>Submitted By:</strong><br>
                <span style="font-size: 12pt; font-weight: 800; color: #2563eb;">CHETHAN S</span><br>
                <strong>USN: 1MJ24CD012</strong><br>
                Department of CSE (Data Science)<br>
                MVJ College of Engineering
            </td>
            <td style="text-align: right; width: 50%;">
                <strong>Project Guide:</strong><br>
                Name: _______________________________<br>
                Designation: ________________________<br>
                Department of CSE (Data Science)<br>
                MVJ College of Engineering
            </td>
        </tr>
    </table>

    <div style="margin-top: 30px;" class="cover-college">
        DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING (DATA SCIENCE)<br>
        MVJ COLLEGE OF ENGINEERING<br>
        (Autonomous Institute Affiliated to VTU, Belagavi | Approved by AICTE, New Delhi)<br>
        NEAR ITPB, WHITEFIELD, BANGALORE – 560067<br>
        ACADEMIC YEAR: 2025 – 2026
    </div>
</div>

<div class="page-break"></div>

<!-- ========================================================= -->
<!-- CERTIFICATE -->
<!-- ========================================================= -->
<div style="text-align: center; margin-bottom: 25px;">
    <div style="font-size: 15pt; font-weight: 800; color: #0f172a;">MVJ COLLEGE OF ENGINEERING</div>
    <div style="font-size: 9.5pt; color: #64748b;">(An Autonomous Institute Affiliated to VTU, Belagavi | Approved by AICTE, New Delhi)</div>
    <div style="font-size: 10pt; font-weight: 600; color: #334155; margin-top: 4px;">DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING (DATA SCIENCE)</div>
</div>

<div style="text-align: center; margin-bottom: 25px;">
    <span style="font-size: 16pt; font-weight: 800; border-bottom: 2px solid #0f172a; padding-bottom: 3px;">CERTIFICATE</span>
</div>

<p style="line-height: 1.8; font-size: 10.5pt;">
    This is to certify that the Major Project report entitled <strong>“VEXORA – Smart E-Commerce & Inventory Management System”</strong> is a bonafide work carried out by <strong>CHETHAN S (USN: 1MJ24CD012)</strong>, student of Bachelor of Engineering in <strong>Computer Science and Engineering (Data Science)</strong>, MVJ College of Engineering, affiliated to Visvesvaraya Technological University, Belagavi, in partial fulfillment for the award of the degree of Bachelor of Engineering during the academic year <strong>2025–2026</strong>.
</p>
<p style="line-height: 1.8; font-size: 10.5pt;">
    It is certified that all corrections and suggestions indicated during internal evaluation have been incorporated in the report deposited in the departmental library. The project report has been approved as it satisfies the academic requirements prescribed for the Bachelor of Engineering degree.
</p>

<table style="width: 100%; margin-top: 55px; border-collapse: collapse;">
    <tr>
        <td style="width: 33%; text-align: center; border: none; font-size: 9.5pt;">
            ___________________________<br>
            <strong>Signature of Guide</strong><br>
            Name: _____________________<br>
            Designation: _______________
        </td>
        <td style="width: 33%; text-align: center; border: none; font-size: 9.5pt;">
            ___________________________<br>
            <strong>Project Coordinator</strong><br>
            Dept. of CSE (Data Science)
        </td>
        <td style="width: 33%; text-align: center; border: none; font-size: 9.5pt;">
            ___________________________<br>
            <strong>Signature of HOD</strong><br>
            Head of the Department
        </td>
    </tr>
</table>

<div style="margin-top: 55px;">
    <div style="font-weight: 700; font-size: 10pt; margin-bottom: 12px;">Name & Signature of External Examiners:</div>
    <table style="width: 100%; border-collapse: collapse;">
        <tr>
            <td style="border: none; padding: 10px 0; font-size: 9.5pt;">1. Name: ___________________________________________</td>
            <td style="border: none; padding: 10px 0; font-size: 9.5pt;">Signature: ______________________ Date: __________</td>
        </tr>
        <tr>
            <td style="border: none; padding: 10px 0; font-size: 9.5pt;">2. Name: ___________________________________________</td>
            <td style="border: none; padding: 10px 0; font-size: 9.5pt;">Signature: ______________________ Date: __________</td>
        </tr>
    </table>
</div>

<div class="page-break"></div>

<!-- ========================================================= -->
<!-- DECLARATION & ACKNOWLEDGEMENT -->
<!-- ========================================================= -->
<h1 class="chapter-title" style="text-align: center;">DECLARATION</h1>
<p style="line-height: 1.8; margin-top: 25px;">
    I, <strong>CHETHAN S (USN: 1MJ24CD012)</strong>, student of Bachelor of Engineering in Computer Science and Engineering (Data Science), MVJ College of Engineering, Bangalore, hereby declare that the major project work entitled <strong>“VEXORA – Smart E-Commerce & Inventory Management System”</strong> has been independently designed, developed, tested, and deployed by me under institutional guidelines and submitted in partial fulfillment of the requirements for the award of Bachelor of Engineering by Visvesvaraya Technological University, Belagavi.
</p>
<p style="line-height: 1.8;">
    I further declare that this report represents my original technical work and has not been submitted previously to any other university or institution for the award of any degree, diploma, or academic distinction.
</p>

<div style="margin-top: 40px; font-size: 10pt; line-height: 1.7;">
    <strong>Place:</strong> Bangalore<br>
    <strong>Date:</strong> 30 November 2026<br><br><br>
    __________________________________<br>
    <strong>CHETHAN S</strong><br>
    USN: 1MJ24CD012<br>
    Department of CSE (Data Science)<br>
    MVJ College of Engineering, Bangalore
</div>

<div class="page-break"></div>

<h1 class="chapter-title" style="text-align: center;">ACKNOWLEDGEMENT</h1>
<p style="line-height: 1.8; margin-top: 25px;">
    The successful completion of this major project would not have been possible without the support, guidance, and encouragement of many individuals.
</p>
<p style="line-height: 1.8;">
    First and foremost, I express my profound gratitude to the <strong>Management and Principal of MVJ College of Engineering</strong> for providing the academic environment, state-of-the-art computational infrastructure, and facilities essential to undertake this project.
</p>
<p style="line-height: 1.8;">
    I express my sincere thanks to the <strong>Head of the Department, Computer Science and Engineering (Data Science)</strong>, for continuous encouragement, administrative facilitation, and valuable suggestions throughout the project lifecycle.
</p>
<p style="line-height: 1.8;">
    I express my deep gratitude to my <strong>Project Guide and Faculty Reviewers</strong> for their constructive guidance, continuous feedback, and critical evaluations during the architectural design, algorithmic implementation, and cloud deployment phases.
</p>
<p style="line-height: 1.8;">
    Finally, I extend my heartfelt appreciation to my parents, family members, and peers for their constant moral support, patience, and motivation throughout my engineering education.
</p>
<div style="margin-top: 30px; text-align: right;">
    <strong>CHETHAN S</strong><br>
    USN: 1MJ24CD012
</div>

<div class="page-break"></div>

<!-- ========================================================= -->
<!-- ABSTRACT -->
<!-- ========================================================= -->
<h1 class="chapter-title" style="text-align: center;">ABSTRACT</h1>
<p style="line-height: 1.8; margin-top: 25px;">
    In the contemporary digital economy, traditional monolithic e-commerce platforms struggle to provide the responsiveness, transactional security, and real-time inventory synchronicity demanded by multi-channel consumers and enterprise retailers. This report presents <strong>VEXORA</strong>, a full-stack digital commerce and inventory management platform engineered to resolve critical operational vulnerabilities including inventory overselling, high client-side latency, and unverified payment flows.
</p>
<p style="line-height: 1.8;">
    VEXORA is architected as a modern decoupled Single-Page Application (SPA) powered by <strong>React 19</strong> and <strong>Vite</strong> on the client layer, communicating over an encrypted HTTPS channel with a <strong>modular Python Flask 3.1 REST API organized using Blueprints</strong>. The data persistence tier leverages an 11-entity relational <strong>PostgreSQL</strong> database hosted on Render (Render-managed PostgreSQL), ensuring ACID compliance, relational foreign key constraints, and persistent cloud storage across container lifecycle restarts. Transactional fulfillment is enabled through an integration with <strong>Cashfree Payment Gateway (Sandbox Mode)</strong>, incorporating server-side session tokenization, hosted checkout redirection, and server-to-server payment status verification via Cashfree APIs.
</p>
<p style="line-height: 1.8;">
    The platform incorporates an executive administrative dashboard featuring automated low-stock threshold triggers (≤ 5 units), inline inventory controls, order fulfillment progression guards, and customer directory analytics. Deployed on Render with a continuous deployment pipeline from GitHub, VEXORA represents a production-validated, highly responsive, and robust blueprint for cloud-native web applications.
</p>

<div class="info-card">
    <strong>Key Project Deliverables & Public Access Links:</strong><br>
    • <strong>Live Production Website:</strong> <a href="https://vexora-frontend.onrender.com/">https://vexora-frontend.onrender.com/</a><br>
    • <strong>Production Backend API:</strong> <a href="https://vexora-api-xy1g.onrender.com/">https://vexora-api-xy1g.onrender.com/</a><br>
    • <strong>Public GitHub Repository:</strong> <a href="https://github.com/chethan-0427/VEXORA">https://github.com/chethan-0427/VEXORA</a>
</div>

<div class="page-break"></div>

<!-- ========================================================= -->
<!-- CHAPTER 1: INTRODUCTION -->
<!-- ========================================================= -->
<h1 class="chapter-title">CHAPTER 1: INTRODUCTION</h1>

<h2 class="section-title">1.1 Industry Background & Digital Commerce Evolution</h2>
<p>
    Over the past decade, electronic commerce has transitioned from an ancillary retail channel into the primary operational engine of global retail commerce. Driven by smartphone ubiquity, high-speed mobile telecommunications, and digital payment interfaces, modern consumers expect instantaneous product discovery, transparent real-time stock levels, social proof through verified customer reviews, and responsive checkout workflows.
</p>
<p>
    Despite exponential commercial growth, online merchants frequently encounter architectural gridlock when operating on legacy, tightly-coupled monolithic web architectures. In these architectures, HTML rendering, database query execution, catalog indexing, and payment processing are bundled into a single server process. A spike in catalog traffic can exhaust server memory, delaying payment verification callbacks or causing inconsistencies in inventory counts—leading to the problem of overselling out-of-stock items.
</p>

<h2 class="section-title">1.2 Problem Statement</h2>
<p>
    Small-to-medium retail businesses and emerging direct-to-consumer (D2C) brands struggle to deploy digital storefronts that balance modern, responsive consumer experiences with robust administrative inventory controls and compliant payment processing. Common systemic deficiencies include:
</p>
<ul>
    <li><strong>Inventory Inconsistencies & Overselling:</strong> Lack of validation between checkout initiation, payment completion, and database persistence results in multiple customers purchasing depleted stock.</li>
    <li><strong>Client Performance Bottlenecks:</strong> Legacy server-side rendered pages induce high network latency, poor mobile responsiveness, and sluggish user interactivity.</li>
    <li><strong>Unverified Payment Flows:</strong> Naive client-side payment integrations introduce critical vulnerabilities where transactions can be spoofed or marked as successful without backend server-to-server confirmation.</li>
    <li><strong>Fragmented Administration:</strong> Business owners lack unified interfaces providing real-time visibility into stock depletion, low-stock thresholds, and order fulfillment states.</li>
    <li><strong>Deployment & Persistence Fragility:</strong> Deploying on ephemeral cloud containers without dedicated managed databases results in catalog and order wipeouts upon container reboot.</li>
</ul>

<h2 class="section-title">1.3 Project Scope & Key Objectives</h2>
<p>
    VEXORA was developed to provide a comprehensive, practical full-stack solution addressing these challenges. The major objectives of this project are:
</p>
<ul>
    <li>To engineer a modular, responsive Single Page Application (SPA) using React 19 and Vite with pure vanilla CSS, eliminating third-party UI framework bloat.</li>
    <li>To architect a modular Python Flask backend organized into 9 Blueprints handling authentication, catalogs, carts, orders, reviews, payments, and administration.</li>
    <li>To design an 11-entity relational database schema using SQLAlchemy ORM and Render-managed PostgreSQL with foreign key constraints, cascade deletions, and automated schema seeding.</li>
    <li>To implement a two-step Cashfree Sandbox payment integration with server-side session tokenization, hosted checkout redirection, and server-to-server status verification.</li>
    <li>To develop an executive administrative dashboard with live KPI cards, low-stock alerts (≤ 5 units), inline inventory controls, customer directories, and order fulfillment updates.</li>
    <li>To deploy the full-stack system onto production cloud infrastructure (Render) featuring automated continuous deployment from GitHub with custom domain HTTPS.</li>
</ul>

<div class="page-break"></div>

<!-- ========================================================= -->
<!-- CHAPTER 2: TECHNOLOGY STACK -->
<!-- ========================================================= -->
<h1 class="chapter-title">CHAPTER 2: TECHNOLOGY STACK & ENVIRONMENTAL ARCHITECTURE</h1>
<p>
    Every technology in the VEXORA platform was selected based on criteria of execution speed, security, developer ergonomics, and cloud compatibility. All technologies documented below were verified directly from the production repository.
</p>

<table class="report-table">
    <thead>
        <tr>
            <th style="width: 25%;">Layer / Subsystem</th>
            <th style="width: 30%;">Technology Used</th>
            <th style="width: 45%;">Version & Architectural Role</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><strong>Frontend Client</strong></td>
            <td>React 19, Vite 8</td>
            <td>Modular SPA, JSX components, hooks (useState, useEffect, useMemo), fast HMR build.</td>
        </tr>
        <tr>
            <td><strong>Frontend Styling</strong></td>
            <td>Pure Vanilla CSS</td>
            <td>Custom responsive design system, flexbox/grid layout, CSS variables, zero runtime overhead.</td>
        </tr>
        <tr>
            <td><strong>Backend Framework</strong></td>
            <td>Python 3.13, Flask 3.1</td>
            <td>Modular Flask REST API organized using 9 Blueprints, Werkzeug WSGI, Gunicorn runtime.</td>
        </tr>
        <tr>
            <td><strong>ORM & Persistence</strong></td>
            <td>SQLAlchemy 2.1, Flask-SQLAlchemy 3.1</td>
            <td>11 relational entities, foreign key constraints, declarative models.</td>
        </tr>
        <tr>
            <td><strong>Database Server</strong></td>
            <td>Render-managed PostgreSQL</td>
            <td>Relational database, ACID transactions, persistent cloud storage.</td>
        </tr>
        <tr>
            <td><strong>Payment Gateway</strong></td>
            <td>Cashfree Payments (Sandbox Mode)</td>
            <td>Test payment gateway, Cashfree JS SDK v3, server-to-server verification via Cashfree REST API.</td>
        </tr>
        <tr>
            <td><strong>Cloud Hosting & DevOps</strong></td>
            <td>Render Platform, GitHub</td>
            <td>Continuous integration & deployment from GitHub repository, automated HTTPS.</td>
        </tr>
    </tbody>
</table>

<h2 class="section-title">2.1 Client Layer: React 19 & Vite</h2>
<p>
    React 19 serves as the foundation for the client-side user interface. Its concurrent rendering pipeline and optimized reconciliation engine allow VEXORA to deliver instantaneous category switching, client-side product filtering, and interactive cart drawers without full page reloads. Vite 8 acts as the frontend build tool, utilizing native ES modules (ESM) during development and compiling minified Rollup production bundles with CSS code-splitting (262 kB JS, 28 kB CSS).
</p>

<h2 class="section-title">2.2 Server Layer: Python 3 & Flask 3.1</h2>
<p>
    The backend API is built using Python 3.13 and Flask 3.1. Flask's lightweight WSGI design provides optimal execution speed with minimal overhead. The backend codebase is organized as a modular Flask REST API using 9 Blueprints (<code>auth</code>, <code>product</code>, <code>category</code>, <code>cart</code>, <code>wishlist</code>, <code>order</code>, <code>payment</code>, <code>review</code>, <code>admin</code>) registered in <code>create_app()</code>, cleanly separating routing and database operations. Gunicorn 21.2 is configured as the production WSGI HTTP server.
</p>

<h2 class="section-title">2.3 Data Layer: Render-managed PostgreSQL & SQLAlchemy</h2>
<p>
    To ensure data persistence across cloud container restarts, VEXORA connects to a Render-managed PostgreSQL database instance. SQLAlchemy 2.1 (Flask-SQLAlchemy 3.1) provides object-relational mapping, abstracting SQL queries into declarative Python models while enforcing foreign key constraints, index lookups on SKUs/emails, and automatic schema generation on container boot via <code>backend/seed.py</code>.
</p>

<h2 class="section-title">2.4 Payment Infrastructure: Cashfree Sandbox Gateway</h2>
<p>
    Payment simulation is handled through the Cashfree Payments API (Version 2025-01-01) operating strictly in Sandbox mode for testing and evaluation without real financial transactions. It incorporates client-side modal rendering through <code>@cashfreepayments/cashfree-js</code> v1.0.7 and server-side order session generation and verification via Cashfree REST APIs.
</p>

<div class="page-break"></div>

<!-- ========================================================= -->
<!-- CHAPTER 3: SYSTEM ARCHITECTURE -->
<!-- ========================================================= -->
<h1 class="chapter-title">CHAPTER 3: SYSTEM ARCHITECTURE & HIGH-LEVEL DESIGN</h1>
<p>
    VEXORA utilizes a decoupled, three-tier cloud-native architecture. The client layer, modular Flask REST API, persistence layer, and external payment gateway interact through encrypted HTTPS channels using standard JSON data payloads.
</p>

<div class="figure-block">
    <img src="{img_arch}" alt="System Architecture Diagram" />
    <div class="figure-caption">Figure 3.1: VEXORA End-to-End System Architecture & Component Interaction</div>
    <div class="figure-desc">Shows client layer (React 19 SPA), application tier (modular Flask Blueprints), persistence tier (Render-managed PostgreSQL), and payment gateway (Cashfree Sandbox).</div>
</div>

<h2 class="section-title">3.1 Architectural Decomposition</h2>
<p>
    The architecture is partitioned into four primary functional tiers:
</p>
<ol>
    <li><strong>Presentation Tier (Client Layer):</strong> Hosted on Render as a static site. The React 19 application manages client routing, local authentication state, reactive UI drawers, and invokes the Cashfree JS SDK modal.</li>
    <li><strong>Application Tier (REST API Services):</strong> Hosted as a Render Python Web Service executing with Gunicorn WSGI workers. The Flask application handles JWT verification, input validation, order status management, inventory updates, and administrative authorization decorators.</li>
    <li><strong>Data Persistence Tier (PostgreSQL Database):</strong> A Render-managed PostgreSQL instance maintaining 11 normalized relational tables with persistent storage.</li>
    <li><strong>Payment Integration Tier (Cashfree Sandbox PG):</strong> External payment sandbox gateway handling payment method rendering (UPI, Cards, Net Banking, Wallets) and returning transaction confirmation payloads for testing.</li>
</ol>

<div class="page-break"></div>

<!-- ========================================================= -->
<!-- CHAPTER 4: MODULE DESCRIPTION -->
<!-- ========================================================= -->
<h1 class="chapter-title">CHAPTER 4: MODULE DESCRIPTION & FUNCTIONAL SPECIFICATIONS</h1>
<p>
    VEXORA is structured into functional modules addressing distinct business and customer requirements. Every module described below is fully implemented in the codebase.
</p>

<h2 class="section-title">4.1 User Authentication & Profile Management</h2>
<p>
    The authentication subsystem provides stateless user identification using JSON Web Tokens (JWT) and PBKDF2/SHA-256 password hashing. Users register with their full name, email address, phone number, and password. The backend enforces unique constraints on email and phone numbers. Upon successful authentication, the server issues a signed JWT token stored in browser <code>localStorage</code>. The profile drawer permits users to view and update their account profile information, phone numbers, and default delivery addresses.
</p>

<h2 class="section-title">4.2 Dynamic Product Catalogue, Search & Filtering</h2>
<p>
    The product catalogue delivers real-time product discovery across categories (Mobiles, Laptops, Electronics, Fashion, Home & Kitchen). Users can execute substring keyword searches across product titles and descriptions. Category filter chips dynamically slice the product collection without page reloads. Each product card displays product images, category tags, real-time stock levels, current retail pricing, and interactive action buttons.
</p>

<h2 class="section-title">4.3 Shopping Cart & Wishlist Subsystems</h2>
<p>
    The shopping cart subsystem allows authenticated users to curate items prior to checkout. Users can increment, decrement, or remove items with automatic subtotal recalculation. The cart is backed by relational database tables (<code>carts</code> and <code>cart_items</code>), ensuring customer cart items persist across login sessions. Concurrently, the wishlist module (<code>wishlists</code> table) allows users to bookmark favorite items with quick add-to-cart capabilities.
</p>

<h2 class="section-title">4.4 Checkout & Cashfree Payment Integration</h2>
<p>
    The checkout workflow prompts customers for shipping addresses and contact telephone numbers. When the customer confirms 'BUY NOW', the backend creates an order in <code>pending</code> status, contacts the Cashfree Sandbox API with order amount and customer metadata, and retrieves a secure <code>payment_session_id</code>. The client initiates the Cashfree checkout interface, allowing customers to simulate payments via UPI, Credit/Debit cards, Net Banking, or test wallets.
</p>

<h2 class="section-title">4.5 Order Lifecycle Management & Fulfillment</h2>
<p>
    Orders transition through distinct stages: <code>pending</code> → <code>processing</code> → <code>shipped</code> → <code>delivered</code> (or <code>cancelled</code>). Stock is decremented upon order creation, and automatically restored if the order is cancelled. When a payment is verified by the Cashfree gateway, the order payment status advances to <code>paid</code> and order status to <code>processing</code>. Customers can inspect previous orders, itemized line items, and fulfillment stages in the 'My Orders' interface.
</p>

<h2 class="section-title">4.6 Verified Customer Reviews & Rating Engine</h2>
<p>
    Customers can author ratings (1 to 5 stars) and textual reviews. The review engine computes arithmetic rating averages and total review counts per product, rendering star rating breakdowns in the product details modal.
</p>

<h2 class="section-title">4.7 Executive Administration Dashboard & Inventory Control</h2>
<p>
    Accessible exclusively to authenticated administrators (<code>role='admin'</code>), the dashboard provides business intelligence KPI cards: Total Revenue (₹), Total Orders, Total Customers, and Low Stock Alerts. The inventory panel features inline stock adjustment controls (<code>PUT /api/admin/inventory/&lt;id&gt;</code>), enabling instant updates to product inventory. Administrators can also update order statuses, manage product catalogs, and review the registered customer directory.
</p>

<div class="page-break"></div>

<!-- ========================================================= -->
<!-- CHAPTER 5: DATABASE DESIGN -->
<!-- ========================================================= -->
<h1 class="chapter-title">CHAPTER 5: RELATIONAL DATABASE DESIGN</h1>
<p>
    VEXORA's persistence layer is engineered around a relational schema comprising 11 interconnected entities managed by SQLAlchemy. The schema establishes clear foreign key relationships and cascade rules where appropriate.
</p>

<div class="figure-block">
    <img src="{img_er}" alt="Entity Relationship Diagram" />
    <div class="figure-caption">Figure 5.1: VEXORA Entity-Relationship Diagram (11 Relational Entities)</div>
    <div class="figure-desc">Shows users, categories, products, product_images, carts, cart_items, orders, order_items, payments, wishlists, and reviews tables.</div>
</div>

<h2 class="section-title">5.1 Relational Table Specifications</h2>

<h3 class="sub-section-title">Table: users</h3>
<table class="report-table">
    <thead><tr><th>Column</th><th>Data Type</th><th>Constraints & Description</th></tr></thead>
    <tbody>
        <tr><td><code>id</code></td><td>INTEGER</td><td>PRIMARY KEY, AUTOINCREMENT</td></tr>
        <tr><td><code>full_name</code></td><td>VARCHAR(100)</td><td>NOT NULL, Customer or Admin Name</td></tr>
        <tr><td><code>email</code></td><td>VARCHAR(120)</td><td>NOT NULL, UNIQUE, Indexed</td></tr>
        <tr><td><code>password_hash</code></td><td>VARCHAR(255)</td><td>NOT NULL, PBKDF2/SHA-256 hash</td></tr>
        <tr><td><code>phone</code></td><td>VARCHAR(15)</td><td>UNIQUE, Customer contact number</td></tr>
        <tr><td><code>role</code></td><td>VARCHAR(20)</td><td>NOT NULL, 'customer' or 'admin'</td></tr>
        <tr><td><code>is_verified</code></td><td>BOOLEAN</td><td>DEFAULT FALSE</td></tr>
        <tr><td><code>created_at</code></td><td>TIMESTAMP</td><td>DEFAULT CURRENT_TIMESTAMP</td></tr>
    </tbody>
</table>

<h3 class="sub-section-title">Table: products</h3>
<table class="report-table">
    <thead><tr><th>Column</th><th>Data Type</th><th>Constraints & Description</th></tr></thead>
    <tbody>
        <tr><td><code>id</code></td><td>INTEGER</td><td>PRIMARY KEY, AUTOINCREMENT</td></tr>
        <tr><td><code>name</code></td><td>VARCHAR(150)</td><td>NOT NULL, Product title</td></tr>
        <tr><td><code>description</code></td><td>TEXT</td><td>Product specifications & overview</td></tr>
        <tr><td><code>price</code></td><td>FLOAT</td><td>NOT NULL, Retail price (₹)</td></tr>
        <tr><td><code>image_url</code></td><td>VARCHAR(255)</td><td>Image URL</td></tr>
        <tr><td><code>stock_quantity</code></td><td>INTEGER</td><td>NOT NULL, Available inventory units</td></tr>
        <tr><td><code>sku</code></td><td>VARCHAR(50)</td><td>NOT NULL, UNIQUE, Stock Keeping Unit</td></tr>
        <tr><td><code>is_active</code></td><td>BOOLEAN</td><td>DEFAULT TRUE</td></tr>
        <tr><td><code>category_id</code></td><td>INTEGER</td><td>FOREIGN KEY → categories.id</td></tr>
        <tr><td><code>created_at</code></td><td>TIMESTAMP</td><td>DEFAULT CURRENT_TIMESTAMP</td></tr>
    </tbody>
</table>

<h3 class="sub-section-title">Table: orders</h3>
<table class="report-table">
    <thead><tr><th>Column</th><th>Data Type</th><th>Constraints & Description</th></tr></thead>
    <tbody>
        <tr><td><code>id</code></td><td>INTEGER</td><td>PRIMARY KEY, AUTOINCREMENT</td></tr>
        <tr><td><code>order_number</code></td><td>VARCHAR(50)</td><td>NOT NULL, UNIQUE (e.g., VEX-0C9935B803)</td></tr>
        <tr><td><code>total_amount</code></td><td>FLOAT</td><td>NOT NULL, Total order value (₹)</td></tr>
        <tr><td><code>status</code></td><td>VARCHAR(30)</td><td>'pending', 'processing', 'shipped', 'delivered', 'cancelled'</td></tr>
        <tr><td><code>payment_status</code></td><td>VARCHAR(30)</td><td>'pending', 'paid', 'failed'</td></tr>
        <tr><td><code>shipping_address</code></td><td>TEXT</td><td>NOT NULL, Delivery address</td></tr>
        <tr><td><code>user_id</code></td><td>INTEGER</td><td>FOREIGN KEY → users.id</td></tr>
        <tr><td><code>created_at</code></td><td>TIMESTAMP</td><td>DEFAULT CURRENT_TIMESTAMP</td></tr>
    </tbody>
</table>

<h3 class="sub-section-title">Table: payments</h3>
<table class="report-table">
    <thead><tr><th>Column</th><th>Data Type</th><th>Constraints & Description</th></tr></thead>
    <tbody>
        <tr><td><code>id</code></td><td>INTEGER</td><td>PRIMARY KEY, AUTOINCREMENT</td></tr>
        <tr><td><code>order_id</code></td><td>INTEGER</td><td>FOREIGN KEY → orders.id (UNIQUE)</td></tr>
        <tr><td><code>payment_id</code></td><td>VARCHAR(150)</td><td>UNIQUE, Payment ID</td></tr>
        <tr><td><code>payment_method</code></td><td>VARCHAR(50)</td><td>Payment instrument (UPI, Card, Wallet)</td></tr>
        <tr><td><code>amount</code></td><td>FLOAT</td><td>NOT NULL, Transaction amount</td></tr>
        <tr><td><code>status</code></td><td>VARCHAR(30)</td><td>NOT NULL, 'pending', 'success', 'failed'</td></tr>
        <tr><td><code>transaction_reference</code></td><td>VARCHAR(150)</td><td>Cashfree payment ID reference</td></tr>
        <tr><td><code>cashfree_order_id</code></td><td>VARCHAR(150)</td><td>UNIQUE, Cashfree PG Order Reference</td></tr>
        <tr><td><code>cashfree_payment_session_id</code></td><td>TEXT</td><td>Cashfree Checkout Session Token</td></tr>
        <tr><td><code>created_at</code></td><td>TIMESTAMP</td><td>DEFAULT CURRENT_TIMESTAMP</td></tr>
    </tbody>
</table>

<div class="page-break"></div>

<!-- ========================================================= -->
<!-- CHAPTER 6: CASHFREE PAYMENT INTEGRATION -->
<!-- ========================================================= -->
<h1 class="chapter-title">CHAPTER 6: CASHFREE PAYMENT GATEWAY INTEGRATION (SANDBOX MODE)</h1>
<p>
    VEXORA integrates the Cashfree Payment Gateway (v2025-01-01) configured in <strong>Sandbox Mode</strong>. All transactions are simulations using official Cashfree test instruments, allowing verification without real money or live financial transactions.
</p>

<div class="figure-block">
    <img src="{img_seq}" alt="Cashfree Sequence Diagram" />
    <div class="figure-caption">Figure 6.1: Cashfree Sandbox Two-Step Verification Sequence Diagram</div>
    <div class="figure-desc">Illustrates order initialization, payment session generation, client redirection, and backend API verification.</div>
</div>

<h2 class="section-title">6.1 Two-Step Transaction Lifecycle</h2>
<p>
    <strong>Phase 1: Order Tokenization (Server-to-Server)</strong><br>
    When the customer confirms checkout, the React frontend submits shipping details to <code>POST /api/orders/</code>. The Flask backend creates an order record with status <code>pending</code> and decrements stock. The backend then initiates an HTTPS POST request to Cashfree (<code>https://sandbox.cashfree.com/pg/orders</code>) transmitting the unique order ID, amount, customer ID, and return URL. Cashfree verifies the credentials (<code>CASHFREE_CLIENT_ID</code> and <code>CASHFREE_CLIENT_SECRET</code>) and returns a single-use <code>payment_session_id</code>.
</p>
<p>
    <strong>Phase 2: Client Checkout & Redirection</strong><br>
    The client receives the <code>payment_session_id</code> and invokes the Cashfree SDK (<code>cashfree.checkout({{ paymentSessionId, redirectTarget: '_self' }})</code>). The customer is presented with Cashfree's hosted checkout UI displaying supported test payment methods (UPI, Cards, Net Banking, Test Wallets).
</p>
<p>
    <strong>Phase 3: Server-to-Server API Verification</strong><br>
    Upon completing the test payment simulation, Cashfree redirects the customer back to the VEXORA return endpoint (<code>/payment/return?order_id=...</code>). The frontend invokes <code>POST /api/payments/{{order_id}}/verify</code>. VEXORA does not rely solely on client parameters; the backend queries Cashfree's API directly (<code>GET /orders/{{cashfree_order_id}}</code> and <code>GET /orders/{{cashfree_order_id}}/payments</code>) to confirm that payment status is genuinely <code>SUCCESS</code> and currency is <code>INR</code>. Upon confirmation, the backend marks the order payment status as <code>paid</code> and order status as <code>processing</code>.
</p>

<div class="page-break"></div>

<!-- ========================================================= -->
<!-- CHAPTER 7: LIVE DEPLOYED APPLICATION SCREENSHOTS -->
<!-- ========================================================= -->
<h1 class="chapter-title">CHAPTER 7: LIVE DEPLOYED APPLICATION SCREENSHOTS</h1>
<p>
    The following screenshots were captured directly from the live, production-deployed VEXORA web application:
</p>
<div class="info-card">
    <strong>Production Verification Endpoints:</strong><br>
    • <strong>Frontend:</strong> <a href="https://vexora-frontend.onrender.com/">https://vexora-frontend.onrender.com/</a><br>
    • <strong>Backend API:</strong> <a href="https://vexora-api-xy1g.onrender.com/">https://vexora-api-xy1g.onrender.com/</a>
</div>

{rendered_shots_html}

<div class="page-break"></div>

<!-- ========================================================= -->
<!-- CHAPTER 8: REST API DOCUMENTATION -->
<!-- ========================================================= -->
<h1 class="chapter-title">CHAPTER 8: REST API DOCUMENTATION (SELECTED ENDPOINTS)</h1>
<p>
    VEXORA implements RESTful endpoints structured across 9 modular Flask Blueprints. All endpoints communicate via JSON payloads. Protected customer endpoints require a valid Bearer token in the <code>Authorization</code> header. Admin endpoints enforce the <code>@admin_required</code> decorator. The table below documents selected core API endpoints verified in the application code.
</p>

<table class="report-table">
    <thead>
        <tr>
            <th style="width: 12%;">Method</th>
            <th style="width: 34%;">Endpoint Route</th>
            <th style="width: 18%;">Access Level</th>
            <th style="width: 36%;">Purpose & Description</th>
        </tr>
    </thead>
    <tbody>
        <tr><td><span class="method-post">POST</span></td><td><code>/api/auth/register</code></td><td>Public</td><td>Register new customer account with name, email, phone, password.</td></tr>
        <tr><td><span class="method-post">POST</span></td><td><code>/api/auth/login</code></td><td>Public</td><td>Authenticate user credentials; returns JWT access token and user object.</td></tr>
        <tr><td><span class="method-get">GET</span></td><td><code>/api/auth/profile</code></td><td>Customer / Admin</td><td>Retrieve current authenticated user profile details.</td></tr>
        <tr><td><span class="method-put">PUT</span></td><td><code>/api/auth/profile</code></td><td>Customer / Admin</td><td>Update user profile details (name, phone, delivery address).</td></tr>
        <tr><td><span class="method-get">GET</span></td><td><code>/api/categories/</code></td><td>Public</td><td>Retrieve list of all product categories.</td></tr>
        <tr><td><span class="method-get">GET</span></td><td><code>/api/products/</code></td><td>Public</td><td>List active catalog products with optional category and search filters.</td></tr>
        <tr><td><span class="method-get">GET</span></td><td><code>/api/products/&lt;int:product_id&gt;</code></td><td>Public</td><td>Fetch detailed specifications and data for a single product.</td></tr>
        <tr><td><span class="method-post">POST</span></td><td><code>/api/cart/items</code></td><td>Customer</td><td>Add product to customer's shopping cart.</td></tr>
        <tr><td><span class="method-get">GET</span></td><td><code>/api/cart/</code></td><td>Customer</td><td>Retrieve current customer shopping cart items and calculated subtotal.</td></tr>
        <tr><td><span class="method-put">PUT</span></td><td><code>/api/cart/items/&lt;int:product_id&gt;</code></td><td>Customer</td><td>Update quantity of a specific product in the shopping cart.</td></tr>
        <tr><td><span class="method-delete">DELETE</span></td><td><code>/api/cart/items/&lt;int:product_id&gt;</code></td><td>Customer</td><td>Remove a specific product from the shopping cart.</td></tr>
        <tr><td><span class="method-delete">DELETE</span></td><td><code>/api/cart/clear</code></td><td>Customer</td><td>Clear all items from the customer shopping cart.</td></tr>
        <tr><td><span class="method-get">GET</span></td><td><code>/api/wishlist/</code></td><td>Customer</td><td>Retrieve user's saved wishlist products.</td></tr>
        <tr><td><span class="method-post">POST</span></td><td><code>/api/wishlist/&lt;int:product_id&gt;</code></td><td>Customer</td><td>Add product to customer wishlist.</td></tr>
        <tr><td><span class="method-delete">DELETE</span></td><td><code>/api/wishlist/&lt;int:product_id&gt;</code></td><td>Customer</td><td>Remove product from customer wishlist.</td></tr>
        <tr><td><span class="method-post">POST</span></td><td><code>/api/orders/</code></td><td>Customer</td><td>Create new order from cart or direct 'BUY NOW' with shipping address.</td></tr>
        <tr><td><span class="method-get">GET</span></td><td><code>/api/orders/</code></td><td>Customer</td><td>Retrieve authenticated customer's order history and statuses.</td></tr>
        <tr><td><span class="method-put">PUT</span></td><td><code>/api/orders/&lt;int:order_id&gt;/cancel</code></td><td>Customer</td><td>Cancel an existing order and restore inventory stock.</td></tr>
        <tr><td><span class="method-post">POST</span></td><td><code>/api/payments/&lt;int:order_id&gt;</code></td><td>Customer</td><td>Initiate Cashfree Sandbox session; returns payment_session_id.</td></tr>
        <tr><td><span class="method-post">POST</span></td><td><code>/api/payments/&lt;int:order_id&gt;/verify</code></td><td>Customer</td><td>Verify payment status via Cashfree APIs; updates order to paid.</td></tr>
        <tr><td><span class="method-get">GET</span></td><td><code>/api/reviews/&lt;int:product_id&gt;</code></td><td>Public</td><td>Retrieve customer reviews and computed average rating for product.</td></tr>
        <tr><td><span class="method-post">POST</span></td><td><code>/api/reviews/&lt;int:product_id&gt;</code></td><td>Customer</td><td>Submit verified 1-5 star review and text commentary for product.</td></tr>
        <tr><td><span class="method-get">GET</span></td><td><code>/api/admin/dashboard</code></td><td>Admin Only</td><td>Retrieve KPI analytics: revenue, orders, customers, stock alerts.</td></tr>
        <tr><td><span class="method-get">GET</span></td><td><code>/api/admin/inventory</code></td><td>Admin Only</td><td>Retrieve complete inventory stock levels and threshold alerts.</td></tr>
        <tr><td><span class="method-put">PUT</span></td><td><code>/api/admin/inventory/&lt;int:product_id&gt;</code></td><td>Admin Only</td><td>Update stock quantity for a product in inventory.</td></tr>
        <tr><td><span class="method-get">GET</span></td><td><code>/api/admin/orders</code></td><td>Admin Only</td><td>List all customer orders across store with fulfillment controls.</td></tr>
        <tr><td><span class="method-put">PUT</span></td><td><code>/api/admin/orders/&lt;int:order_id&gt;/status</code></td><td>Admin Only</td><td>Update order status (pending → processing → shipped → delivered).</td></tr>
        <tr><td><span class="method-get">GET</span></td><td><code>/api/admin/customers</code></td><td>Admin Only</td><td>Retrieve directory of all registered customers and account details.</td></tr>
        <tr><td><span class="method-get">GET</span></td><td><code>/api/health</code></td><td>Public</td><td>System health check endpoint returning operational status.</td></tr>
    </tbody>
</table>

<div class="page-break"></div>

<!-- ========================================================= -->
<!-- CHAPTER 9: TESTING & QUALITY ASSURANCE -->
<!-- ========================================================= -->
<h1 class="chapter-title">CHAPTER 9: TESTING, QUALITY ASSURANCE & VERIFICATION</h1>
<p>
    A systematic testing matrix was executed across all user workflows on the live production deployment. Tests were executed manually via browser and through automated HTTP verification scripts using Cashfree Sandbox mode. All 20 test cases documented in Table 9.1 were executed and passed.
</p>

<table class="report-table">
    <thead>
        <tr>
            <th style="width: 9%;">Test ID</th>
            <th style="width: 17%;">Feature Tested</th>
            <th style="width: 13%;">Test Type</th>
            <th style="width: 20%;">Input / Action</th>
            <th style="width: 21%;">Expected Result</th>
            <th style="width: 11%;">Status</th>
        </tr>
    </thead>
    <tbody>
        <tr><td><strong>TC-01</strong></td><td>Health Check</td><td>Automated API</td><td>GET /api/health</td><td>HTTP 200, status='healthy'</td><td><span class="badge-pass">PASSED</span></td></tr>
        <tr><td><strong>TC-02</strong></td><td>Product Listing</td><td>Automated API</td><td>GET /api/products/</td><td>HTTP 200, list of products</td><td><span class="badge-pass">PASSED</span></td></tr>
        <tr><td><strong>TC-03</strong></td><td>Search Filter</td><td>Manual Browser</td><td>Search 'MacBook' in UI</td><td>Filter grid to matching titles</td><td><span class="badge-pass">PASSED</span></td></tr>
        <tr><td><strong>TC-04</strong></td><td>Registration</td><td>Manual / API</td><td>POST /api/auth/register</td><td>HTTP 201, account created</td><td><span class="badge-pass">PASSED</span></td></tr>
        <tr><td><strong>TC-05</strong></td><td>Duplicate Email</td><td>Automated API</td><td>Register existing email</td><td>HTTP 409 Conflict</td><td><span class="badge-pass">PASSED</span></td></tr>
        <tr><td><strong>TC-06</strong></td><td>Customer Login</td><td>Manual / API</td><td>POST /api/auth/login</td><td>HTTP 200, JWT token returned</td><td><span class="badge-pass">PASSED</span></td></tr>
        <tr><td><strong>TC-07</strong></td><td>Cart Addition</td><td>Manual / API</td><td>POST /api/cart/items</td><td>HTTP 201, item added to cart</td><td><span class="badge-pass">PASSED</span></td></tr>
        <tr><td><strong>TC-08</strong></td><td>Cart Quantity</td><td>Manual / API</td><td>PUT /api/cart/items/&lt;id&gt;</td><td>Quantity & subtotal updated</td><td><span class="badge-pass">PASSED</span></td></tr>
        <tr><td><strong>TC-09</strong></td><td>Wishlist Toggle</td><td>Manual Browser</td><td>POST /api/wishlist/&lt;id&gt;</td><td>Product saved in wishlist</td><td><span class="badge-pass">PASSED</span></td></tr>
        <tr><td><strong>TC-10</strong></td><td>Order Creation</td><td>Manual / API</td><td>POST /api/orders/</td><td>HTTP 201, order status='pending'</td><td><span class="badge-pass">PASSED</span></td></tr>
        <tr><td><strong>TC-11</strong></td><td>Cashfree Session</td><td>Manual / API</td><td>POST /api/payments/&lt;id&gt;</td><td>HTTP 201, payment_session_id</td><td><span class="badge-pass">PASSED</span></td></tr>
        <tr><td><strong>TC-12</strong></td><td>Sandbox Payment</td><td>Manual Browser</td><td>Test Wallet OTP 111000</td><td>Cashfree simulator shows SUCCESS</td><td><span class="badge-pass">PASSED</span></td></tr>
        <tr><td><strong>TC-13</strong></td><td>Payment Verify</td><td>Manual / API</td><td>POST /payments/&lt;id&gt;/verify</td><td>HTTP 200, order marked paid</td><td><span class="badge-pass">PASSED</span></td></tr>
        <tr><td><strong>TC-14</strong></td><td>Stock Management</td><td>Manual / API</td><td>Order placement & cancel</td><td>Stock decrements / restores</td><td><span class="badge-pass">PASSED</span></td></tr>
        <tr><td><strong>TC-15</strong></td><td>Review Submit</td><td>Manual / API</td><td>POST /api/reviews/&lt;id&gt;</td><td>HTTP 201, review saved</td><td><span class="badge-pass">PASSED</span></td></tr>
        <tr><td><strong>TC-16</strong></td><td>Admin Auth Guard</td><td>Automated API</td><td>Non-admin access to admin API</td><td>HTTP 403 Forbidden</td><td><span class="badge-pass">PASSED</span></td></tr>
        <tr><td><strong>TC-17</strong></td><td>Admin KPIs</td><td>Manual / API</td><td>GET /api/admin/dashboard</td><td>HTTP 200, KPI statistics</td><td><span class="badge-pass">PASSED</span></td></tr>
        <tr><td><strong>TC-18</strong></td><td>Admin Stock Update</td><td>Manual / API</td><td>PUT /api/admin/inventory/&lt;id&gt;</td><td>HTTP 200, stock updated</td><td><span class="badge-pass">PASSED</span></td></tr>
        <tr><td><strong>TC-19</strong></td><td>Admin Order Status</td><td>Manual / API</td><td>PUT /api/admin/orders/&lt;id&gt;/status</td><td>HTTP 200, status updated</td><td><span class="badge-pass">PASSED</span></td></tr>
        <tr><td><strong>TC-20</strong></td><td>Mobile Layout</td><td>Manual Browser</td><td>Viewport 390×844</td><td>Fluid layout without overflow</td><td><span class="badge-pass">PASSED</span></td></tr>
    </tbody>
</table>

<div class="page-break"></div>

<!-- ========================================================= -->
<!-- CHAPTER 10: CLOUD DEPLOYMENT & DEVOPS -->
<!-- ========================================================= -->
<h1 class="chapter-title">CHAPTER 10: CLOUD DEPLOYMENT & DEVOPS ARCHITECTURE</h1>
<p>
    VEXORA is deployed on Render with continuous delivery synchronized directly with the public GitHub repository. The deployment architecture comprises:
</p>
<ul>
    <li><strong>React/Vite Frontend:</strong> Deployed as a Render Static Site with continuous build from the repository (<code>npm install && npm run build</code>) and SPA routing rewrites.</li>
    <li><strong>Flask Backend API:</strong> Deployed as a Render Python Web Service executing via Gunicorn WSGI.</li>
    <li><strong>Render-managed PostgreSQL:</strong> Persistent managed cloud relational database providing persistence across service restarts.</li>
    <li><strong>GitHub Repository Integration:</strong> Continuous deployment triggers automatic rebuilds upon pushing commits to the <code>main</code> branch.</li>
    <li><strong>Cashfree Sandbox Payment Gateway:</strong> Connected via environment variables for simulated payment processing.</li>
</ul>

<div class="info-card">
    <strong>Live Cloud Infrastructure Endpoints:</strong><br>
    • <strong>Live Web Application:</strong> <a href="https://vexora-frontend.onrender.com/">https://vexora-frontend.onrender.com/</a><br>
    • <strong>Production Backend API:</strong> <a href="https://vexora-api-xy1g.onrender.com/">https://vexora-api-xy1g.onrender.com/</a><br>
    • <strong>Public GitHub Repository:</strong> <a href="https://github.com/chethan-0427/VEXORA">https://github.com/chethan-0427/VEXORA</a>
</div>

<h2 class="section-title">10.1 Production Environment Variables</h2>
<p>
    Production environment variables are configured in the Render service dashboard and injected into containers at runtime:
</p>
<ul>
    <li><code>DATABASE_URL</code>: Render-managed PostgreSQL connection string.</li>
    <li><code>SECRET_KEY</code> & <code>JWT_SECRET_KEY</code>: Cryptographic keys for session and token signing.</li>
    <li><code>CASHFREE_CLIENT_ID</code> & <code>CASHFREE_CLIENT_SECRET</code>: Sandbox API merchant credentials.</li>
    <li><code>CASHFREE_ENV</code>: Set to <code>sandbox</code> for safe evaluation.</li>
    <li><code>VITE_API_BASE_URL</code>: Injected during frontend build, routing all API calls to <code>https://vexora-api-xy1g.onrender.com</code>.</li>
</ul>

<div class="page-break"></div>

<!-- ========================================================= -->
<!-- CHAPTER 11 & 12: SECURITY & CONCLUSION -->
<!-- ========================================================= -->
<h1 class="chapter-title">CHAPTER 11: SECURITY CONSIDERATIONS & DATA PROTECTION</h1>
<p>
    VEXORA implements standard web application security practices across the frontend, API, and database layers:
</p>
<ul>
    <li><strong>Password Hashing:</strong> User passwords are never stored in plain text. VEXORA uses Werkzeug's <code>generate_password_hash</code> applying the PBKDF2 algorithm with SHA-256 and salt.</li>
    <li><strong>Stateless JWT Authorization:</strong> Authentication is governed by signed JSON Web Tokens (JWT) using HMAC-SHA256 signatures with configured expiration windows. Administrative routes enforce the <code>@admin_required</code> decorator, validating token authenticity and user role attributes.</li>
    <li><strong>Cross-Origin Resource Sharing (CORS):</strong> Flask-CORS controls authorized origins, allowing local development and the deployed frontend domain.</li>
    <li><strong>SQL Injection Defense:</strong> All database interactions utilize SQLAlchemy's Object-Relational Mapper with parameterized queries, protecting against SQL injection vulnerabilities.</li>
    <li><strong>Server-to-Server Payment Verification:</strong> Payment status is verified by the backend querying Cashfree's REST APIs directly before marking orders as paid.</li>
</ul>

<h1 class="chapter-title" style="margin-top: 30px;">CHAPTER 12: LIMITATIONS & FUTURE ROADMAP</h1>
<ul>
    <li><strong>Asynchronous Webhook Processing:</strong> Currently, payment verification executes via return redirect verification in Sandbox mode. Future iterations can incorporate asynchronous Cashfree webhooks backed by task queues (such as Celery with Redis) for high-concurrency event ingestion.</li>
    <li><strong>Cloud Image Storage:</strong> Product images currently link to external image URLs. Future roadmaps include direct multi-part S3 / Cloudinary upload pipelines for administrative image management.</li>
    <li><strong>Full-Text Search Engine:</strong> Keyword search currently uses SQL substring matching. Integrating PostgreSQL <code>tsvector</code> full-text search with fuzzy matching will enhance catalog exploration speed.</li>
</ul>

<h1 class="chapter-title" style="margin-top: 30px;">CHAPTER 13: CONCLUSION</h1>
<p>
    The VEXORA project demonstrates the design, full-stack implementation, and cloud deployment of an e-commerce and inventory management platform. By decoupling the React 19 single-page application from the modular Flask 3.1 REST API services and backing the persistence tier with a Render-managed PostgreSQL relational database, the architecture provides a responsive customer storefront and unified administrative controls.
</p>
<p>
    The integration of the Cashfree Payment Gateway in Sandbox mode provides a functional two-step transactional lifecycle that updates order payment status and inventory levels upon verification. Testing across 20 test cases and successful live deployment on Render validate that VEXORA satisfies academic requirements for a major project submission.
</p>

<h1 class="chapter-title" style="margin-top: 30px;">CHAPTER 14: REFERENCES</h1>
<ol>
    <li>React 19 Official Documentation. “Concurrent Rendering & Actions in React 19.” Meta Open Source, 2024. Available: <a href="https://react.dev/">https://react.dev/</a></li>
    <li>Vite Documentation. “Next Generation Frontend Tooling.” Evan You & Vite Contributors, 2024. Available: <a href="https://vite.dev/">https://vite.dev/</a></li>
    <li>Pallets Projects. “Flask Documentation (v3.1.x) – A Python Microframework.” 2024. Available: <a href="https://flask.palletsprojects.com/">https://flask.palletsprojects.com/</a></li>
    <li>Bayer, M. “SQLAlchemy 2.0 Documentation: The Database Toolkit for Python.” 2024. Available: <a href="https://www.sqlalchemy.org/">https://www.sqlalchemy.org/</a></li>
    <li>The PostgreSQL Global Development Group. “PostgreSQL Documentation.” 2024. Available: <a href="https://www.postgresql.org/docs/">https://www.postgresql.org/docs/</a></li>
    <li>Cashfree Payments Developer Documentation. “PG API v2025-01-01 & Cashfree JS SDK Guide.” Cashfree Payments India Pvt. Ltd., 2024. Available: <a href="https://docs.cashfree.com/">https://docs.cashfree.com/</a></li>
    <li>Render Platform Documentation. “Deploying Web Services, Static Sites, and Managed PostgreSQL.” Render Services Inc., 2024. Available: <a href="https://render.com/docs/">https://render.com/docs/</a></li>
    <li>Field, R. & Rescorla, E. “The Transport Layer Security (TLS) Protocol Version 1.3.” RFC 8446, IETF, 2018.</li>
    <li>Jones, M., Bradley, J., & Sakimura, N. “JSON Web Token (JWT).” RFC 7519, IETF, 2015.</li>
</ol>

</body>
</html>
"""

html_temp = os.path.abspath("Project_Report/temp_report_corrected.html")
with open(html_temp, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"[HTML GENERATED] -> {html_temp} ({os.path.getsize(html_temp)} bytes)")

# Convert HTML to PDF via Playwright
print("\nConverting corrected HTML report to PDF via Playwright...")
with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page()
    page.goto(f"file:///{html_temp.replace(os.sep, '/')}", wait_until="networkidle")

    header_template = """
    <div style="font-family: -apple-system, sans-serif; font-size: 7.5pt; color: #64748b; width: 100%; text-align: right; padding-right: 20mm; padding-top: 6mm;">
        <span>VEXORA: Smart E-Commerce & Inventory Management System</span>
    </div>
    """

    footer_template = """
    <div style="font-family: -apple-system, sans-serif; font-size: 7.5pt; color: #64748b; width: 100%; display: flex; justify-content: space-between; padding: 0 20mm; padding-bottom: 6mm;">
        <span>Department of CSE (Data Science) | MVJ College of Engineering</span>
        <span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span>
    </div>
    """

    page.pdf(
        path=output_pdf,
        format="A4",
        print_background=True,
        display_header_footer=True,
        header_template=header_template,
        footer_template=footer_template,
        margin={
            "top": "22mm",
            "bottom": "22mm",
            "left": "18mm",
            "right": "18mm"
        }
    )
    browser.close()

if os.path.exists(html_temp):
    os.remove(html_temp)

print(f"[SUCCESS] Corrected PDF generated -> {output_pdf} ({os.path.getsize(output_pdf)} bytes)")
