import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def add_header_footer(doc):
    for s in doc.sections:
        s.top_margin = Inches(1.0)
        s.bottom_margin = Inches(1.0)
        s.left_margin = Inches(1.0)
        s.right_margin = Inches(1.0)
        
        # Header
        header = s.header
        hp = header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hrun = hp.add_run("VEXORA: Smart E-Commerce & Inventory Management System")
        hrun.font.name = "Calibri"
        hrun.font.size = Pt(8.5)
        hrun.font.color.rgb = RGBColor(100, 116, 139)
        
        # Footer
        footer = s.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        frun = fp.add_run("Department of CSE (Data Science) | MVJ College of Engineering")
        frun.font.name = "Calibri"
        frun.font.size = Pt(8.5)
        frun.font.color.rgb = RGBColor(100, 116, 139)

def create_report():
    doc = docx.Document()
    add_header_footer(doc)
    
    # -------------------------------------------------------------
    # COVER PAGE
    # -------------------------------------------------------------
    p_title_top = doc.add_paragraph()
    p_title_top.paragraph_format.space_before = Pt(30)
    p_title_top.paragraph_format.space_after = Pt(4)
    p_title_top.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_uni = p_title_top.add_run("VISVESVARAYA TECHNOLOGICAL UNIVERSITY\nBELAGAVI - 590018, KARNATAKA")
    r_uni.font.name = "Calibri"
    r_uni.font.size = Pt(13)
    r_uni.font.bold = True
    r_uni.font.color.rgb = RGBColor(30, 41, 59)

    p_proj = doc.add_paragraph()
    p_proj.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_proj.paragraph_format.space_before = Pt(25)
    p_proj.paragraph_format.space_after = Pt(6)
    r_p = p_proj.add_run("A MAJOR PROJECT REPORT ON")
    r_p.font.name = "Calibri"
    r_p.font.size = Pt(11)
    r_p.font.bold = True
    r_p.font.color.rgb = RGBColor(100, 116, 139)

    p_main_title = doc.add_paragraph()
    p_main_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_main_title.paragraph_format.space_after = Pt(6)
    r_mt = p_main_title.add_run("VEXORA")
    r_mt.font.name = "Calibri"
    r_mt.font.size = Pt(32)
    r_mt.font.bold = True
    r_mt.font.color.rgb = RGBColor(37, 99, 235)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(25)
    r_sub = p_sub.add_run("Smart E-Commerce & Real-Time Inventory Management System\nwith Cashfree Sandbox Payment Gateway Integration")
    r_sub.font.name = "Calibri"
    r_sub.font.size = Pt(13)
    r_sub.font.italic = True
    r_sub.font.color.rgb = RGBColor(71, 85, 105)

    p_degree = doc.add_paragraph()
    p_degree.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_degree.paragraph_format.space_after = Pt(35)
    r_deg = p_degree.add_run("Submitted in partial fulfillment of the requirements for the award of degree of\nBACHELOR OF ENGINEERING\nIN\nCOMPUTER SCIENCE AND ENGINEERING (DATA SCIENCE)")
    r_deg.font.name = "Calibri"
    r_deg.font.size = Pt(10.5)
    r_deg.font.bold = True
    r_deg.font.color.rgb = RGBColor(51, 65, 85)

    # Student & College Table
    table = doc.add_table(rows=1, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    table.columns[0].width = Inches(3.2)
    table.columns[1].width = Inches(3.2)

    cell_l = table.cell(0, 0)
    cell_r = table.cell(0, 1)

    pl = cell_l.paragraphs[0]
    pl.add_run("Submitted By:\n").font.bold = True
    r_stu = pl.add_run("CHETHAN S\n")
    r_stu.font.bold = True
    r_stu.font.color.rgb = RGBColor(37, 99, 235)
    pl.add_run("USN: 1MJ24CD012\nMajor Project (Academic Year 2025–2026)\nDepartment of CSE (Data Science)")

    pr = cell_r.paragraphs[0]
    pr.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    pr.add_run("Project Guide / Faculty:\n").font.bold = True
    pr.add_run("Name: _______________________\nDesignation: __________________\nDepartment of CSE (Data Science)\nMVJ College of Engineering\nBangalore - 560067")

    p_foot = doc.add_paragraph()
    p_foot.paragraph_format.space_before = Pt(45)
    p_foot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_coll = p_foot.add_run("DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING (DATA SCIENCE)\nMVJ COLLEGE OF ENGINEERING, BANGALORE - 560067\n(Autonomous Institute Affiliated to VTU, Belagavi | Approved by AICTE, New Delhi)\nACADEMIC YEAR 2025 – 2026")
    r_coll.font.name = "Calibri"
    r_coll.font.size = Pt(10.5)
    r_coll.font.bold = True
    r_coll.font.color.rgb = RGBColor(30, 41, 59)

    doc.add_page_break()

    # -------------------------------------------------------------
    # CERTIFICATE
    # -------------------------------------------------------------
    p_cert_title = doc.add_paragraph()
    p_cert_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_ct = p_cert_title.add_run("MVJ COLLEGE OF ENGINEERING")
    r_ct.font.name = "Calibri"
    r_ct.font.size = Pt(15)
    r_ct.font.bold = True
    p_cert_sub = doc.add_paragraph()
    p_cert_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cert_sub.paragraph_format.space_after = Pt(20)
    r_cs = p_cert_sub.add_run("Near ITPB, Channasandra, Kadugodi, Bangalore - 560067\n(Autonomous Institute Affiliated to VTU, Belagavi | Approved by AICTE, New Delhi)\nDepartment of Computer Science and Engineering (Data Science)")
    r_cs.font.name = "Calibri"
    r_cs.font.size = Pt(9.5)

    p_c_head = doc.add_paragraph()
    p_c_head.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_c_head.paragraph_format.space_after = Pt(20)
    r_ch = p_c_head.add_run("CERTIFICATE")
    r_ch.font.name = "Calibri"
    r_ch.font.size = Pt(16)
    r_ch.font.bold = True
    r_ch.font.underline = True

    p_cert_body = doc.add_paragraph()
    p_cert_body.paragraph_format.line_spacing = 1.3
    p_cert_body.paragraph_format.space_after = Pt(16)
    r_cb = p_cert_body.add_run(
        "This is to certify that the Major Project report entitled \"VEXORA – Smart E-Commerce & Inventory Management System\" "
        "is a bonafide work carried out by CHETHAN S (USN: 1MJ24CD012), student of Bachelor of Engineering in Computer Science and Engineering "
        "(Data Science) of MVJ College of Engineering, affiliated to Visvesvaraya Technological University, Belagavi, in partial fulfillment for "
        "the award of the degree of Bachelor of Engineering during the academic year 2025–2026.\n\n"
        "It is certified that all corrections and suggestions indicated during internal evaluation have been incorporated in the report deposited in the "
        "departmental library. The project report has been approved as it satisfies the academic requirements in respect of project work prescribed "
        "for the Bachelor of Engineering degree."
    )
    r_cb.font.name = "Calibri"
    r_cb.font.size = Pt(10.5)

    p_sig = doc.add_paragraph()
    p_sig.paragraph_format.space_before = Pt(45)
    p_sig.paragraph_format.space_after = Pt(25)
    
    sig_table = doc.add_table(rows=1, cols=3)
    sig_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    sig_table.autofit = False
    sig_table.columns[0].width = Inches(2.2)
    sig_table.columns[1].width = Inches(2.2)
    sig_table.columns[2].width = Inches(2.2)

    c0 = sig_table.cell(0, 0).paragraphs[0]
    c0.add_run("_____________________\nSignature of Guide\nName: ___________________\nDesignation: ____________")
    c0.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    c1 = sig_table.cell(0, 1).paragraphs[0]
    c1.add_run("_____________________\nSignature of Coordinator\nProject Coordinator\nDept. of CSE (Data Science)")
    c1.alignment = WD_ALIGN_PARAGRAPH.CENTER

    c2 = sig_table.cell(0, 2).paragraphs[0]
    c2.add_run("_____________________\nSignature of HOD\nHead of the Department\nDept. of CSE (Data Science)")
    c2.alignment = WD_ALIGN_PARAGRAPH.CENTER

    p_eval = doc.add_paragraph()
    p_eval.paragraph_format.space_before = Pt(35)
    p_eval.add_run("Name & Signature of External Examiners:\n").font.bold = True
    p_eval.add_run("1. Name: ___________________________________________  Signature: ______________________ Date: __________\n\n")
    p_eval.add_run("2. Name: ___________________________________________  Signature: ______________________ Date: __________\n")

    doc.add_page_break()

    # -------------------------------------------------------------
    # DECLARATION & ACKNOWLEDGEMENT
    # -------------------------------------------------------------
    h_decl = doc.add_heading("DECLARATION", level=1)
    h_decl.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_dec = doc.add_paragraph()
    p_dec.paragraph_format.line_spacing = 1.3
    p_dec.paragraph_format.space_after = Pt(14)
    p_dec.add_run(
        "I, CHETHAN S (USN: 1MJ24CD012), student of Bachelor of Engineering in Computer Science and Engineering (Data Science), "
        "MVJ College of Engineering, Bangalore, hereby declare that the major project work entitled \"VEXORA – Smart E-Commerce & Inventory Management System\" "
        "has been independently designed, developed, tested, and deployed by me under institutional guidelines and submitted in partial fulfillment of the requirements for the award of Bachelor "
        "of Engineering by Visvesvaraya Technological University, Belagavi.\n\n"
        "I further declare that this report represents my original technical work and has not been submitted previously to any other university or institution for the award "
        "of any degree, diploma, or academic distinction."
    )
    p_dec_sig = doc.add_paragraph()
    p_dec_sig.paragraph_format.space_before = Pt(30)
    p_dec_sig.add_run("Place: Bangalore\nDate: 30 November 2026\n\n__________________________________\nCHETHAN S\nUSN: 1MJ24CD012\nDepartment of CSE (Data Science)\nMVJ College of Engineering, Bangalore")

    doc.add_page_break()

    h_ack = doc.add_heading("ACKNOWLEDGEMENT", level=1)
    h_ack.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_ack = doc.add_paragraph()
    p_ack.paragraph_format.line_spacing = 1.3
    p_ack.paragraph_format.space_after = Pt(14)
    p_ack.add_run(
        "The successful completion of this major project would not have been possible without the support, guidance, and encouragement of many individuals.\n\n"
        "First and foremost, I express my profound gratitude to the Management and Principal of MVJ College of Engineering for providing the academic "
        "environment, state-of-the-art computational infrastructure, and facilities essential to undertake this project.\n\n"
        "I express my sincere thanks to the Head of the Department, Computer Science and Engineering (Data Science), for continuous encouragement, administrative facilitation, "
        "and valuable suggestions throughout the project lifecycle.\n\n"
        "I express my deep gratitude to my Project Guide and Faculty Reviewers for their constructive guidance, continuous feedback, and critical evaluations during "
        "the architectural design, algorithmic implementation, and cloud deployment phases.\n\n"
        "Finally, I extend my heartfelt appreciation to my parents, family members, and peers for their constant moral support, patience, and motivation throughout my engineering education.\n\n"
        "CHETHAN S (USN: 1MJ24CD012)"
    )

    doc.add_page_break()

    # -------------------------------------------------------------
    # ABSTRACT
    # -------------------------------------------------------------
    h_abs = doc.add_heading("ABSTRACT", level=1)
    h_abs.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_abs = doc.add_paragraph()
    p_abs.paragraph_format.line_spacing = 1.3
    p_abs.paragraph_format.space_after = Pt(14)
    p_abs.add_run(
        "In the contemporary digital economy, traditional monolithic e-commerce platforms struggle to provide the responsiveness, transactional security, "
        "and real-time inventory synchronicity demanded by multi-channel consumers and enterprise retailers. This report presents VEXORA, a full-stack digital commerce "
        "and inventory management platform engineered to resolve critical operational vulnerabilities including inventory overselling, high client-side latency, "
        "and unverified payment flows.\n\n"
        "VEXORA is architected as a modern decoupled Single-Page Application (SPA) powered by React 19 and Vite on the client layer, communicating over an encrypted "
        "HTTPS channel with a modular Python Flask 3.1 REST API organized using Blueprints. The data persistence tier leverages an 11-entity relational PostgreSQL "
        "database hosted on Render (Render-managed PostgreSQL), ensuring ACID compliance, relational foreign key constraints, and persistent cloud storage across container "
        "lifecycle restarts. Transactional fulfillment is enabled through an integration with Cashfree Payment Gateway (Sandbox Mode), incorporating server-side session "
        "tokenization, hosted checkout redirection, and server-to-server payment status verification via Cashfree APIs.\n\n"
        "The platform incorporates an executive administrative dashboard featuring automated low-stock threshold triggers (≤ 5 units), inline inventory controls, "
        "order fulfillment progression guards, and customer directory analytics. Deployed on Render with a continuous deployment pipeline from GitHub, VEXORA represents "
        "a production-validated, highly responsive, and robust blueprint for cloud-native web applications.\n\n"
        "Key Project Deliverables & Public Access Links:\n"
        "• Live Production Website: https://vexora-frontend.onrender.com/\n"
        "• Production Backend API: https://vexora-api-xy1g.onrender.com/\n"
        "• Public GitHub Repository: https://github.com/chethan-0427/VEXORA"
    )

    doc.add_page_break()

    # -------------------------------------------------------------
    # TABLE OF CONTENTS
    # -------------------------------------------------------------
    h_toc = doc.add_heading("TABLE OF CONTENTS", level=1)
    h_toc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    toc_items = [
        ("1. Introduction", "1"),
        ("   1.1 Industry Background & Digital Commerce Evolution", "1"),
        ("   1.2 Problem Statement", "2"),
        ("   1.3 Project Scope & Key Objectives", "3"),
        ("2. Technology Stack & Environmental Architecture", "4"),
        ("   2.1 Client Layer: React 19 & Vite", "4"),
        ("   2.2 Server Layer: Python 3 & Flask 3.1", "5"),
        ("   2.3 Data Layer: Render-managed PostgreSQL & SQLAlchemy", "6"),
        ("   2.4 Payment Infrastructure: Cashfree Sandbox Gateway", "7"),
        ("3. System Architecture & High-Level Design", "8"),
        ("   3.1 Architectural Decomposition", "8"),
        ("4. Module Description & Functional Specifications", "10"),
        ("   4.1 User Authentication & Profile Management", "10"),
        ("   4.2 Dynamic Product Catalogue, Search & Filtering", "11"),
        ("   4.3 Shopping Cart & Wishlist Subsystems", "12"),
        ("   4.4 Checkout & Cashfree Payment Integration", "13"),
        ("   4.5 Order Lifecycle Management & Fulfillment", "14"),
        ("   4.6 Verified Customer Reviews & Rating Engine", "15"),
        ("   4.7 Executive Administration Dashboard & Inventory Control", "16"),
        ("5. Relational Database Design", "18"),
        ("   5.1 Relational Table Specifications", "19"),
        ("6. Cashfree Payment Gateway Integration (Sandbox Mode)", "22"),
        ("   6.1 Two-Step Transaction Lifecycle", "23"),
        ("7. Live Deployed Application Screenshots", "25"),
        ("8. REST API Documentation (Selected Endpoints)", "37"),
        ("9. Testing, Quality Assurance & Verification", "40"),
        ("10. Cloud Deployment & DevOps Architecture", "43"),
        ("   10.1 Production Environment Variables", "44"),
        ("11. Security Considerations & Data Protection", "45"),
        ("12. Limitations & Future Roadmap", "46"),
        ("13. Conclusion", "47"),
        ("14. References", "48")
    ]

    toc_table = doc.add_table(rows=len(toc_items), cols=2)
    toc_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    toc_table.autofit = False
    toc_table.columns[0].width = Inches(5.6)
    toc_table.columns[1].width = Inches(0.8)

    for i, (title, page) in enumerate(toc_items):
        cell_t = toc_table.cell(i, 0)
        cell_p = toc_table.cell(i, 1)
        pt = cell_t.paragraphs[0]
        pp = cell_p.paragraphs[0]
        pt.paragraph_format.space_before = Pt(2)
        pt.paragraph_format.space_after = Pt(2)
        pp.paragraph_format.space_before = Pt(2)
        pp.paragraph_format.space_after = Pt(2)
        
        rt = pt.add_run(title)
        rp = pp.add_run(page)
        pp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        if not title.startswith("   "):
            rt.font.bold = True
            rp.font.bold = True

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 1: INTRODUCTION
    # -------------------------------------------------------------
    doc.add_heading("CHAPTER 1: INTRODUCTION", level=1)
    
    doc.add_heading("1.1 Industry Background & Digital Commerce Evolution", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(12)
    p.add_run(
        "Over the past decade, electronic commerce has transitioned from an ancillary retail channel into the primary operational engine of global retail commerce. "
        "Driven by smartphone ubiquity, high-speed mobile telecommunications, and digital payment interfaces, modern consumers expect instantaneous product discovery, "
        "transparent real-time stock levels, social proof through verified customer reviews, and responsive checkout workflows.\n\n"
        "Despite exponential commercial growth, online merchants frequently encounter architectural gridlock when operating on legacy, tightly-coupled monolithic web "
        "architectures. In these architectures, HTML rendering, database query execution, catalog indexing, and payment processing are bundled into a single server process. "
        "A spike in catalog traffic can exhaust server memory, delaying payment verification callbacks or causing inconsistencies in inventory counts—leading to the "
        "problem of overselling out-of-stock items."
    )

    doc.add_heading("1.2 Problem Statement", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(12)
    p.add_run(
        "Small-to-medium retail businesses and emerging direct-to-consumer (D2C) brands struggle to deploy digital storefronts that balance modern, responsive "
        "consumer experiences with robust administrative inventory controls and compliant payment processing. Common systemic deficiencies include:\n\n"
        "1. Inventory Inconsistencies & Overselling: Lack of validation between checkout initiation, payment completion, and database persistence results in multiple customers purchasing depleted stock.\n"
        "2. Client Performance Bottlenecks: Legacy server-side rendered pages induce high network latency, poor mobile responsiveness, and sluggish user interactivity.\n"
        "3. Unverified Payment Flows: Naive client-side payment integrations introduce critical vulnerabilities where transactions can be spoofed or marked as successful without backend server-to-server confirmation.\n"
        "4. Fragmented Administration: Business owners lack unified interfaces providing real-time visibility into stock depletion, low-stock thresholds, and order fulfillment states.\n"
        "5. Deployment & Persistence Fragility: Deploying on ephemeral cloud containers without dedicated managed databases results in catalog and order wipeouts upon container reboot."
    )

    doc.add_heading("1.3 Project Scope & Key Objectives", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(12)
    p.add_run(
        "VEXORA was developed to provide a comprehensive, practical full-stack solution addressing these challenges. The major objectives of this project are:\n\n"
        "• To engineer a modular, responsive Single Page Application (SPA) using React 19 and Vite with pure vanilla CSS, eliminating third-party UI framework bloat.\n"
        "• To architect a modular Python Flask backend organized into 9 Blueprints handling authentication, catalogs, carts, orders, reviews, payments, and administration.\n"
        "• To design an 11-entity relational database schema using SQLAlchemy ORM and Render-managed PostgreSQL with foreign key constraints, cascade deletions, and automated schema seeding.\n"
        "• To implement a two-step Cashfree Sandbox payment integration with server-side session tokenization, hosted checkout redirection, and server-to-server status verification.\n"
        "• To develop an executive administrative dashboard with live KPI cards, low-stock alerts (≤ 5 units), inline inventory controls, customer directories, and order fulfillment updates.\n"
        "• To deploy the full-stack system onto production cloud infrastructure (Render) featuring automated continuous deployment from GitHub with custom domain HTTPS."
    )

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 2: TECHNOLOGY STACK
    # -------------------------------------------------------------
    doc.add_heading("CHAPTER 2: TECHNOLOGY STACK & ENVIRONMENTAL ARCHITECTURE", level=1)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(12)
    p.add_run(
        "Every technology chosen in the VEXORA platform was evaluated and selected based on strict criteria of performance, security, developer ergonomics, "
        "and cloud readiness. All technologies documented below were verified directly from the production repository."
    )

    # Tech Stack Table
    t_tech = doc.add_table(rows=8, cols=3)
    t_tech.alignment = WD_TABLE_ALIGNMENT.CENTER
    t_tech.autofit = False
    t_tech.columns[0].width = Inches(1.8)
    t_tech.columns[1].width = Inches(1.8)
    t_tech.columns[2].width = Inches(2.8)

    headers = ["Layer / Subsystem", "Technology Used", "Version & Architectural Role"]
    for j, h in enumerate(headers):
        c = t_tech.cell(0, j)
        set_cell_background(c, "2563eb")
        set_cell_margins(c, 100, 100, 150, 150)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run(h)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    data_tech = [
        ("Frontend Client", "React 19, Vite 8", "Modular SPA, JSX components, hooks (useState, useEffect, useMemo), fast HMR build."),
        ("Frontend Styling", "Pure Vanilla CSS", "Custom responsive design system, flexbox/grid layout, CSS variables, zero runtime overhead."),
        ("Backend Framework", "Python 3.13, Flask 3.1", "Modular Flask REST API organized using 9 Blueprints, Werkzeug WSGI, Gunicorn runtime."),
        ("ORM & Persistence", "SQLAlchemy 2.1, Flask-SQLAlchemy 3.1", "11 relational entities, foreign key constraints, declarative models."),
        ("Database Server", "Render-managed PostgreSQL", "Relational database, ACID transactions, persistent cloud storage."),
        ("Payment Gateway", "Cashfree Payments (Sandbox Mode)", "Test payment gateway, Cashfree JS SDK v3, server-to-server verification via Cashfree REST API."),
        ("Cloud Hosting & DevOps", "Render Platform, GitHub", "Continuous integration & deployment from GitHub repository, automated HTTPS.")
    ]

    for i, row in enumerate(data_tech):
        for j, val in enumerate(row):
            c = t_tech.cell(i+1, j)
            bg = "f8fafc" if i % 2 == 0 else "ffffff"
            set_cell_background(c, bg)
            set_cell_margins(c, 80, 80, 120, 120)
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(val)
            r.font.size = Pt(9)
            if j == 0:
                r.font.bold = True

    doc.add_heading("2.1 Client Layer: React 19 & Vite", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(12)
    p.add_run(
        "React 19 serves as the foundation for the client-side user interface. Its concurrent rendering pipeline and optimized reconciliation engine allow VEXORA "
        "to deliver instantaneous category switching, client-side product filtering, and interactive cart drawers without full page reloads. Vite 8 acts as the "
        "frontend build tool, utilizing native ES modules (ESM) during development and compiling minified Rollup production bundles with CSS code-splitting (262 kB JS, 28 kB CSS)."
    )

    doc.add_heading("2.2 Server Layer: Python 3 & Flask 3.1", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(12)
    p.add_run(
        "The backend API is built using Python 3.13 and Flask 3.1. Flask's lightweight WSGI design provides optimal execution speed with minimal overhead. "
        "The backend codebase is organized as a modular Flask REST API using 9 Blueprints (auth, product, category, cart, wishlist, order, payment, review, admin) "
        "registered in create_app(), cleanly separating routing and database operations. Gunicorn 21.2 is configured as the production WSGI HTTP server."
    )

    doc.add_heading("2.3 Data Layer: Render-managed PostgreSQL & SQLAlchemy", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(12)
    p.add_run(
        "To ensure data persistence across cloud container restarts, VEXORA connects to a Render-managed PostgreSQL database instance. "
        "SQLAlchemy 2.1 (Flask-SQLAlchemy 3.1) provides object-relational mapping, abstracting SQL queries into declarative Python models while enforcing foreign key "
        "constraints, index lookups on SKUs/emails, and automatic schema generation on container boot via backend/seed.py."
    )

    doc.add_heading("2.4 Payment Infrastructure: Cashfree Sandbox Gateway", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(12)
    p.add_run(
        "Payment simulation is handled through the Cashfree Payments API (Version 2025-01-01) operating strictly in Sandbox mode for testing and evaluation without "
        "real financial transactions. It incorporates client-side modal rendering through @cashfreepayments/cashfree-js v1.0.7 and server-side order session generation "
        "and verification via Cashfree REST APIs."
    )

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 3: SYSTEM ARCHITECTURE
    # -------------------------------------------------------------
    doc.add_heading("CHAPTER 3: SYSTEM ARCHITECTURE & HIGH-LEVEL DESIGN", level=1)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(12)
    p.add_run(
        "VEXORA utilizes a decoupled, three-tier cloud-native architecture. The client layer, modular Flask REST API, persistence layer, and external payment "
        "gateway interact through encrypted HTTPS channels using standard JSON data payloads."
    )

    # Insert Architecture Diagram
    arch_img_path = os.path.abspath("Project_Report/diagrams/architecture_diagram.png")
    if os.path.exists(arch_img_path):
        doc.add_picture(arch_img_path, width=Inches(6.2))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(16)
        r_c = p_cap.add_run("Figure 3.1: VEXORA End-to-End System Architecture & Component Interaction")
        r_c.font.size = Pt(9.5)
        r_c.font.italic = True
        r_c.font.bold = True

    doc.add_heading("3.1 Architectural Decomposition", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(12)
    p.add_run(
        "The architecture is partitioned into four primary functional tiers:\n\n"
        "1. Presentation Tier (Client Layer): Hosted on Render as a static site. The React 19 application manages client routing, local authentication state, reactive UI drawers, and invokes the Cashfree JS SDK modal.\n\n"
        "2. Application Tier (REST API Services): Hosted as a Render Python Web Service executing with Gunicorn WSGI workers. The Flask application handles JWT verification, input validation, order status management, inventory updates, and administrative authorization decorators.\n\n"
        "3. Data Persistence Tier (PostgreSQL Database): A Render-managed PostgreSQL instance maintaining 11 normalized relational tables with persistent storage.\n\n"
        "4. Payment Integration Tier (Cashfree Sandbox PG): External payment sandbox gateway handling payment method rendering (UPI, Cards, Net Banking, Wallets) and returning transaction confirmation payloads for testing."
    )

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 4: MODULE DESCRIPTION
    # -------------------------------------------------------------
    doc.add_heading("CHAPTER 4: MODULE DESCRIPTION & FUNCTIONAL SPECIFICATIONS", level=1)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(12)
    p.add_run(
        "VEXORA is structured into functional modules addressing distinct business and customer requirements. Every module described below is fully implemented in the codebase."
    )

    modules = [
        ("4.1 User Authentication & Profile Management",
         "The authentication subsystem provides stateless user identification using JSON Web Tokens (JWT) and PBKDF2/SHA-256 password hashing. "
         "Users register with their full name, email address, phone number, and password. The backend enforces unique constraints on email and phone numbers. "
         "Upon successful authentication, the server issues a signed JWT token stored in browser localStorage. The profile drawer permits users to view and update "
         "their account profile information, phone numbers, and default delivery addresses."),

        ("4.2 Dynamic Product Catalogue, Search & Filtering",
         "The product catalogue delivers real-time product discovery across categories (Mobiles, Laptops, Electronics, Fashion, Home & Kitchen). "
         "Users can execute substring keyword searches across product titles and descriptions. Category filter chips dynamically slice the product collection "
         "without page reloads. Each product card displays product images, category tags, real-time stock levels, current retail pricing, and interactive action buttons."),

        ("4.3 Shopping Cart & Wishlist Subsystems",
         "The shopping cart subsystem allows authenticated users to curate items prior to checkout. Users can increment, decrement, or remove items with automatic "
         "subtotal recalculation. The cart is backed by relational database tables (carts and cart_items), ensuring customer cart items persist across login sessions. "
         "Concurrently, the wishlist module (wishlists table) allows users to bookmark favorite items with quick add-to-cart capabilities."),

        ("4.4 Checkout & Cashfree Payment Integration",
         "The checkout workflow prompts customers for shipping addresses and contact telephone numbers. When the customer confirms 'BUY NOW', the backend creates an "
         "order in pending status, contacts the Cashfree Sandbox API with order amount and customer metadata, and retrieves a secure payment_session_id. The client "
         "initiates the Cashfree checkout interface, allowing customers to simulate payments via UPI, Credit/Debit cards, Net Banking, or test wallets."),

        ("4.5 Order Lifecycle Management & Fulfillment",
         "Orders transition through distinct stages: pending → processing → shipped → delivered (or cancelled). Stock is decremented upon order creation, and automatically "
         "restored if the order is cancelled. When a payment is verified by the Cashfree gateway, the order payment status advances to paid and order status to processing. "
         "Customers can inspect previous orders, itemized line items, and fulfillment stages in the 'My Orders' interface."),

        ("4.6 Verified Customer Reviews & Rating Engine",
         "Customers can author ratings (1 to 5 stars) and textual reviews. The review engine computes arithmetic rating averages and total review counts per product, "
         "rendering star rating breakdowns in the product details modal."),

        ("4.7 Executive Administration Dashboard & Inventory Control",
         "Accessible exclusively to authenticated administrators (role='admin'), the dashboard provides business intelligence KPI cards: Total Revenue (₹), "
         "Total Orders, Total Customers, and Low Stock Alerts. The inventory panel features inline stock adjustment controls (PUT /api/admin/inventory/<id>), "
         "enabling instant updates to product inventory. Administrators can also update order statuses, manage product catalogs, and review the registered customer directory.")
    ]

    for title, desc in modules:
        doc.add_heading(title, level=2)
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.3
        p.paragraph_format.space_after = Pt(10)
        p.add_run(desc)

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 5: DATABASE DESIGN
    # -------------------------------------------------------------
    doc.add_heading("CHAPTER 5: RELATIONAL DATABASE DESIGN", level=1)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(12)
    p.add_run(
        "VEXORA's persistence layer is engineered around a relational schema comprising 11 interconnected entities managed by SQLAlchemy. "
        "The schema establishes clear foreign key relationships and cascade rules where appropriate."
    )

    # Insert ER Diagram
    er_img_path = os.path.abspath("Project_Report/diagrams/er_diagram.png")
    if os.path.exists(er_img_path):
        doc.add_picture(er_img_path, width=Inches(6.2))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(16)
        r_c = p_cap.add_run("Figure 5.1: VEXORA Entity-Relationship Diagram (11 Relational Entities)")
        r_c.font.size = Pt(9.5)
        r_c.font.italic = True
        r_c.font.bold = True

    doc.add_heading("5.1 Relational Table Specifications", level=2)
    
    tables_spec = [
        ("users", [
            ("id", "INTEGER", "PRIMARY KEY, AUTOINCREMENT"),
            ("full_name", "VARCHAR(100)", "NOT NULL, Customer or Admin Name"),
            ("email", "VARCHAR(120)", "NOT NULL, UNIQUE, Indexed"),
            ("password_hash", "VARCHAR(255)", "NOT NULL, PBKDF2/SHA-256 hash"),
            ("phone", "VARCHAR(15)", "UNIQUE, Customer contact number"),
            ("role", "VARCHAR(20)", "NOT NULL, 'customer' or 'admin'"),
            ("is_verified", "BOOLEAN", "DEFAULT FALSE"),
            ("created_at", "TIMESTAMP", "DEFAULT CURRENT_TIMESTAMP")
        ]),
        ("products", [
            ("id", "INTEGER", "PRIMARY KEY, AUTOINCREMENT"),
            ("name", "VARCHAR(150)", "NOT NULL, Product title"),
            ("description", "TEXT", "Product specifications & overview"),
            ("price", "FLOAT", "NOT NULL, Retail price (₹)"),
            ("image_url", "VARCHAR(255)", "Image URL"),
            ("stock_quantity", "INTEGER", "NOT NULL, Available inventory units"),
            ("sku", "VARCHAR(50)", "NOT NULL, UNIQUE, Stock Keeping Unit"),
            ("is_active", "BOOLEAN", "DEFAULT TRUE"),
            ("category_id", "INTEGER", "FOREIGN KEY → categories.id"),
            ("created_at", "TIMESTAMP", "DEFAULT CURRENT_TIMESTAMP")
        ]),
        ("orders", [
            ("id", "INTEGER", "PRIMARY KEY, AUTOINCREMENT"),
            ("order_number", "VARCHAR(50)", "NOT NULL, UNIQUE (e.g., VEX-0C9935B803)"),
            ("total_amount", "FLOAT", "NOT NULL, Total order value (₹)"),
            ("status", "VARCHAR(30)", "'pending', 'processing', 'shipped', 'delivered', 'cancelled'"),
            ("payment_status", "VARCHAR(30)", "'pending', 'paid', 'failed'"),
            ("shipping_address", "TEXT", "NOT NULL, Delivery address"),
            ("user_id", "INTEGER", "FOREIGN KEY → users.id"),
            ("created_at", "TIMESTAMP", "DEFAULT CURRENT_TIMESTAMP")
        ]),
        ("payments", [
            ("id", "INTEGER", "PRIMARY KEY, AUTOINCREMENT"),
            ("order_id", "INTEGER", "FOREIGN KEY → orders.id (UNIQUE)"),
            ("payment_id", "VARCHAR(150)", "UNIQUE, Payment ID"),
            ("payment_method", "VARCHAR(50)", "Payment instrument (UPI, Card, Wallet)"),
            ("amount", "FLOAT", "NOT NULL, Transaction amount"),
            ("status", "VARCHAR(30)", "NOT NULL, 'pending', 'success', 'failed'"),
            ("transaction_reference", "VARCHAR(150)", "Cashfree payment ID reference"),
            ("cashfree_order_id", "VARCHAR(150)", "UNIQUE, Cashfree PG Order Reference"),
            ("cashfree_payment_session_id", "TEXT", "Cashfree Checkout Session Token"),
            ("created_at", "TIMESTAMP", "DEFAULT CURRENT_TIMESTAMP")
        ])
    ]

    for t_name, cols in tables_spec:
        p_t = doc.add_paragraph()
        p_t.paragraph_format.space_before = Pt(8)
        p_t.paragraph_format.space_after = Pt(4)
        p_t.add_run(f"Table: {t_name}").font.bold = True
        
        t = doc.add_table(rows=len(cols)+1, cols=3)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        t.autofit = False
        t.columns[0].width = Inches(1.8)
        t.columns[1].width = Inches(1.8)
        t.columns[2].width = Inches(2.8)

        # Header
        for j, h in enumerate(["Column Name", "Data Type", "Constraints & Description"]):
            c = t.cell(0, j)
            set_cell_background(c, "334155")
            set_cell_margins(c, 80, 80, 100, 100)
            p = c.paragraphs[0]
            r = p.add_run(h)
            r.font.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
            r.font.size = Pt(8.5)

        for i, (col, dtype, desc) in enumerate(cols):
            for j, val in enumerate([col, dtype, desc]):
                c = t.cell(i+1, j)
                set_cell_background(c, "f8fafc" if i % 2 == 0 else "ffffff")
                set_cell_margins(c, 60, 60, 80, 80)
                p = c.paragraphs[0]
                r = p.add_run(val)
                r.font.size = Pt(8)
                if j == 0:
                    r.font.bold = True

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 6: CASHFREE PAYMENT INTEGRATION
    # -------------------------------------------------------------
    doc.add_heading("CHAPTER 6: CASHFREE PAYMENT GATEWAY INTEGRATION (SANDBOX MODE)", level=1)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(12)
    p.add_run(
        "VEXORA integrates the Cashfree Payment Gateway (v2025-01-01) configured in Sandbox Mode. "
        "All transactions are simulations using official Cashfree test instruments, allowing verification without real money or live financial transactions."
    )

    # Insert Sequence Diagram
    seq_img_path = os.path.abspath("Project_Report/diagrams/payment_flow_diagram.png")
    if os.path.exists(seq_img_path):
        doc.add_picture(seq_img_path, width=Inches(6.2))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(16)
        r_c = p_cap.add_run("Figure 6.1: Cashfree Sandbox Two-Step Verification Sequence Diagram")
        r_c.font.size = Pt(9.5)
        r_c.font.italic = True
        r_c.font.bold = True

    doc.add_heading("6.1 Two-Step Transaction Lifecycle", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(12)
    p.add_run(
        "Phase 1: Order Tokenization (Server-to-Server)\n"
        "When the customer confirms checkout, the React frontend submits shipping details to POST /api/orders/. The Flask backend creates an "
        "order record with status pending and decrements stock. The backend then initiates an HTTPS POST request to Cashfree (https://sandbox.cashfree.com/pg/orders) "
        "transmitting the unique order ID, amount, customer ID, and return URL. Cashfree verifies the credentials (CASHFREE_CLIENT_ID and CASHFREE_CLIENT_SECRET) "
        "and returns a single-use payment_session_id.\n\n"
        "Phase 2: Client Checkout & Redirection\n"
        "The client receives the payment_session_id and invokes the Cashfree SDK (cashfree.checkout({ paymentSessionId, redirectTarget: '_self' })). "
        "The customer is presented with Cashfree's hosted checkout UI displaying supported test payment methods (UPI, Cards, Net Banking, Test Wallets).\n\n"
        "Phase 3: Server-to-Server API Verification\n"
        "Upon completing the test payment simulation, Cashfree redirects the customer back to the VEXORA return endpoint (/payment/return?order_id=...). "
        "The frontend invokes POST /api/payments/{order_id}/verify. VEXORA does not rely solely on client parameters; the backend queries Cashfree's API "
        "directly (GET /orders/{cashfree_order_id} and GET /orders/{cashfree_order_id}/payments) to confirm that payment status is genuinely SUCCESS and "
        "currency is INR. Upon confirmation, the backend marks the order payment status as paid and order status as processing."
    )

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 7: LIVE APPLICATION SCREENSHOTS
    # -------------------------------------------------------------
    doc.add_heading("CHAPTER 7: LIVE DEPLOYED APPLICATION SCREENSHOTS", level=1)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(12)
    p.add_run(
        "The following screenshots were captured directly from the live, production-deployed VEXORA web application "
        "(Frontend: https://vexora-frontend.onrender.com/ | Backend API: https://vexora-api-xy1g.onrender.com/). "
        "All screens represent genuine application states running against the live Render-managed PostgreSQL database and Cashfree Sandbox gateway."
    )

    shots = [
        ("01_live_homepage_hero.png", "Figure 7.1: VEXORA Live Storefront Homepage", "Hero banner, brand identity, real-time search bar, category navigation chips, and responsive header."),
        ("02_live_product_catalogue.png", "Figure 7.2: Live Product Catalogue Grid", "Dynamic product grid displaying products loaded directly from the Render-managed PostgreSQL database with live pricing and stock levels."),
        ("03_live_product_search_filter.png", "Figure 7.3: Instant Search & Keyword Filtering", "Client-side substring search filtering active catalog products for keyword 'MacBook' dynamically without full page reload."),
        ("04_live_product_details_modal.png", "Figure 7.4: Product Specifications & Detail Modal", "Interactive modal displaying full technical specifications, SKU codes, pricing, stock levels, and Buy Now / Add to Cart action buttons."),
        ("05_live_customer_reviews.png", "Figure 7.5: Customer Reviews & Rating Section", "Customer review cards showing star ratings, timestamps, and interactive submission form."),
        ("06_live_login_modal.png", "Figure 7.6: Authentication & Sign-In Interface", "Stateless JWT authentication modal supporting customer and administrator login with input validation."),
        ("07_live_register_modal.png", "Figure 7.7: New Customer Registration Form", "Customer account creation form with phone and email uniqueness validation."),
        ("08_live_customer_profile.png", "Figure 7.8: Customer Profile Drawer", "Slide-out profile drawer displaying saved customer contact details, phone number, and address."),
        ("09_live_cart_drawer.png", "Figure 7.9: Interactive Shopping Cart Drawer", "Cart drawer showing itemized selections, dynamic quantity counters, unit prices, and checkout trigger."),
        ("10_live_wishlist_drawer.png", "Figure 7.10: Customer Wishlist Collection", "Wishlist drawer allowing users to bookmark favorite items with quick add-to-cart functionality."),
        ("11_live_checkout_modal.png", "Figure 7.11: Checkout & Shipping Address Input", "Order checkout modal capturing delivery address and customer contact before initiating gateway handshake."),
        ("19_live_cashfree_sandbox_methods.png", "Figure 7.12: Cashfree Sandbox Payment Interface", "Genuine Cashfree hosted checkout page rendering available payment methods (Test Wallet, UPI, Cards, Net Banking)."),
        ("20_live_cashfree_simulation_success.png", "Figure 7.13: Cashfree Sandbox OTP & Success Simulation", "Cashfree payment simulator interface verifying test OTP '111000' and SUCCESS transaction state."),
        ("21_live_order_success_confirmation.png", "Figure 7.14: VEXORA Order Confirmation Screen", "Post-payment verification banner confirming order number, payment reference ID, and success confirmation."),
        ("12_live_orders_history.png", "Figure 7.15: Customer Orders History View", "Customer order history table displaying placed orders, payment status ('paid'), and order fulfillment stage."),
        ("13_live_admin_dashboard_kpis.png", "Figure 7.16: Executive Admin Analytics Dashboard", "Administrative KPI dashboard displaying store revenue (₹), total orders, registered customer counts, and stock alerts."),
        ("14_live_admin_inventory_management.png", "Figure 7.17: Admin Inventory & Stock Management", "Inventory control table featuring inline stock adjusters, product catalog forms, and category taxonomies."),
        ("15_live_admin_orders_management.png", "Figure 7.18: Admin Order Fulfillment Workflow", "Admin order tracking panel enabling status progression (pending → processing → shipped → delivered)."),
        ("16_live_admin_customer_directory.png", "Figure 7.19: Admin Registered Customer Directory", "Directory table listing registered users, email addresses, contact numbers, and account registration dates."),
        ("17_live_mobile_responsive_view.png", "Figure 7.20: Mobile Responsive Viewport (390×844)", "Demonstrates mobile responsiveness with adaptive flex grids, collapsible menus, and touch targets."),
        ("18_live_backend_health_api.png", "Figure 7.21: Production Backend Health Check API", "Live JSON response from https://vexora-api-xy1g.onrender.com/api/health confirming operational status.")
    ]

    for filename, caption, explanation in shots:
        shot_path = os.path.abspath(os.path.join("Project_Report/VEXORA_Screenshots", filename))
        if os.path.exists(shot_path):
            doc.add_picture(shot_path, width=Inches(5.8))
            p_c = doc.add_paragraph()
            p_c.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_c.paragraph_format.space_before = Pt(4)
            p_c.paragraph_format.space_after = Pt(2)
            r_cap = p_c.add_run(caption)
            r_cap.font.bold = True
            r_cap.font.size = Pt(9.5)
            
            p_e = doc.add_paragraph()
            p_e.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_e.paragraph_format.space_after = Pt(14)
            r_exp = p_e.add_run(explanation)
            r_exp.font.italic = True
            r_exp.font.size = Pt(8.5)
            r_exp.font.color.rgb = RGBColor(71, 85, 105)

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 8: API DOCUMENTATION
    # -------------------------------------------------------------
    doc.add_heading("CHAPTER 8: REST API DOCUMENTATION (SELECTED ENDPOINTS)", level=1)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(12)
    p.add_run(
        "VEXORA implements RESTful endpoints structured across 9 modular Flask Blueprints. All endpoints communicate via JSON payloads. "
        "Protected customer endpoints require a valid Bearer token in the Authorization header. Admin endpoints enforce the @admin_required decorator. "
        "The table below documents selected core API endpoints verified in the application code."
    )

    api_endpoints = [
        ("POST", "/api/auth/register", "Public", "Register new customer account with name, email, phone, password."),
        ("POST", "/api/auth/login", "Public", "Authenticate user credentials; returns JWT access token and user object."),
        ("GET", "/api/auth/profile", "Customer / Admin", "Retrieve current authenticated user profile details."),
        ("PUT", "/api/auth/profile", "Customer / Admin", "Update user profile details (name, phone, delivery address)."),
        ("GET", "/api/categories/", "Public", "Retrieve list of all product categories."),
        ("GET", "/api/products/", "Public", "List active catalog products with optional category and search filters."),
        ("GET", "/api/products/<int:product_id>", "Public", "Fetch detailed specifications and data for a single product."),
        ("POST", "/api/cart/items", "Customer", "Add product to customer's shopping cart."),
        ("GET", "/api/cart/", "Customer", "Retrieve current customer shopping cart items and calculated subtotal."),
        ("PUT", "/api/cart/items/<int:product_id>", "Customer", "Update quantity of a specific product in the shopping cart."),
        ("DELETE", "/api/cart/items/<int:product_id>", "Customer", "Remove a specific product from the shopping cart."),
        ("DELETE", "/api/cart/clear", "Customer", "Clear all items from the customer shopping cart."),
        ("GET", "/api/wishlist/", "Customer", "Retrieve user's saved wishlist products."),
        ("POST", "/api/wishlist/<int:product_id>", "Customer", "Add product to customer wishlist."),
        ("DELETE", "/api/wishlist/<int:product_id>", "Customer", "Remove product from customer wishlist."),
        ("POST", "/api/orders/", "Customer", "Create new order from cart or direct 'BUY NOW' with shipping address."),
        ("GET", "/api/orders/", "Customer", "Retrieve authenticated customer's order history and statuses."),
        ("PUT", "/api/orders/<int:order_id>/cancel", "Customer", "Cancel an existing order and restore inventory stock."),
        ("POST", "/api/payments/<int:order_id>", "Customer", "Initiate Cashfree Sandbox session; returns payment_session_id."),
        ("POST", "/api/payments/<int:order_id>/verify", "Customer", "Verify payment status via Cashfree APIs; updates order to paid."),
        ("GET", "/api/reviews/<int:product_id>", "Public", "Retrieve customer reviews and computed average rating for product."),
        ("POST", "/api/reviews/<int:product_id>", "Customer", "Submit verified 1-5 star review and text commentary for product."),
        ("GET", "/api/admin/dashboard", "Admin Only", "Retrieve KPI analytics: revenue, orders, customers, stock alerts."),
        ("GET", "/api/admin/inventory", "Admin Only", "Retrieve complete inventory stock levels and threshold alerts."),
        ("PUT", "/api/admin/inventory/<int:product_id>", "Admin Only", "Update stock quantity for a product in inventory."),
        ("GET", "/api/admin/orders", "Admin Only", "List all customer orders across store with fulfillment controls."),
        ("PUT", "/api/admin/orders/<int:order_id>/status", "Admin Only", "Update order status (pending → processing → shipped → delivered)."),
        ("GET", "/api/admin/customers", "Admin Only", "Retrieve directory of all registered customers and account details."),
        ("GET", "/api/health", "Public", "System health check endpoint returning operational status.")
    ]

    t_api = doc.add_table(rows=len(api_endpoints)+1, cols=4)
    t_api.alignment = WD_TABLE_ALIGNMENT.CENTER
    t_api.autofit = False
    t_api.columns[0].width = Inches(0.8)
    t_api.columns[1].width = Inches(2.3)
    t_api.columns[2].width = Inches(1.2)
    t_api.columns[3].width = Inches(2.1)

    for j, h in enumerate(["Method", "Endpoint Route", "Access Level", "Purpose & Description"]):
        c = t_api.cell(0, j)
        set_cell_background(c, "0f172a")
        set_cell_margins(c, 80, 80, 100, 100)
        p = c.paragraphs[0]
        r = p.add_run(h)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)
        r.font.size = Pt(8.5)

    for i, (m, r, a, d) in enumerate(api_endpoints):
        for j, val in enumerate([m, r, a, d]):
            c = t_api.cell(i+1, j)
            set_cell_background(c, "f8fafc" if i % 2 == 0 else "ffffff")
            set_cell_margins(c, 60, 60, 80, 80)
            p = c.paragraphs[0]
            r_run = p.add_run(val)
            r_run.font.size = Pt(7.5)
            if j == 0:
                r_run.font.bold = True
                if m == "POST":
                    r_run.font.color.rgb = RGBColor(22, 101, 52)
                elif m == "GET":
                    r_run.font.color.rgb = RGBColor(30, 64, 175)
                elif m == "PUT":
                    r_run.font.color.rgb = RGBColor(161, 98, 7)
                elif m == "DELETE":
                    r_run.font.color.rgb = RGBColor(185, 28, 28)

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 9: TESTING & QUALITY ASSURANCE
    # -------------------------------------------------------------
    doc.add_heading("CHAPTER 9: TESTING, QUALITY ASSURANCE & VERIFICATION", level=1)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(12)
    p.add_run(
        "A systematic testing matrix was executed across all user workflows on the live production deployment. "
        "Tests were executed manually via browser and through automated HTTP verification scripts using Cashfree Sandbox mode. "
        "All 20 test cases documented in Table 9.1 were executed and passed."
    )

    tests = [
        ("TC-01", "Health Check", "Automated API", "GET /api/health", "HTTP 200, status='healthy'", "PASSED"),
        ("TC-02", "Product Listing", "Automated API", "GET /api/products/", "HTTP 200, list of products", "PASSED"),
        ("TC-03", "Search Filter", "Manual Browser", "Search 'MacBook' in UI", "Filter grid to matching titles", "PASSED"),
        ("TC-04", "Registration", "Manual / API", "POST /api/auth/register", "HTTP 201, account created", "PASSED"),
        ("TC-05", "Duplicate Email", "Automated API", "Register existing email", "HTTP 409 Conflict", "PASSED"),
        ("TC-06", "Customer Login", "Manual / API", "POST /api/auth/login", "HTTP 200, JWT token returned", "PASSED"),
        ("TC-07", "Cart Addition", "Manual / API", "POST /api/cart/items", "HTTP 201, item added to cart", "PASSED"),
        ("TC-08", "Cart Quantity", "Manual / API", "PUT /api/cart/items/<id>", "Quantity & subtotal updated", "PASSED"),
        ("TC-09", "Wishlist Toggle", "Manual Browser", "POST /api/wishlist/<id>", "Product saved in wishlist", "PASSED"),
        ("TC-10", "Order Creation", "Manual / API", "POST /api/orders/", "HTTP 201, order status='pending'", "PASSED"),
        ("TC-11", "Cashfree Session", "Manual / API", "POST /api/payments/<id>", "HTTP 201, payment_session_id", "PASSED"),
        ("TC-12", "Sandbox Payment", "Manual Browser", "Test Wallet OTP 111000", "Cashfree simulator shows SUCCESS", "PASSED"),
        ("TC-13", "Payment Verify", "Manual / API", "POST /payments/<id>/verify", "HTTP 200, order marked paid", "PASSED"),
        ("TC-14", "Stock Management", "Manual / API", "Order placement & cancel", "Stock decrements / restores", "PASSED"),
        ("TC-15", "Review Submit", "Manual / API", "POST /api/reviews/<id>", "HTTP 201, review saved", "PASSED"),
        ("TC-16", "Admin Auth Guard", "Automated API", "Non-admin access to admin API", "HTTP 403 Forbidden", "PASSED"),
        ("TC-17", "Admin KPIs", "Manual / API", "GET /api/admin/dashboard", "HTTP 200, KPI statistics", "PASSED"),
        ("TC-18", "Admin Stock Update", "Manual / API", "PUT /api/admin/inventory/<id>", "HTTP 200, stock updated", "PASSED"),
        ("TC-19", "Admin Order Status", "Manual / API", "PUT /api/admin/orders/<id>/status", "HTTP 200, status updated", "PASSED"),
        ("TC-20", "Mobile Layout", "Manual Browser", "Viewport 390×844", "Fluid layout without overflow", "PASSED")
    ]

    t_tst = doc.add_table(rows=len(tests)+1, cols=6)
    t_tst.alignment = WD_TABLE_ALIGNMENT.CENTER
    t_tst.autofit = False
    t_tst.columns[0].width = Inches(0.8)
    t_tst.columns[1].width = Inches(1.3)
    t_tst.columns[2].width = Inches(1.1)
    t_tst.columns[3].width = Inches(1.4)
    t_tst.columns[4].width = Inches(1.4)
    t_tst.columns[5].width = Inches(0.8)

    for j, h in enumerate(["Test ID", "Feature Tested", "Test Type", "Input / Action", "Expected Result", "Status"]):
        c = t_tst.cell(0, j)
        set_cell_background(c, "1e293b")
        set_cell_margins(c, 80, 80, 80, 80)
        p = c.paragraphs[0]
        r = p.add_run(h)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)
        r.font.size = Pt(8)

    for i, (tid, feat, ttype, act, exp, stat) in enumerate(tests):
        for j, val in enumerate([tid, feat, ttype, act, exp, stat]):
            c = t_tst.cell(i+1, j)
            set_cell_background(c, "f8fafc" if i % 2 == 0 else "ffffff")
            set_cell_margins(c, 60, 60, 60, 60)
            p = c.paragraphs[0]
            r_run = p.add_run(val)
            r_run.font.size = Pt(7.5)
            if j == 0:
                r_run.font.bold = True
            if j == 5:
                r_run.font.bold = True
                r_run.font.color.rgb = RGBColor(22, 101, 52)

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 10: DEPLOYMENT & DEVOPS
    # -------------------------------------------------------------
    doc.add_heading("CHAPTER 10: CLOUD DEPLOYMENT & DEVOPS ARCHITECTURE", level=1)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(12)
    p.add_run(
        "VEXORA is deployed on Render with continuous delivery synchronized directly with the public GitHub repository. "
        "The deployment architecture comprises:\n\n"
        "• React/Vite Frontend: Deployed as a Render Static Site with continuous build from the repository (npm install && npm run build) and SPA routing rewrites.\n"
        "• Flask Backend API: Deployed as a Render Python Web Service executing via Gunicorn WSGI.\n"
        "• Render-managed PostgreSQL: Persistent managed cloud relational database providing persistence across service restarts.\n"
        "• GitHub Repository Integration: Continuous deployment triggers automatic rebuilds upon pushing commits to the main branch.\n"
        "• Cashfree Sandbox Payment Gateway: Connected via environment variables for simulated payment processing.\n\n"
        "Live Cloud Infrastructure Endpoints:\n"
        "• Live Web Application: https://vexora-frontend.onrender.com/\n"
        "• Production Backend API: https://vexora-api-xy1g.onrender.com/\n"
        "• Public GitHub Repository: https://github.com/chethan-0427/VEXORA"
    )

    doc.add_heading("10.1 Production Environment Variables", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(12)
    p.add_run(
        "Production environment variables are configured in the Render service dashboard and injected into containers at runtime:\n\n"
        "• DATABASE_URL: Render-managed PostgreSQL connection string.\n"
        "• SECRET_KEY & JWT_SECRET_KEY: Cryptographic keys for session and token signing.\n"
        "• CASHFREE_CLIENT_ID & CASHFREE_CLIENT_SECRET: Sandbox API merchant credentials.\n"
        "• CASHFREE_ENV: Set to sandbox for safe evaluation.\n"
        "• VITE_API_BASE_URL: Injected during frontend build, routing all API calls to https://vexora-api-xy1g.onrender.com."
    )

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 11 & 12: SECURITY & CONCLUSION
    # -------------------------------------------------------------
    doc.add_heading("CHAPTER 11: SECURITY CONSIDERATIONS & DATA PROTECTION", level=1)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(12)
    p.add_run(
        "VEXORA implements standard web application security practices across the frontend, API, and database layers:\n\n"
        "1. Password Hashing: User passwords are never stored in plain text. VEXORA uses Werkzeug's generate_password_hash applying the PBKDF2 algorithm with SHA-256 and salt.\n"
        "2. Stateless JWT Authorization: Authentication is governed by signed JSON Web Tokens (JWT) using HMAC-SHA256 signatures with configured expiration windows. Administrative routes enforce the @admin_required decorator, validating token authenticity and user role attributes.\n"
        "3. Cross-Origin Resource Sharing (CORS): Flask-CORS controls authorized origins, allowing local development and the deployed frontend domain.\n"
        "4. SQL Injection Defense: All database interactions utilize SQLAlchemy's Object-Relational Mapper with parameterized queries, protecting against SQL injection vulnerabilities.\n"
        "5. Server-to-Server Payment Verification: Payment status is verified by the backend querying Cashfree's REST APIs directly before marking orders as paid."
    )

    doc.add_heading("CHAPTER 12: LIMITATIONS & FUTURE ROADMAP", level=1)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(12)
    p.add_run(
        "• Asynchronous Webhook Processing: Currently, payment verification executes via return redirect verification in Sandbox mode. Future iterations can incorporate asynchronous Cashfree webhooks backed by task queues (such as Celery with Redis) for high-concurrency event ingestion.\n"
        "• Cloud Image Storage: Product images currently link to external image URLs. Future roadmaps include direct multi-part S3 / Cloudinary upload pipelines for administrative image management.\n"
        "• Full-Text Search Engine: Keyword search currently uses SQL substring matching. Integrating PostgreSQL tsvector full-text search with fuzzy matching will enhance catalog exploration speed."
    )

    doc.add_heading("CHAPTER 13: CONCLUSION", level=1)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(12)
    p.add_run(
        "The VEXORA project demonstrates the design, full-stack implementation, and cloud deployment of an e-commerce and inventory management platform. "
        "By decoupling the React 19 single-page application from the modular Flask 3.1 REST API services and backing the persistence tier with a Render-managed "
        "PostgreSQL relational database, the architecture provides a responsive customer storefront and unified administrative controls.\n\n"
        "The integration of the Cashfree Payment Gateway in Sandbox mode provides a functional two-step transactional lifecycle that updates order payment status "
        "and inventory levels upon verification. Testing across 20 test cases and successful live deployment on Render validate that VEXORA satisfies academic "
        "requirements for a major project submission."
    )

    doc.add_heading("CHAPTER 14: REFERENCES", level=1)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(12)
    p.add_run(
        "1. React 19 Official Documentation. \"Concurrent Rendering & Actions in React 19.\" Meta Open Source, 2024. Available: https://react.dev/\n"
        "2. Vite Documentation. \"Next Generation Frontend Tooling.\" Evan You & Vite Contributors, 2024. Available: https://vite.dev/\n"
        "3. Pallets Projects. \"Flask Documentation (v3.1.x) – A Python Microframework.\" 2024. Available: https://flask.palletsprojects.com/\n"
        "4. Bayer, M. \"SQLAlchemy 2.0 Documentation: The Database Toolkit for Python.\" 2024. Available: https://www.sqlalchemy.org/\n"
        "5. The PostgreSQL Global Development Group. \"PostgreSQL Documentation.\" 2024. Available: https://www.postgresql.org/docs/\n"
        "6. Cashfree Payments Developer Documentation. \"PG API v2025-01-01 & Cashfree JS SDK Guide.\" Cashfree Payments India Pvt. Ltd., 2024. Available: https://docs.cashfree.com/\n"
        "7. Render Platform Documentation. \"Deploying Web Services, Static Sites, and Managed PostgreSQL.\" Render Services Inc., 2024. Available: https://render.com/docs/\n"
        "8. Field, R. & Rescorla, E. \"The Transport Layer Security (TLS) Protocol Version 1.3.\" RFC 8446, IETF, 2018.\n"
        "9. Jones, M., Bradley, J., & Sakimura, N. \"JSON Web Token (JWT).\" RFC 7519, IETF, 2015."
    )

    output_path = os.path.abspath("Project_Report/VEXORA_Final_Project_Report.docx")
    doc.save(output_path)
    print(f"[SUCCESS] Complete DOCX Report created -> {output_path} ({os.path.getsize(output_path)} bytes)")

if __name__ == "__main__":
    create_report()
