#!/usr/bin/env python3
"""
Generate Product Requirements Document for A Full Service Auto
"""
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from datetime import datetime

def add_toc(doc):
    """Add table of contents"""
    paragraph = doc.add_paragraph()
    run = paragraph.add_run()
    fldChar = OxmlElement('w:fldChar')
    fldChar.set(qn('w:fldCharType'), 'begin')
    
    instrText = OxmlElement('w:instrText')
    instrText.set(qn('xml:space'), 'preserve')
    instrText.text = 'TOC \\o "1-3" \\h \\z \\u'
    
    fldChar2 = OxmlElement('w:fldChar')
    fldChar2.set(qn('w:fldCharType'), 'separate')
    
    fldChar3 = OxmlElement('w:fldChar')
    fldChar3.set(qn('w:fldCharType'), 'end')
    
    r_element = run._element
    r_element.append(fldChar)
    r_element.append(instrText)
    r_element.append(fldChar2)
    r_element.append(fldChar3)

def set_cell_background(cell, color):
    """Set cell background color"""
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    
    cell_pr = cell._element.get_or_add_tcPr()
    cell_shading = OxmlElement('w:shd')
    cell_shading.set(qn('w:fill'), color)
    cell_pr.append(cell_shading)

def create_prd():
    """Create the Product Requirements Document"""
    doc = Document()
    
    # Set default font
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Arial'
    font.size = Pt(11)
    
    # Title Page
    title = doc.add_heading('A Full Service Auto', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    subtitle = doc.add_paragraph('Product Requirements Document')
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle_run = subtitle.runs[0]
    subtitle_run.font.size = Pt(16)
    subtitle_run.font.color.rgb = RGBColor(64, 64, 64)
    
    doc.add_paragraph()
    
    # Document info
    info_para = doc.add_paragraph()
    info_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    info_para.add_run(f'Version: 1.0\n').bold = True
    info_para.add_run(f'Date: {datetime.now().strftime("%B %d, %Y")}\n')
    info_para.add_run('Status: Draft for Development')
    
    doc.add_page_break()
    
    # Executive Summary
    doc.add_heading('Executive Summary', 1)
    doc.add_paragraph(
        'A Full Service Auto is a comprehensive, AI-powered inventory management and point-of-sale '
        'system designed specifically for auto parts stores. The application combines traditional retail '
        'operations with cutting-edge artificial intelligence to revolutionize how auto parts stores '
        'diagnose vehicle problems, manage inventory, and serve customers.'
    )
    
    doc.add_paragraph(
        'The system leverages Google\'s Gemini 2.5 Pro AI to provide multimodal diagnostic capabilities, '
        'analyzing audio recordings of engine sounds, photographs of vehicle components, and text descriptions '
        'to identify potential issues and recommend specific parts from the store\'s inventory. This creates '
        'a seamless workflow from customer complaint to diagnosis to parts ordering and payment processing.'
    )
    
    # Key Highlights
    doc.add_heading('Key Highlights', 2)
    highlights = [
        'Multimodal AI diagnostics using audio, visual, and text analysis',
        'Full inventory management for up to 10,000 unique parts',
        'PCI DSS v4.0 compliant payment processing via Stripe',
        'Role-based access control with enterprise-grade security',
        'Barcode/UPC scanning for rapid inventory operations',
        'Automated work order generation from AI diagnostics',
        'Real-time inventory tracking and low-stock alerts',
        'Comprehensive audit logging for compliance'
    ]
    
    for highlight in highlights:
        doc.add_paragraph(highlight, style='List Bullet')
    
    doc.add_page_break()
    
    # Table of Contents placeholder
    doc.add_heading('Table of Contents', 1)
    doc.add_paragraph('(Right-click and select "Update Field" to generate table of contents)')
    doc.add_page_break()
    
    # 1. Product Overview
    doc.add_heading('1. Product Overview', 1)
    
    doc.add_heading('1.1 Vision', 2)
    doc.add_paragraph(
        'To create the most intelligent and user-friendly auto parts management system that empowers '
        'mechanics and store staff to diagnose vehicle problems accurately and efficiently while maintaining '
        'robust inventory control and secure payment processing.'
    )
    
    doc.add_heading('1.2 Target Market', 2)
    doc.add_paragraph(
        'The primary market consists of:'
    )
    market_segments = [
        'Independent auto parts stores (1-10 locations)',
        'Small to medium-sized auto repair shops with parts inventory',
        'Mobile mechanics requiring diagnostic and inventory tools',
        'Franchise auto parts retailers seeking to enhance operations'
    ]
    for segment in market_segments:
        doc.add_paragraph(segment, style='List Bullet')
    
    doc.add_heading('1.3 Success Metrics', 2)
    
    # Success metrics table
    table = doc.add_table(rows=5, cols=3)
    table.style = 'Light Grid Accent 1'
    
    headers = ['Metric', '2026 Target', 'Description']
    for i, header in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = header
        cell.paragraphs[0].runs[0].bold = True
        set_cell_background(cell, 'D5E8F0')
    
    metrics = [
        ('Parts Markup', '35-45%', 'Real-time tracking of parts markup vs. COGS'),
        ('Basket Growth', '+20% YoY', 'AI-suggested parts increasing basket size'),
        ('Inventory Turns', '6-8/year', 'Efficient stock movement'),
        ('Order Accuracy', '98%', 'Immediate stock availability preventing lost sales')
    ]
    
    for i, (metric, target, desc) in enumerate(metrics, 1):
        table.rows[i].cells[0].text = metric
        table.rows[i].cells[1].text = target
        table.rows[i].cells[2].text = desc
    
    doc.add_page_break()
    
    # 2. User Personas
    doc.add_heading('2. User Personas', 1)
    
    personas = [
        {
            'name': 'Store Manager / Administrator',
            'role': 'Full system oversight and configuration',
            'needs': [
                'Complete visibility into store operations',
                'User management and role assignment capabilities',
                'Financial reporting and analytics',
                'Inventory configuration and pricing control',
                'Audit trail access for compliance'
            ],
            'pain_points': [
                'Difficulty tracking profitability by part category',
                'Manual inventory counts are time-consuming',
                'Limited visibility into staff activities',
                'Complex compliance requirements'
            ]
        },
        {
            'name': 'Cashier / Sales Staff',
            'role': 'Point of sale operations',
            'needs': [
                'Fast product lookup by name, SKU, or barcode',
                'Simple checkout flow',
                'Ability to process returns and refunds',
                'Quick customer service without system delays'
            ],
            'pain_points': [
                'Slow systems during peak hours',
                'Complex product lookup processes',
                'Payment processing errors',
                'Lack of product knowledge for recommendations'
            ]
        },
        {
            'name': 'Inventory Clerk',
            'role': 'Stock management and receiving',
            'needs': [
                'Efficient receiving and stocking workflows',
                'Barcode scanning for inventory updates',
                'Low-stock alerts and reorder suggestions',
                'Stock-take tools for physical counts'
            ],
            'pain_points': [
                'Manual data entry errors',
                'Difficulty locating products in warehouse',
                'No automated reorder points',
                'Time-consuming physical inventory processes'
            ]
        },
        {
            'name': 'Mechanic / Technician',
            'role': 'Vehicle diagnostics and repair',
            'needs': [
                'Quick and accurate diagnostic assistance',
                'Ability to capture audio/photos of issues',
                'Immediate part availability confirmation',
                'Work order creation from diagnostics'
            ],
            'pain_points': [
                'Misdiagnosis leading to wrong part orders',
                'Time wasted researching issues',
                'Difficulty explaining problems to parts staff',
                'Waiting for part availability confirmation'
            ]
        }
    ]
    
    for persona in personas:
        doc.add_heading(persona['name'], 2)
        doc.add_paragraph(f"Role: {persona['role']}").runs[0].italic = True
        
        doc.add_heading('Needs:', 3)
        for need in persona['needs']:
            doc.add_paragraph(need, style='List Bullet')
        
        doc.add_heading('Pain Points:', 3)
        for pain in persona['pain_points']:
            doc.add_paragraph(pain, style='List Bullet')
    
    doc.add_page_break()
    
    # 3. Core Features
    doc.add_heading('3. Core Features & Requirements', 1)
    
    doc.add_heading('3.1 AI-Powered Diagnostics Engine', 2)
    doc.add_paragraph(
        'The diagnostic engine represents the system\'s most innovative feature, combining multiple '
        'data sources to provide accurate vehicle problem diagnosis.'
    )
    
    doc.add_heading('Multimodal Input Processing:', 3)
    diagnostic_features = [
        'Audio Analysis: Captures 10-second engine audio clips and performs frequency analysis '
        'to identify rhythmic vs. non-rhythmic anomalies (knocks vs. squeals)',
        
        'Visual Inspection: Analyzes uploaded photos of vehicle components (belts, hoses, '
        'fluids, etc.) to identify wear patterns, cracks, leaks, and other visual indicators',
        
        'Text Context: Processes mechanic or customer descriptions of symptoms, including '
        'when the problem occurs, driving conditions, and recent maintenance history',
        
        'Expert Reasoning: Combines all inputs with automotive knowledge to provide '
        'confidence-scored diagnoses with specific part recommendations'
    ]
    
    for feature in diagnostic_features:
        doc.add_paragraph(feature, style='List Bullet')
    
    doc.add_heading('Output Format:', 3)
    doc.add_paragraph(
        'The system returns a structured JSON response containing:'
    )
    
    output_fields = [
        'Primary diagnosis with confidence score (0-1)',
        'Detailed reasoning from audio, visual, and contextual evidence',
        'Top 3 potential root causes',
        'Required parts list with generic names and OEM numbers',
        'Estimated labor hours for repair',
        'Severity assessment and urgency level'
    ]
    
    for field in output_fields:
        doc.add_paragraph(field, style='List Bullet')
    
    doc.add_heading('3.2 Inventory Management System', 2)
    doc.add_paragraph(
        'Comprehensive CRUD operations for managing up to 10,000 unique auto parts with '
        'quantities up to 100 per SKU.'
    )
    
    doc.add_heading('Product Attributes:', 3)
    attributes_table = doc.add_table(rows=11, cols=2)
    attributes_table.style = 'Light List Accent 1'
    
    attributes = [
        ('Field', 'Description'),
        ('Part Name', 'Common name of the part'),
        ('SKU', 'Store keeping unit (internal identifier)'),
        ('UPC/Barcode', 'Universal product code for scanning'),
        ('Description', 'Detailed part description and specifications'),
        ('Price', 'Retail price (customer-facing)'),
        ('Cost', 'Wholesale cost (for markup calculation)'),
        ('Quantity on Hand', 'Current stock level'),
        ('Supplier', 'Primary supplier information'),
        ('Vehicle Compatibility', 'Make, Model, Year ranges'),
        ('Location', 'Warehouse/shelf location code')
    ]
    
    for i, (field, desc) in enumerate(attributes):
        attributes_table.rows[i].cells[0].text = field
        attributes_table.rows[i].cells[1].text = desc
        if i == 0:
            attributes_table.rows[i].cells[0].paragraphs[0].runs[0].bold = True
            attributes_table.rows[i].cells[1].paragraphs[0].runs[0].bold = True
    
    doc.add_heading('Barcode Scanning:', 3)
    scanning_features = [
        'Web/mobile camera access for on-the-fly scanning',
        'USB barcode scanner support for high-volume operations',
        'Instant product lookup and detail display',
        'Quick add-to-cart for POS transactions',
        'Batch scanning for inventory counts'
    ]
    
    for feature in scanning_features:
        doc.add_paragraph(feature, style='List Bullet')
    
    doc.add_heading('3.3 Point of Sale System', 2)
    doc.add_paragraph(
        'Streamlined checkout experience with integrated payment processing.'
    )
    
    pos_features = [
        'Multi-method product addition (search, scan, browse)',
        'Real-time cart management with quantity adjustments',
        'Automatic tax calculation by jurisdiction',
        'Multiple payment methods via Stripe (card, Apple Pay, Google Pay)',
        'Receipt generation (print, email, SMS)',
        'Return and refund processing',
        'Split payment support',
        'Customer purchase history'
    ]
    
    for feature in pos_features:
        doc.add_paragraph(feature, style='List Bullet')
    
    doc.add_heading('3.4 Work Order Management', 2)
    doc.add_paragraph(
        'Converting AI diagnostics into actionable work orders with integrated billing.'
    )
    
    doc.add_heading('Work Order Lifecycle:', 3)
    lifecycle_stages = [
        'Draft: Initial creation from AI diagnostic',
        'Pending Approval: Customer review and authorization',
        'In Progress: Active repair work with parts reserved',
        'Completed: Work finished, ready for payment',
        'Paid: Full payment processed, parts deducted from inventory'
    ]
    
    for stage in lifecycle_stages:
        doc.add_paragraph(stage, style='List Bullet')
    
    doc.add_page_break()
    
    # 4. Technical Architecture
    doc.add_heading('4. Technical Architecture', 1)
    
    doc.add_heading('4.1 Technology Stack', 2)
    
    stack_table = doc.add_table(rows=8, cols=2)
    stack_table.style = 'Light Grid Accent 1'
    
    stack_data = [
        ('Component', 'Technology'),
        ('Frontend Framework', 'Next.js 14+ (React with TypeScript)'),
        ('Backend Framework', 'NestJS (Node.js with TypeScript)'),
        ('Database', 'PostgreSQL 15+ (AWS RDS)'),
        ('Authentication', 'Auth0 with JWT tokens'),
        ('Payment Processing', 'Stripe API with Elements'),
        ('AI Engine', 'Google Gemini 2.5 Pro API'),
        ('Infrastructure', 'AWS (Fargate, RDS, S3, CloudFront)')
    )
    
    for i, (component, tech) in enumerate(stack_data):
        stack_table.rows[i].cells[0].text = component
        stack_table.rows[i].cells[1].text = tech
        if i == 0:
            stack_table.rows[i].cells[0].paragraphs[0].runs[0].bold = True
            stack_table.rows[i].cells[1].paragraphs[0].runs[0].bold = True
            set_cell_background(stack_table.rows[i].cells[0], 'D5E8F0')
            set_cell_background(stack_table.rows[i].cells[1], 'D5E8F0')
    
    doc.add_heading('4.2 Security Architecture', 2)
    
    security_principles = [
        'Defense in Depth: Multiple layers of security controls',
        'Least Privilege: Users granted minimum necessary permissions',
        'Encryption Everywhere: TLS 1.3 in transit, AES-256 at rest',
        'Zero Trust: Verify every request regardless of origin',
        'Audit Everything: Comprehensive logging of all system activities'
    ]
    
    for principle in security_principles:
        doc.add_paragraph(principle, style='List Bullet')
    
    doc.add_heading('Authentication Flow:', 3)
    auth_steps = [
        '1. User submits credentials to Next.js frontend',
        '2. Frontend redirects to Auth0 login page',
        '3. Auth0 validates credentials and issues JWT',
        '4. JWT stored in HTTP-only cookie',
        '5. All API requests include JWT in Authorization header',
        '6. NestJS backend validates JWT signature and expiration',
        '7. Role-based authorization checks performed per endpoint'
    ]
    
    for step in auth_steps:
        doc.add_paragraph(step)
    
    doc.add_heading('4.3 Data Architecture', 2)
    
    doc.add_paragraph(
        'The PostgreSQL database schema is designed for performance, security, and scalability.'
    )
    
    doc.add_heading('Core Tables:', 3)
    
    tables_info = [
        ('users', 'Employee accounts with role assignments and Auth0 integration'),
        ('inventory_items', 'Product catalog with pricing, stock levels, and compatibility data'),
        ('orders', 'Sales transactions with Stripe payment references'),
        ('order_items', 'Line items for each order'),
        ('work_orders', 'Diagnostic-driven repair orders'),
        ('work_order_items', 'Parts and labor line items for work orders'),
        ('ai_diagnostics', 'Stored diagnostic results with input files'),
        ('audit_logs', 'Immutable activity log for compliance')
    ]
    
    for table, desc in tables_info:
        p = doc.add_paragraph(style='List Bullet')
        p.add_run(f'{table}: ').bold = True
        p.add_run(desc)
    
    doc.add_page_break()
    
    # 5. Security & Compliance
    doc.add_heading('5. Security & Compliance', 1)
    
    doc.add_heading('5.1 PCI DSS v4.0 Compliance', 2)
    doc.add_paragraph(
        'The system is architected to maintain the smallest possible PCI DSS scope by '
        'never handling raw cardholder data.'
    )
    
    doc.add_heading('Compliance Strategy:', 3)
    pci_strategy = [
        'Use Stripe Elements for all payment card input (client-side)',
        'Never transmit or store card numbers, CVV, or expiration dates',
        'Tokenize all payments via Stripe API',
        'Store only Stripe charge IDs for transaction reference',
        'Maintain SAQ A or SAQ A-EP compliance level',
        'Annual penetration testing by certified QSA',
        'Quarterly vulnerability scans by approved vendor'
    ]
    
    for item in pci_strategy:
        doc.add_paragraph(item, style='List Bullet')
    
    doc.add_heading('5.2 Data Protection', 2)
    
    doc.add_heading('Encryption:', 3)
    encryption_details = [
        'In Transit: TLS 1.3 for all connections',
        'At Rest: AES-256 encryption for database and file storage',
        'Key Management: AWS KMS for encryption key rotation',
        'Password Hashing: Argon2id with per-user salt'
    ]
    
    for detail in encryption_details:
        doc.add_paragraph(detail, style='List Bullet')
    
    doc.add_heading('Access Control:', 3)
    rbac_details = [
        'Role-Based Access Control (RBAC) enforced at API level',
        'Four primary roles: Admin, Inventory Manager, Cashier, Mechanic',
        'Granular permissions per endpoint',
        'Session timeout after 30 minutes of inactivity',
        'Multi-factor authentication (MFA) available via Auth0'
    ]
    
    for detail in rbac_details:
        doc.add_paragraph(detail, style='List Bullet')
    
    doc.add_heading('5.3 Audit & Monitoring', 2)
    
    audit_requirements = [
        'All user actions logged with timestamp, user ID, and details',
        'Logs retained for minimum 1 year (3 months hot, 9 months archive)',
        'Financial transaction data retained for 7 years',
        'Real-time alerting for suspicious activities',
        'Centralized logging via AWS CloudWatch and Datadog',
        'Automated anomaly detection for security events'
    ]
    
    for req in audit_requirements:
        doc.add_paragraph(req, style='List Bullet')
    
    doc.add_page_break()
    
    # 6. User Experience
    doc.add_heading('6. User Experience Design', 1)
    
    doc.add_heading('6.1 Design Principles', 2)
    
    design_principles = [
        'Speed First: Every interaction should feel instantaneous',
        'Minimal Clicks: Common tasks should require no more than 3 clicks',
        'Clear Hierarchy: Most important actions prominently displayed',
        'Error Prevention: Validate inputs in real-time with helpful messages',
        'Responsive Design: Seamless experience on desktop, tablet, and mobile',
        'High Contrast: Readable in various lighting conditions (workshop, retail floor)'
    ]
    
    for principle in design_principles:
        doc.add_paragraph(principle, style='List Bullet')
    
    doc.add_heading('6.2 Key User Flows', 2)
    
    doc.add_heading('Diagnostic Flow:', 3)
    diagnostic_flow = [
        '1. Mechanic opens diagnostic tool',
        '2. Records 10-second audio of engine issue',
        '3. Takes photo of relevant component/VIN',
        '4. Enters brief text description and context',
        '5. Submits to AI for analysis (2-3 second response)',
        '6. Reviews diagnosis, reasoning, and suggested parts',
        '7. Clicks "Create Work Order" to reserve parts',
        '8. System generates PDF estimate and sends to customer'
    ]
    
    for step in diagnostic_flow:
        doc.add_paragraph(step)
    
    doc.add_heading('POS Checkout Flow:', 3)
    pos_flow = [
        '1. Cashier scans items or searches by name/SKU',
        '2. Items appear in cart with prices and quantities',
        '3. Cashier reviews total and applies any discounts',
        '4. Clicks "Checkout"',
        '5. Customer payment method processed via Stripe',
        '6. Receipt generated and printed/emailed',
        '7. Inventory automatically decremented'
    ]
    
    for step in pos_flow:
        doc.add_paragraph(step)
    
    doc.add_page_break()
    
    # 7. Implementation Roadmap
    doc.add_heading('7. Implementation Roadmap', 1)
    
    doc.add_heading('Phase 1: Foundation (Weeks 1-4)', 2)
    phase1 = [
        'Infrastructure setup (AWS, Auth0, Stripe accounts)',
        'Database schema design and migration scripts',
        'Authentication and user management',
        'Basic inventory CRUD operations',
        'Initial frontend scaffolding with Next.js'
    ]
    
    for item in phase1:
        doc.add_paragraph(item, style='List Bullet')
    
    doc.add_heading('Phase 2: Core Operations (Weeks 5-8)', 2)
    phase2 = [
        'Barcode scanning integration',
        'Complete inventory management features',
        'Point of sale interface and workflow',
        'Stripe payment integration',
        'Receipt generation'
    ]
    
    for item in phase2:
        doc.add_paragraph(item, style='List Bullet')
    
    doc.add_heading('Phase 3: AI Diagnostics (Weeks 9-12)', 2)
    phase3 = [
        'Gemini API integration',
        'Multimodal input handling (audio, photo, text)',
        'Diagnostic result display and interpretation',
        'Parts matching algorithm',
        'Diagnostic history and analytics'
    ]
    
    for item in phase3:
        doc.add_paragraph(item, style='List Bullet')
    
    doc.add_heading('Phase 4: Work Orders (Weeks 13-16)', 2)
    phase4 = [
        'Work order creation from diagnostics',
        'Work order lifecycle management',
        'Customer approval workflow',
        'Integrated billing with Stripe',
        'PDF estimate generation'
    ]
    
    for item in phase4:
        doc.add_paragraph(item, style='List Bullet')
    
    doc.add_heading('Phase 5: Polish & Launch (Weeks 17-20)', 2)
    phase5 = [
        'Security audit and penetration testing',
        'Performance optimization',
        'User acceptance testing',
        'Documentation completion',
        'Deployment and monitoring setup',
        'Staff training and rollout'
    ]
    
    for item in phase5:
        doc.add_paragraph(item, style='List Bullet')
    
    doc.add_page_break()
    
    # 8. Risk Assessment
    doc.add_heading('8. Risk Assessment & Mitigation', 1)
    
    risks_table = doc.add_table(rows=6, cols=3)
    risks_table.style = 'Light Grid Accent 1'
    
    risks_data = [
        ('Risk', 'Impact', 'Mitigation Strategy'),
        ('AI diagnostic inaccuracy', 'High', 'Require mechanic review; provide confidence scores; maintain human final decision'),
        ('PCI compliance failure', 'Critical', 'Use Stripe Elements exclusively; annual QSA audit; never touch card data'),
        ('System downtime', 'High', 'Multi-AZ deployment; automated failover; daily backups with PITR'),
        ('Data breach', 'Critical', 'Encryption at rest/transit; WAF; regular penetration testing; strict access controls'),
        ('Gemini API cost overrun', 'Medium', 'Rate limiting; caching common queries; usage monitoring and alerts')
    ]
    
    for i, (risk, impact, mitigation) in enumerate(risks_data):
        risks_table.rows[i].cells[0].text = risk
        risks_table.rows[i].cells[1].text = impact
        risks_table.rows[i].cells[2].text = mitigation
        if i == 0:
            for j in range(3):
                risks_table.rows[i].cells[j].paragraphs[0].runs[0].bold = True
                set_cell_background(risks_table.rows[i].cells[j], 'D5E8F0')
    
    doc.add_page_break()
    
    # 9. Success Criteria
    doc.add_heading('9. Success Criteria', 1)
    
    doc.add_heading('9.1 Technical Metrics', 2)
    technical_metrics = [
        'Page load time < 2 seconds for 95th percentile',
        'API response time < 500ms for 99th percentile',
        'System uptime > 99.9% (excluding planned maintenance)',
        'Zero PCI compliance violations',
        'Zero critical security vulnerabilities in production'
    ]
    
    for metric in technical_metrics:
        doc.add_paragraph(metric, style='List Bullet')
    
    doc.add_heading('9.2 Business Metrics', 2)
    business_metrics = [
        'Diagnostic accuracy > 85% validated by mechanic feedback',
        'Average checkout time < 60 seconds',
        'Inventory accuracy > 98% (physical count vs. system)',
        'Customer satisfaction score > 4.5/5',
        'Staff adoption rate > 90% within first month'
    ]
    
    for metric in business_metrics:
        doc.add_paragraph(metric, style='List Bullet')
    
    doc.add_heading('9.3 Security Metrics', 2)
    security_metrics = [
        'All passwords hashed with Argon2id',
        '100% of data encrypted at rest',
        'All API endpoints protected by authentication',
        'Audit log coverage for 100% of sensitive operations',
        'MFA adoption > 80% for admin users'
    ]
    
    for metric in security_metrics:
        doc.add_paragraph(metric, style='List Bullet')
    
    doc.add_page_break()
    
    # 10. Glossary
    doc.add_heading('10. Glossary', 1)
    
    glossary_table = doc.add_table(rows=16, cols=2)
    glossary_table.style = 'Light List Accent 1'
    
    glossary_data = [
        ('Term', 'Definition'),
        ('RBAC', 'Role-Based Access Control - permission system based on user roles'),
        ('PCI DSS', 'Payment Card Industry Data Security Standard - security requirements for card processing'),
        ('JWT', 'JSON Web Token - encoded token for stateless authentication'),
        ('SKU', 'Stock Keeping Unit - unique identifier for inventory items'),
        ('UPC', 'Universal Product Code - standardized barcode for products'),
        ('QSA', 'Qualified Security Assessor - certified PCI DSS auditor'),
        ('SAQ', 'Self-Assessment Questionnaire - PCI compliance validation document'),
        ('TLS', 'Transport Layer Security - protocol for encrypting network traffic'),
        ('COGS', 'Cost of Goods Sold - wholesale cost of inventory'),
        ('KMS', 'Key Management Service - AWS service for encryption key management'),
        ('WAF', 'Web Application Firewall - security layer for filtering malicious requests'),
        ('MFA', 'Multi-Factor Authentication - security requiring multiple verification methods'),
        ('PITR', 'Point-In-Time Recovery - database backup restoration to specific moment'),
        ('DXA', 'Twentieth of a point - measurement unit in Word documents (1440 DXA = 1 inch)')
    ]
    
    for i, (term, definition) in enumerate(glossary_data):
        glossary_table.rows[i].cells[0].text = term
        glossary_table.rows[i].cells[1].text = definition
        if i == 0:
            glossary_table.rows[i].cells[0].paragraphs[0].runs[0].bold = True
            glossary_table.rows[i].cells[1].paragraphs[0].runs[0].bold = True
    
    doc.add_page_break()
    
    # Appendix
    doc.add_heading('Appendix A: System Workflow Diagram', 1)
    doc.add_paragraph(
        'The following describes the end-to-end workflow from customer complaint to completed repair:'
    )
    
    workflow_steps = [
        '1. CAPTURE: Customer describes issue; mechanic records audio, takes photo of VIN/component',
        '2. ANALYSIS: NestJS sends files + description to Gemini 2.5 Pro via SDK',
        '3. DIAGNOSIS: Gemini returns structured JSON with cause, parts, labor estimate',
        '4. MATCHING: System cross-references part SKUs with inventory_items table',
        '5. DRAFT: Work order created in "draft" status with suggested parts',
        '6. REVIEW: Mechanic reviews, adjusts labor, sends PDF estimate to customer',
        '7. APPROVAL: Customer approves via phone/email; work order moves to "pending_approval"',
        '8. PAYMENT: Customer pays via Stripe; parts moved to "reserved" status',
        '9. PICKUP: Mechanic scans QR code at store; parts handed over; status "in_progress"',
        '10. COMPLETION: Repair finished; final payment processed; inventory decremented'
    ]
    
    for step in workflow_steps:
        doc.add_paragraph(step)
    
    # Save document
    doc.save('/home/claude/A_Full_Service_Auto_PRD.docx')
    print("PRD document created successfully!")

if __name__ == '__main__':
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    create_prd()