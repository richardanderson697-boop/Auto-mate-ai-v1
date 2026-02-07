#!/usr/bin/env python3
"""
Generate Technical Specification Document for A Full Service Auto
"""
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from datetime import datetime

def set_cell_background(cell, color):
    """Set cell background color"""
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    
    cell_pr = cell._element.get_or_add_tcPr()
    cell_shading = OxmlElement('w:shd')
    cell_shading.set(qn('w:fill'), color)
    cell_pr.append(cell_shading)

def create_technical_spec():
    """Create the Technical Specification Document"""
    doc = Document()
    
    # Set default font
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Arial'
    font.size = Pt(11)
    
    # Title Page
    title = doc.add_heading('A Full Service Auto', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    subtitle = doc.add_paragraph('Technical Specification Document')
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
    info_para.add_run('Audience: Development Team')
    
    doc.add_page_break()
    
    # 1. Database Schema
    doc.add_heading('1. Database Schema', 1)
    
    doc.add_paragraph(
        'The application uses PostgreSQL 15+ with encryption at rest enabled via AWS KMS. '
        'All tables use UUID primary keys for security and scalability.'
    )
    
    doc.add_heading('1.1 Core Tables', 2)
    
    # Users table
    doc.add_heading('users', 3)
    doc.add_paragraph('Stores employee account information with Auth0 integration.')
    
    users_table = doc.add_table(rows=9, cols=4)
    users_table.style = 'Light Grid Accent 1'
    
    users_headers = ['Column', 'Type', 'Constraints', 'Description']
    for i, header in enumerate(users_headers):
        cell = users_table.rows[0].cells[i]
        cell.text = header
        cell.paragraphs[0].runs[0].bold = True
        set_cell_background(cell, 'D5E8F0')
    
    users_data = [
        ('id', 'UUID', 'PRIMARY KEY', 'Unique user identifier'),
        ('auth0_id', 'VARCHAR(255)', 'UNIQUE, NOT NULL', 'Auth0 user ID'),
        ('email', 'VARCHAR(255)', 'UNIQUE, NOT NULL', 'User email address'),
        ('role', 'user_role', 'NOT NULL', 'Enum: admin, inventory_manager, cashier, mechanic'),
        ('first_name', 'VARCHAR(100)', 'NOT NULL', 'First name'),
        ('last_name', 'VARCHAR(100)', 'NOT NULL', 'Last name'),
        ('created_at', 'TIMESTAMPTZ', 'NOT NULL DEFAULT NOW()', 'Account creation timestamp'),
        ('updated_at', 'TIMESTAMPTZ', 'NOT NULL DEFAULT NOW()', 'Last update timestamp')
    ]
    
    for i, (col, dtype, constraints, desc) in enumerate(users_data, 1):
        users_table.rows[i].cells[0].text = col
        users_table.rows[i].cells[1].text = dtype
        users_table.rows[i].cells[2].text = constraints
        users_table.rows[i].cells[3].text = desc
    
    # Inventory Items table
    doc.add_heading('inventory_items', 3)
    doc.add_paragraph('Product catalog with pricing and stock information.')
    
    inventory_table = doc.add_table(rows=15, cols=4)
    inventory_table.style = 'Light Grid Accent 1'
    
    for i, header in enumerate(users_headers):
        cell = inventory_table.rows[0].cells[i]
        cell.text = header
        cell.paragraphs[0].runs[0].bold = True
        set_cell_background(cell, 'D5E8F0')
    
    inventory_data = [
        ('id', 'UUID', 'PRIMARY KEY', 'Unique item identifier'),
        ('name', 'VARCHAR(255)', 'NOT NULL', 'Part name'),
        ('sku', 'VARCHAR(100)', 'UNIQUE, NOT NULL', 'Stock keeping unit'),
        ('upc_barcode', 'VARCHAR(50)', 'UNIQUE', 'UPC barcode for scanning'),
        ('description', 'TEXT', '', 'Detailed part description'),
        ('price', 'DECIMAL(10,2)', 'NOT NULL', 'Retail price'),
        ('cost', 'DECIMAL(10,2)', 'NOT NULL', 'Wholesale cost'),
        ('quantity', 'INTEGER', 'NOT NULL DEFAULT 0', 'Stock on hand'),
        ('reorder_point', 'INTEGER', 'DEFAULT 5', 'Low stock alert threshold'),
        ('supplier', 'VARCHAR(255)', '', 'Primary supplier'),
        ('vehicle_make', 'VARCHAR(100)', '', 'Compatible vehicle make'),
        ('vehicle_model', 'VARCHAR(100)', '', 'Compatible vehicle model'),
        ('vehicle_year_start', 'INTEGER', '', 'Compatibility year range start'),
        ('location_code', 'VARCHAR(50)', '', 'Warehouse location')
    ]
    
    for i, (col, dtype, constraints, desc) in enumerate(inventory_data, 1):
        inventory_table.rows[i].cells[0].text = col
        inventory_table.rows[i].cells[1].text = dtype
        inventory_table.rows[i].cells[2].text = constraints
        inventory_table.rows[i].cells[3].text = desc
    
    doc.add_page_break()
    
    # Orders table
    doc.add_heading('orders', 3)
    doc.add_paragraph('Sales transaction records linked to Stripe payments.')
    
    orders_table = doc.add_table(rows=9, cols=4)
    orders_table.style = 'Light Grid Accent 1'
    
    for i, header in enumerate(users_headers):
        cell = orders_table.rows[0].cells[i]
        cell.text = header
        cell.paragraphs[0].runs[0].bold = True
        set_cell_background(cell, 'D5E8F0')
    
    orders_data = [
        ('id', 'UUID', 'PRIMARY KEY', 'Unique order identifier'),
        ('user_id', 'UUID', 'FOREIGN KEY -> users(id)', 'Cashier who processed sale'),
        ('stripe_payment_intent_id', 'VARCHAR(255)', 'UNIQUE', 'Stripe PaymentIntent ID'),
        ('subtotal', 'DECIMAL(10,2)', 'NOT NULL', 'Pre-tax total'),
        ('tax', 'DECIMAL(10,2)', 'NOT NULL', 'Tax amount'),
        ('total', 'DECIMAL(10,2)', 'NOT NULL', 'Final total'),
        ('status', 'order_status', 'NOT NULL', 'Enum: pending, paid, refunded, cancelled'),
        ('created_at', 'TIMESTAMPTZ', 'NOT NULL DEFAULT NOW()', 'Order creation timestamp')
    ]
    
    for i, (col, dtype, constraints, desc) in enumerate(orders_data, 1):
        orders_table.rows[i].cells[0].text = col
        orders_table.rows[i].cells[1].text = dtype
        orders_table.rows[i].cells[2].text = constraints
        orders_table.rows[i].cells[3].text = desc
    
    # Order Items table
    doc.add_heading('order_items', 3)
    doc.add_paragraph('Line items for each order.')
    
    order_items_table = doc.add_table(rows=7, cols=4)
    order_items_table.style = 'Light Grid Accent 1'
    
    for i, header in enumerate(users_headers):
        cell = order_items_table.rows[0].cells[i]
        cell.text = header
        cell.paragraphs[0].runs[0].bold = True
        set_cell_background(cell, 'D5E8F0')
    
    order_items_data = [
        ('id', 'UUID', 'PRIMARY KEY', 'Unique line item identifier'),
        ('order_id', 'UUID', 'FOREIGN KEY -> orders(id)', 'Parent order'),
        ('inventory_item_id', 'UUID', 'FOREIGN KEY -> inventory_items(id)', 'Product purchased'),
        ('quantity', 'INTEGER', 'NOT NULL', 'Quantity purchased'),
        ('unit_price', 'DECIMAL(10,2)', 'NOT NULL', 'Price at time of sale'),
        ('line_total', 'DECIMAL(10,2)', 'NOT NULL', 'Quantity × unit_price')
    ]
    
    for i, (col, dtype, constraints, desc) in enumerate(order_items_data, 1):
        order_items_table.rows[i].cells[0].text = col
        order_items_table.rows[i].cells[1].text = dtype
        order_items_table.rows[i].cells[2].text = constraints
        order_items_table.rows[i].cells[3].text = desc
    
    doc.add_page_break()
    
    # AI Diagnostics table
    doc.add_heading('ai_diagnostics', 3)
    doc.add_paragraph('Stores AI diagnostic results with input files.')
    
    diagnostics_table = doc.add_table(rows=11, cols=4)
    diagnostics_table.style = 'Light Grid Accent 1'
    
    for i, header in enumerate(users_headers):
        cell = diagnostics_table.rows[0].cells[i]
        cell.text = header
        cell.paragraphs[0].runs[0].bold = True
        set_cell_background(cell, 'D5E8F0')
    
    diagnostics_data = [
        ('id', 'UUID', 'PRIMARY KEY', 'Unique diagnostic identifier'),
        ('mechanic_id', 'UUID', 'FOREIGN KEY -> users(id)', 'Mechanic who ran diagnostic'),
        ('audio_file_url', 'TEXT', '', 'S3 URL to audio recording'),
        ('photo_file_url', 'TEXT', '', 'S3 URL to component photo'),
        ('text_description', 'TEXT', 'NOT NULL', 'User-provided description'),
        ('diagnosis', 'VARCHAR(500)', 'NOT NULL', 'Primary diagnosis'),
        ('confidence_score', 'DECIMAL(3,2)', 'NOT NULL', 'Confidence (0-1)'),
        ('reasoning_json', 'JSONB', 'NOT NULL', 'Detailed AI reasoning'),
        ('suggested_parts', 'JSONB', 'NOT NULL', 'Array of part recommendations'),
        ('created_at', 'TIMESTAMPTZ', 'NOT NULL DEFAULT NOW()', 'Diagnostic timestamp')
    ]
    
    for i, (col, dtype, constraints, desc) in enumerate(diagnostics_data, 1):
        diagnostics_table.rows[i].cells[0].text = col
        diagnostics_table.rows[i].cells[1].text = dtype
        diagnostics_table.rows[i].cells[2].text = constraints
        diagnostics_table.rows[i].cells[3].text = desc
    
    # Work Orders table
    doc.add_heading('work_orders', 3)
    doc.add_paragraph('Repair work orders created from diagnostics.')
    
    work_orders_table = doc.add_table(rows=10, cols=4)
    work_orders_table.style = 'Light Grid Accent 1'
    
    for i, header in enumerate(users_headers):
        cell = work_orders_table.rows[0].cells[i]
        cell.text = header
        cell.paragraphs[0].runs[0].bold = True
        set_cell_background(cell, 'D5E8F0')
    
    work_orders_data = [
        ('id', 'UUID', 'PRIMARY KEY', 'Unique work order identifier'),
        ('mechanic_id', 'UUID', 'FOREIGN KEY -> users(id)', 'Assigned mechanic'),
        ('ai_diagnostic_id', 'UUID', 'FOREIGN KEY -> ai_diagnostics(id)', 'Source diagnostic'),
        ('vehicle_vin', 'VARCHAR(17)', '', 'Vehicle identification number'),
        ('customer_name', 'VARCHAR(255)', 'NOT NULL', 'Customer name'),
        ('customer_phone', 'VARCHAR(20)', '', 'Customer phone'),
        ('status', 'work_order_status', 'NOT NULL', 'Enum: draft, pending_approval, approved, in_progress, completed'),
        ('total_amount', 'DECIMAL(10,2)', '', 'Total cost (parts + labor)'),
        ('created_at', 'TIMESTAMPTZ', 'NOT NULL DEFAULT NOW()', 'Creation timestamp')
    ]
    
    for i, (col, dtype, constraints, desc) in enumerate(work_orders_data, 1):
        work_orders_table.rows[i].cells[0].text = col
        work_orders_table.rows[i].cells[1].text = dtype
        work_orders_table.rows[i].cells[2].text = constraints
        work_orders_table.rows[i].cells[3].text = desc
    
    doc.add_page_break()
    
    # Work Order Items table
    doc.add_heading('work_order_items', 3)
    doc.add_paragraph('Parts and labor line items for work orders.')
    
    wo_items_table = doc.add_table(rows=9, cols=4)
    wo_items_table.style = 'Light Grid Accent 1'
    
    for i, header in enumerate(users_headers):
        cell = wo_items_table.rows[0].cells[i]
        cell.text = header
        cell.paragraphs[0].runs[0].bold = True
        set_cell_background(cell, 'D5E8F0')
    
    wo_items_data = [
        ('id', 'UUID', 'PRIMARY KEY', 'Unique line item identifier'),
        ('work_order_id', 'UUID', 'FOREIGN KEY -> work_orders(id)', 'Parent work order'),
        ('inventory_item_id', 'UUID', 'FOREIGN KEY -> inventory_items(id)', 'Part (null for labor)'),
        ('description', 'VARCHAR(500)', 'NOT NULL', 'Item description'),
        ('type', 'item_type', 'NOT NULL', 'Enum: part, labor'),
        ('quantity', 'DECIMAL(5,2)', 'NOT NULL', 'Quantity (or hours for labor)'),
        ('unit_price', 'DECIMAL(10,2)', 'NOT NULL', 'Price per unit/hour'),
        ('line_total', 'DECIMAL(10,2)', 'NOT NULL', 'Quantity × unit_price')
    ]
    
    for i, (col, dtype, constraints, desc) in enumerate(wo_items_data, 1):
        wo_items_table.rows[i].cells[0].text = col
        wo_items_table.rows[i].cells[1].text = dtype
        wo_items_table.rows[i].cells[2].text = constraints
        wo_items_table.rows[i].cells[3].text = desc
    
    # Audit Logs table
    doc.add_heading('audit_logs', 3)
    doc.add_paragraph('Immutable audit trail for compliance.')
    
    audit_table = doc.add_table(rows=8, cols=4)
    audit_table.style = 'Light Grid Accent 1'
    
    for i, header in enumerate(users_headers):
        cell = audit_table.rows[0].cells[i]
        cell.text = header
        cell.paragraphs[0].runs[0].bold = True
        set_cell_background(cell, 'D5E8F0')
    
    audit_data = [
        ('id', 'BIGSERIAL', 'PRIMARY KEY', 'Auto-incrementing log ID'),
        ('user_id', 'UUID', 'FOREIGN KEY -> users(id)', 'User who performed action'),
        ('action', 'VARCHAR(100)', 'NOT NULL', 'Action type (e.g., "CREATE_ORDER")'),
        ('resource_type', 'VARCHAR(50)', 'NOT NULL', 'Resource affected (e.g., "order")'),
        ('resource_id', 'UUID', '', 'ID of affected resource'),
        ('details', 'JSONB', '', 'Additional context'),
        ('timestamp', 'TIMESTAMPTZ', 'NOT NULL DEFAULT NOW()', 'Action timestamp')
    ]
    
    for i, (col, dtype, constraints, desc) in enumerate(audit_data, 1):
        audit_table.rows[i].cells[0].text = col
        audit_table.rows[i].cells[1].text = dtype
        audit_table.rows[i].cells[2].text = constraints
        audit_table.rows[i].cells[3].text = desc
    
    doc.add_page_break()
    
    # 2. API Specification
    doc.add_heading('2. API Specification', 1)
    
    doc.add_paragraph(
        'RESTful API built with NestJS. All endpoints require JWT authentication unless otherwise noted. '
        'Base URL: https://api.afullserviceauto.com/v1'
    )
    
    doc.add_heading('2.1 Authentication Endpoints', 2)
    
    # Auth endpoints
    auth_endpoints = [
        {
            'method': 'POST',
            'path': '/auth/login',
            'description': 'Exchange Auth0 token for application JWT',
            'auth': 'None (public)',
            'body': '{"auth0_token": "string"}',
            'response': '{"access_token": "string", "refresh_token": "string", "user": {...}}'
        },
        {
            'method': 'POST',
            'path': '/auth/refresh',
            'description': 'Refresh access token using refresh token',
            'auth': 'Refresh Token',
            'body': '{"refresh_token": "string"}',
            'response': '{"access_token": "string"}'
        },
        {
            'method': 'POST',
            'path': '/auth/logout',
            'description': 'Invalidate refresh token',
            'auth': 'JWT',
            'body': '{}',
            'response': '{"message": "Logged out successfully"}'
        }
    ]
    
    for endpoint in auth_endpoints:
        doc.add_heading(f"{endpoint['method']} {endpoint['path']}", 3)
        p = doc.add_paragraph()
        p.add_run('Description: ').bold = True
        p.add_run(endpoint['description'])
        
        p = doc.add_paragraph()
        p.add_run('Authentication: ').bold = True
        p.add_run(endpoint['auth'])
        
        p = doc.add_paragraph()
        p.add_run('Request Body: ').bold = True
        code_run = p.add_run(f"\n{endpoint['body']}")
        code_run.font.name = 'Courier New'
        code_run.font.size = Pt(9)
        
        p = doc.add_paragraph()
        p.add_run('Response: ').bold = True
        code_run = p.add_run(f"\n{endpoint['response']}")
        code_run.font.name = 'Courier New'
        code_run.font.size = Pt(9)
    
    doc.add_page_break()
    
    doc.add_heading('2.2 Inventory Endpoints', 2)
    
    inventory_endpoints = [
        {
            'method': 'GET',
            'path': '/inventory',
            'description': 'List all inventory items with pagination',
            'auth': 'JWT (all roles)',
            'params': 'page=1, limit=50, search=string, low_stock=boolean',
            'response': '{"items": [...], "total": number, "page": number, "pages": number}'
        },
        {
            'method': 'GET',
            'path': '/inventory/:id',
            'description': 'Get single inventory item by ID',
            'auth': 'JWT (all roles)',
            'params': 'id (UUID)',
            'response': '{"id": "uuid", "name": "string", "sku": "string", ...}'
        },
        {
            'method': 'POST',
            'path': '/inventory',
            'description': 'Create new inventory item',
            'auth': 'JWT (admin, inventory_manager)',
            'body': '{"name": "string", "sku": "string", "price": number, "cost": number, ...}',
            'response': '{"id": "uuid", "name": "string", ...}'
        },
        {
            'method': 'PUT',
            'path': '/inventory/:id',
            'description': 'Update inventory item',
            'auth': 'JWT (admin, inventory_manager)',
            'body': '{"name": "string", "price": number, ...}',
            'response': '{"id": "uuid", "name": "string", ...}'
        },
        {
            'method': 'DELETE',
            'path': '/inventory/:id',
            'description': 'Soft delete inventory item',
            'auth': 'JWT (admin)',
            'params': 'id (UUID)',
            'response': '{"message": "Item deleted successfully"}'
        },
        {
            'method': 'GET',
            'path': '/inventory/barcode/:code',
            'description': 'Lookup item by UPC barcode',
            'auth': 'JWT (all roles)',
            'params': 'code (string)',
            'response': '{"id": "uuid", "name": "string", ...}'
        }
    ]
    
    for endpoint in inventory_endpoints:
        doc.add_heading(f"{endpoint['method']} {endpoint['path']}", 3)
        p = doc.add_paragraph()
        p.add_run('Description: ').bold = True
        p.add_run(endpoint['description'])
        
        p = doc.add_paragraph()
        p.add_run('Authentication: ').bold = True
        p.add_run(endpoint['auth'])
        
        if 'params' in endpoint:
            p = doc.add_paragraph()
            p.add_run('Parameters: ').bold = True
            code_run = p.add_run(f"\n{endpoint['params']}")
            code_run.font.name = 'Courier New'
            code_run.font.size = Pt(9)
        
        if 'body' in endpoint:
            p = doc.add_paragraph()
            p.add_run('Request Body: ').bold = True
            code_run = p.add_run(f"\n{endpoint['body']}")
            code_run.font.name = 'Courier New'
            code_run.font.size = Pt(9)
        
        p = doc.add_paragraph()
        p.add_run('Response: ').bold = True
        code_run = p.add_run(f"\n{endpoint['response']}")
        code_run.font.name = 'Courier New'
        code_run.font.size = Pt(9)
    
    doc.add_page_break()
    
    doc.add_heading('2.3 Diagnostics Endpoints', 2)
    
    diagnostic_endpoints = [
        {
            'method': 'POST',
            'path': '/diagnostics/analyze',
            'description': 'Submit multimodal diagnostic request to AI',
            'auth': 'JWT (mechanic, admin)',
            'body': 'FormData: audio_file (File), photo_file (File), text_description (string), vehicle_info (JSON)',
            'response': '{"id": "uuid", "diagnosis": "string", "confidence_score": number, "reasoning_json": {...}, "suggested_parts": [...]}'
        },
        {
            'method': 'GET',
            'path': '/diagnostics/:id',
            'description': 'Retrieve diagnostic by ID',
            'auth': 'JWT (mechanic, admin)',
            'params': 'id (UUID)',
            'response': '{"id": "uuid", "diagnosis": "string", ...}'
        },
        {
            'method': 'GET',
            'path': '/diagnostics',
            'description': 'List diagnostic history',
            'auth': 'JWT (mechanic, admin)',
            'params': 'page=1, limit=50, mechanic_id=uuid',
            'response': '{"diagnostics": [...], "total": number}'
        }
    ]
    
    for endpoint in diagnostic_endpoints:
        doc.add_heading(f"{endpoint['method']} {endpoint['path']}", 3)
        p = doc.add_paragraph()
        p.add_run('Description: ').bold = True
        p.add_run(endpoint['description'])
        
        p = doc.add_paragraph()
        p.add_run('Authentication: ').bold = True
        p.add_run(endpoint['auth'])
        
        if 'params' in endpoint:
            p = doc.add_paragraph()
            p.add_run('Parameters: ').bold = True
            code_run = p.add_run(f"\n{endpoint['params']}")
            code_run.font.name = 'Courier New'
            code_run.font.size = Pt(9)
        
        if 'body' in endpoint:
            p = doc.add_paragraph()
            p.add_run('Request Body: ').bold = True
            code_run = p.add_run(f"\n{endpoint['body']}")
            code_run.font.name = 'Courier New'
            code_run.font.size = Pt(9)
        
        p = doc.add_paragraph()
        p.add_run('Response: ').bold = True
        code_run = p.add_run(f"\n{endpoint['response']}")
        code_run.font.name = 'Courier New'
        code_run.font.size = Pt(9)
    
    doc.add_page_break()
    
    # 3. Security Implementation
    doc.add_heading('3. Security Implementation', 1)
    
    doc.add_heading('3.1 Authentication Flow', 2)
    
    auth_flow_steps = [
        '1. User navigates to login page on Next.js frontend',
        '2. Frontend redirects to Auth0 hosted login page',
        '3. User enters credentials (username/password or MFA)',
        '4. Auth0 validates credentials and returns authorization code',
        '5. Frontend exchanges code for Auth0 JWT',
        '6. Frontend sends Auth0 JWT to backend /auth/login endpoint',
        '7. Backend validates Auth0 JWT signature with JWKS',
        '8. Backend creates user record if not exists',
        '9. Backend generates application JWT with role claims',
        '10. Backend returns access_token (15 min expiry) and refresh_token (7 day expiry)',
        '11. Frontend stores tokens in HTTP-only cookies',
        '12. All subsequent requests include access_token in Authorization header'
    ]
    
    for step in auth_flow_steps:
        doc.add_paragraph(step)
    
    doc.add_heading('3.2 Authorization Guards', 2)
    doc.add_paragraph(
        'NestJS guards validate JWT and check user roles before allowing access to endpoints.'
    )
    
    doc.add_paragraph('Example Guard Implementation:')
    
    guard_code = '''@Injectable()
export class RolesGuard implements CanActivate {
  canActivate(context: ExecutionContext): boolean {
    const requiredRoles = this.reflector.get<string[]>('roles', context.getHandler());
    if (!requiredRoles) return true;
    
    const request = context.switchToHttp().getRequest();
    const user = request.user; // Set by JWT strategy
    
    return requiredRoles.some(role => user.role === role);
  }
}

// Usage on endpoint
@Post()
@Roles('admin', 'inventory_manager')
@UseGuards(JwtAuthGuard, RolesGuard)
createInventoryItem(@Body() dto: CreateInventoryDto) {
  return this.inventoryService.create(dto);
}'''
    
    code_para = doc.add_paragraph()
    code_run = code_para.add_run(guard_code)
    code_run.font.name = 'Courier New'
    code_run.font.size = Pt(9)
    
    doc.add_heading('3.3 Encryption', 2)
    
    encryption_details = [
        ('In Transit', 'TLS 1.3 enforced via AWS ALB and CloudFront. All HTTP requests redirected to HTTPS.'),
        ('At Rest', 'PostgreSQL RDS encryption enabled with AWS KMS. AES-256-GCM encryption for data files in S3.'),
        ('Passwords', 'Argon2id hashing with per-user salt. Configuration: memory=65536 KB, iterations=3, parallelism=4.'),
        ('JWTs', 'RS256 algorithm with 2048-bit RSA keys. Private key stored in AWS Secrets Manager.')
    ]
    
    for title, detail in encryption_details:
        p = doc.add_paragraph()
        p.add_run(f'{title}: ').bold = True
        p.add_run(detail)
    
    doc.add_page_break()
    
    # 4. Third-Party Integrations
    doc.add_heading('4. Third-Party Integrations', 1)
    
    doc.add_heading('4.1 Stripe Payment Integration', 2)
    
    doc.add_paragraph(
        'Stripe Elements used on frontend to tokenize card data. Backend only handles payment intent creation and confirmation.'
    )
    
    doc.add_heading('Payment Flow:', 3)
    stripe_flow = [
        '1. Cashier adds items to cart and clicks "Checkout"',
        '2. Frontend calls POST /orders/create-payment-intent',
        '3. Backend creates Stripe PaymentIntent with calculated amount',
        '4. Backend returns client_secret to frontend',
        '5. Frontend displays Stripe Card Element',
        '6. Customer enters card details directly into Stripe Element',
        '7. Frontend calls stripe.confirmCardPayment(client_secret)',
        '8. Stripe processes payment and returns PaymentIntent status',
        '9. Frontend calls POST /orders/:id/confirm with PaymentIntent ID',
        '10. Backend verifies payment status with Stripe API',
        '11. Backend updates order status to "paid" and decrements inventory',
        '12. Frontend displays receipt'
    ]
    
    for step in stripe_flow:
        doc.add_paragraph(step)
    
    doc.add_heading('4.2 Google Gemini AI Integration', 2)
    
    doc.add_paragraph(
        'Gemini 2.5 Pro API called from NestJS backend with structured prompts for vehicle diagnostics.'
    )
    
    doc.add_heading('Diagnostic Request Flow:', 3)
    
    gemini_flow = [
        '1. Mechanic uploads audio file (10 seconds, WAV format)',
        '2. Mechanic uploads photo (component or VIN, JPEG/PNG)',
        '3. Mechanic enters text description',
        '4. Frontend sends multipart/form-data to POST /diagnostics/analyze',
        '5. Backend uploads files to S3 with UUID filenames',
        '6. Backend constructs structured prompt with "Master Mechanic" persona',
        '7. Backend calls Gemini API with audio data, image data, and text prompt',
        '8. Gemini returns JSON with diagnosis, confidence, reasoning, and parts list',
        '9. Backend validates JSON schema',
        '10. Backend cross-references suggested parts with inventory_items table',
        '11. Backend stores diagnostic record with matched parts',
        '12. Backend returns enhanced diagnostic to frontend'
    ]
    
    for step in gemini_flow:
        doc.add_paragraph(step)
    
    doc.add_heading('4.3 Auth0 Integration', 2)
    
    doc.add_paragraph(
        'Auth0 provides enterprise authentication with MFA, password breach detection, and social login options.'
    )
    
    auth0_config = [
        ('Tenant Domain', 'afullserviceauto.auth0.com'),
        ('Application Type', 'Regular Web Application'),
        ('Token Endpoint Auth', 'Client Secret Post'),
        ('Allowed Callback URLs', 'https://app.afullserviceauto.com/callback'),
        ('Allowed Logout URLs', 'https://app.afullserviceauto.com'),
        ('JWT Signature Algorithm', 'RS256'),
        ('Token Expiration', '900 seconds (15 minutes)')
    ]
    
    for config, value in auth0_config:
        p = doc.add_paragraph()
        p.add_run(f'{config}: ').bold = True
        p.add_run(value)
    
    doc.add_page_break()
    
    # 5. Infrastructure Configuration
    doc.add_heading('5. Infrastructure Configuration', 1)
    
    doc.add_heading('5.1 AWS Services', 2)
    
    aws_services = [
        ('ECS Fargate', 'Container orchestration for NestJS backend. Auto-scaling from 2-10 tasks based on CPU/memory.'),
        ('RDS PostgreSQL', 'Managed database with Multi-AZ deployment. db.r6g.large instance with 100 GB storage.'),
        ('S3', 'Object storage for diagnostic audio/photo files, product images. Versioning and encryption enabled.'),
        ('CloudFront', 'CDN for frontend static assets and product images. Reduces latency and egress costs.'),
        ('ALB', 'Application Load Balancer for HTTPS termination and request routing.'),
        ('Secrets Manager', 'Secure storage for API keys (Stripe, Gemini, Auth0), database credentials.'),
        ('KMS', 'Encryption key management for RDS and S3.'),
        ('CloudWatch', 'Centralized logging and metrics. Log retention: 1 year.')
    ]
    
    for service, description in aws_services:
        p = doc.add_paragraph()
        p.add_run(f'{service}: ').bold = True
        p.add_run(description)
    
    doc.add_heading('5.2 Environment Variables', 2)
    
    doc.add_paragraph('Required environment variables for backend deployment:')
    
    env_table = doc.add_table(rows=13, cols=2)
    env_table.style = 'Light List Accent 1'
    
    env_data = [
        ('Variable', 'Description'),
        ('DATABASE_URL', 'PostgreSQL connection string'),
        ('AUTH0_DOMAIN', 'Auth0 tenant domain'),
        ('AUTH0_CLIENT_ID', 'Auth0 application client ID'),
        ('AUTH0_CLIENT_SECRET', 'Auth0 application client secret'),
        ('STRIPE_SECRET_KEY', 'Stripe API secret key'),
        ('STRIPE_WEBHOOK_SECRET', 'Stripe webhook signing secret'),
        ('GEMINI_API_KEY', 'Google Gemini API key'),
        ('AWS_S3_BUCKET', 'S3 bucket for file uploads'),
        ('AWS_REGION', 'AWS region (e.g., us-east-1)'),
        ('JWT_SECRET', 'Secret for signing application JWTs'),
        ('NODE_ENV', 'Environment (production, staging, development)')
    ]
    
    for i, (var, desc) in enumerate(env_data):
        env_table.rows[i].cells[0].text = var
        env_table.rows[i].cells[1].text = desc
        if i == 0:
            env_table.rows[i].cells[0].paragraphs[0].runs[0].bold = True
            env_table.rows[i].cells[1].paragraphs[0].runs[0].bold = True
    
    doc.add_page_break()
    
    # 6. Testing Strategy
    doc.add_heading('6. Testing Strategy', 1)
    
    doc.add_heading('6.1 Unit Tests', 2)
    doc.add_paragraph(
        'Jest for both frontend (React) and backend (NestJS). Target: 80% code coverage.'
    )
    
    unit_test_areas = [
        'Service methods (inventory CRUD, order processing)',
        'Guards and middleware (authentication, authorization)',
        'Utility functions (price calculations, date formatting)',
        'React components (inventory list, POS cart)',
        'Custom hooks (useAuth, useInventory)'
    ]
    
    for area in unit_test_areas:
        doc.add_paragraph(area, style='List Bullet')
    
    doc.add_heading('6.2 Integration Tests', 2)
    doc.add_paragraph(
        'Supertest for API endpoint testing. Tests run against test database with seed data.'
    )
    
    integration_test_areas = [
        'Complete authentication flow (login, token refresh)',
        'Inventory CRUD operations with authorization checks',
        'Order creation and payment processing (Stripe test mode)',
        'Diagnostic submission and response parsing',
        'Work order lifecycle (draft → approved → completed)'
    ]
    
    for area in integration_test_areas:
        doc.add_paragraph(area, style='List Bullet')
    
    doc.add_heading('6.3 End-to-End Tests', 2)
    doc.add_paragraph(
        'Playwright for browser automation. Tests critical user journeys.'
    )
    
    e2e_scenarios = [
        'Complete POS checkout flow (scan items, process payment, print receipt)',
        'AI diagnostic submission and work order creation',
        'Admin user management (create user, assign role, delete user)',
        'Inventory stock adjustment and low-stock alert'
    ]
    
    for scenario in e2e_scenarios:
        doc.add_paragraph(scenario, style='List Bullet')
    
    doc.add_page_break()
    
    # 7. Deployment Process
    doc.add_heading('7. Deployment Process', 1)
    
    doc.add_heading('7.1 CI/CD Pipeline', 2)
    doc.add_paragraph(
        'GitHub Actions workflow triggered on push to main branch.'
    )
    
    pipeline_stages = [
        ('Lint & Format', 'ESLint and Prettier checks for code quality'),
        ('Unit Tests', 'Run Jest tests for frontend and backend'),
        ('Integration Tests', 'Run API tests against test database'),
        ('Security Scan', 'Snyk dependency vulnerability scan'),
        ('Build', 'Docker image build for NestJS backend'),
        ('Push Image', 'Push to Amazon ECR'),
        ('Database Migration', 'Run pending migrations on production database'),
        ('Deploy', 'Update ECS service with new task definition'),
        ('Smoke Tests', 'Basic health checks on production endpoints'),
        ('Notify', 'Slack notification on success/failure')
    ]
    
    for stage, description in pipeline_stages:
        p = doc.add_paragraph()
        p.add_run(f'{stage}: ').bold = True
        p.add_run(description)
    
    doc.add_heading('7.2 Rollback Procedure', 2)
    
    rollback_steps = [
        '1. Identify issue via monitoring alerts or user reports',
        '2. Assess impact and determine if rollback is necessary',
        '3. Navigate to ECS service in AWS Console',
        '4. Select previous task definition revision',
        '5. Update service to use previous revision',
        '6. Wait for new tasks to reach healthy state',
        '7. Verify application functionality',
        '8. If database migrations were run, restore from PITR backup',
        '9. Document incident in postmortem'
    ]
    
    for step in rollback_steps:
        doc.add_paragraph(step)
    
    doc.add_page_break()
    
    # 8. Monitoring & Alerting
    doc.add_heading('8. Monitoring & Alerting', 1)
    
    doc.add_heading('8.1 Application Metrics', 2)
    
    metrics = [
        ('API Response Time', 'P50, P95, P99 latency tracked per endpoint'),
        ('Error Rate', 'Percentage of 5xx responses per endpoint'),
        ('Request Rate', 'Requests per second to identify traffic spikes'),
        ('Database Connections', 'Active connection count vs. max pool size'),
        ('Cache Hit Rate', 'Redis cache effectiveness'),
        ('Stripe Payment Success Rate', 'Successful vs. failed payment intents'),
        ('Gemini API Latency', 'Time to receive diagnostic response'),
        ('Inventory Accuracy', 'System quantity vs. physical count discrepancies')
    ]
    
    for metric, description in metrics:
        p = doc.add_paragraph()
        p.add_run(f'{metric}: ').bold = True
        p.add_run(description)
    
    doc.add_heading('8.2 Alert Conditions', 2)
    
    alerts = [
        ('Critical', 'API 5xx error rate > 5% for 5 minutes → Page on-call engineer'),
        ('Critical', 'Database connection pool exhausted → Page on-call engineer'),
        ('High', 'API P95 latency > 2 seconds for 10 minutes → Slack alert'),
        ('High', 'Stripe payment failure rate > 10% → Slack alert'),
        ('Medium', 'Memory usage > 80% for 15 minutes → Slack alert'),
        ('Medium', 'Disk space < 20% remaining → Slack alert'),
        ('Low', 'Daily backup failure → Email to ops team'),
        ('Low', 'Gemini API quota nearing limit → Email to ops team')
    ]
    
    for severity, condition in alerts:
        p = doc.add_paragraph()
        p.add_run(f'{severity}: ').bold = True
        p.add_run(condition)
    
    doc.add_page_break()
    
    # 9. Performance Optimization
    doc.add_heading('9. Performance Optimization', 1)
    
    doc.add_heading('9.1 Database Optimization', 2)
    
    db_optimizations = [
        'Indexes on frequently queried columns (inventory_items.upc_barcode, users.auth0_id)',
        'Connection pooling with max 20 connections',
        'Query result caching in Redis for inventory lookups',
        'Pagination on list endpoints (max 100 items per page)',
        'Database query optimization using EXPLAIN ANALYZE',
        'Regular VACUUM operations for table maintenance'
    ]
    
    for optimization in db_optimizations:
        doc.add_paragraph(optimization, style='List Bullet')
    
    doc.add_heading('9.2 API Optimization', 2)
    
    api_optimizations = [
        'Response compression (gzip) for payloads > 1KB',
        'ETags for conditional GET requests',
        'Rate limiting: 1000 requests per hour per user',
        'Request batching for bulk operations',
        'GraphQL DataLoader for N+1 query prevention (if GraphQL adopted)',
        'API response caching for public endpoints'
    ]
    
    for optimization in api_optimizations:
        doc.add_paragraph(optimization, style='List Bullet')
    
    doc.add_heading('9.3 Frontend Optimization', 2)
    
    frontend_optimizations = [
        'Code splitting with Next.js dynamic imports',
        'Image optimization with next/image (lazy loading, WebP format)',
        'Static generation for non-dynamic pages',
        'React component memoization for expensive renders',
        'Debouncing search inputs (300ms delay)',
        'Service worker for offline functionality',
        'Bundle size monitoring (target < 200KB initial load)'
    ]
    
    for optimization in frontend_optimizations:
        doc.add_paragraph(optimization, style='List Bullet')
    
    # Save document
    doc.save('/home/claude/A_Full_Service_Auto_Technical_Spec.docx')
    print("Technical Specification document created successfully!")

if __name__ == '__main__':
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    create_technical_spec()