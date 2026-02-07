# Master Prompt: A Full Service Auto

## Executive Summary
This document outlines the technical specifications for "A Full Service Auto," a comprehensive inventory management and point-of-sale (POS) system designed specifically for auto parts stores. The application will provide full CRUD (Create, Read, Update, Delete) operations for a catalog of up to 10,000 unique parts, each with quantities up to 100. Key features include an integrated barcode/UPC scanning system for rapid inventory handling, a secure user authentication system with role-based access control, and payment processing powered by Stripe. A standout feature is the integration of Google's Gemini 2.5 Pro AI, which will offer preliminary diagnostic assistance to staff based on customer descriptions of vehicle issues, suggesting potential causes and relevant parts from the store's inventory.

From a security and compliance perspective, the application is designed with a security-first mindset. All payment processing will be handled through Stripe's SDKs to ensure PCI DSS compliance by preventing raw payment card data from ever touching our servers. User data, including credentials and any personally identifiable information (PII), will be protected using industry-standard encryption both in transit (TLS 1.3) and at rest (AES-256). A robust Role-Based Access Control (RBAC) system will ensure that employees can only access the data and functionality necessary for their roles, minimizing the risk of unauthorized access or data leakage.

The target audience is the staff of an auto parts store, including managers, cashiers, and inventory clerks. The system aims to streamline daily operations, from managing stock levels and processing sales to enhancing customer service with AI-driven insights. The architecture will be built on a modern, scalable tech stack, ensuring reliability and performance in a fast-paced retail environment. This specification will guide the development team in building a secure, compliant, and feature-rich application that delivers significant value to its users.

## 1. Target Users and Needs
The application is an internal tool designed to be used by the employees of an auto parts store. The primary users and their needs are defined below.

*   **Store Manager / Administrator:**
    *   **Needs:** Full oversight of store operations. They need to add/remove employee accounts, assign roles, manage the entire product catalog, set pricing, view comprehensive sales reports, track inventory levels, and configure store settings (e.g., tax rates).
    *   **Data Privacy/Security Expectations:** Expects robust security to protect sensitive business data (sales figures, profit margins) and employee information. Requires audit logs to track significant actions within the system.

*   **Cashier / Sales Staff:**
    *   **Needs:** A fast and efficient system to serve customers. They need to quickly look up parts by name, SKU, or barcode scan. They require a simple point-of-sale interface to add items to a cart, process payments securely via Stripe, and generate receipts.
    *   **Data Privacy/Security Expectations:** Needs a simple, secure login. Expects the system to handle customer payment information without exposing them or the business to risk. Access should be limited strictly to sales and inventory lookup functions.

*   **Inventory Clerk:**
    *   **Needs:** Tools for efficient stock management. They need to perform CRUD operations on inventory items, update stock quantities, conduct stock-takes using the barcode scanner, and receive alerts for low-stock items.
    *   **Data Privacy/Security Expectations:** Requires access to product data but should not have access to sales reports, user management, or other administrative functions.

*   **Mechanic / Technician (as a user of the AI tool):**
    *   **Needs:** A tool to quickly diagnose customer vehicle issues. They need a simple interface to input a customer's description of a problem and receive a list of potential causes and required parts, directly linked to the store's inventory.
    *   **Data Privacy/Security Expectations:** Expects the diagnostic tool to be a private, internal resource. Any customer information entered should be handled transiently and not stored long-term unless necessary for a work order.

## 2. Core Features and Functionality

### 2.1 User Authentication and Role-Based Access Control (RBAC)
*   **Description:** A secure system for user registration, login, and session management. Access to features will be governed by pre-defined roles (e.g., Admin, Cashier, Inventory Clerk).
    *   **Admin:** Full CRUD access to all system data.
    *   **Cashier:** Read access to inventory, create/process sales.
    *   **Inventory Clerk:** CRUD access to inventory items, no access to sales or user data.
*   **Security Implications:**
    *   Passwords must be hashed using a strong, salted algorithm (e.g., Argon2).
    *   Session management will be handled via JSON Web Tokens (JWTs) with short expiry times and a refresh token mechanism.
    *   Implement brute-force protection (rate limiting, account lockout).
*   **Compliance Requirements:** N/A for this feature directly, but it is a foundational control for protecting data covered by other regulations.

### 2.2 Inventory Management System
*   **Description:** Full CRUD functionality for the auto parts catalog. Users can add, view, edit, and delete product information.
    *   **Product Attributes:** Part Name, SKU, UPC, Description, Price, Cost, Quantity on Hand, Supplier, Vehicle Compatibility (Make, Model, Year), Location in Store.
    *   **Barcode/UPC Scanning:** The application (web or mobile) will use the device's camera or a connected USB scanner to read barcodes for instant product lookup, inventory updates, and adding items to the POS cart.
    *   **Low-Stock Alerts:** Automated notifications for administrators when inventory for an item drops below a configurable threshold.
*   **Security Implications:**
    *   Authorization checks must be enforced at the API level to ensure only users with appropriate roles (Admin, Inventory Clerk) can modify inventory data.
    *   Input validation is critical to prevent injection attacks (e.g., SQLi, XSS) through product description fields.
*   **Compliance Requirements:** N/A.

### 2.3 Point of Sale (POS) System with Stripe Integration
*   **Description:** A streamlined interface for processing customer sales.
    *   Add items to a cart via search or barcode scan.
    *   Calculate subtotal, taxes, and total.
    *   Integrate with Stripe Terminal for in-person payments or Stripe Elements for keyed-in transactions, ensuring secure payment processing.
    *   Generate and print/email customer receipts.
    *   Process returns and refunds.
*   **Security Implications:**
    *   **Crucially, no raw credit card numbers, CVCs, or expiration dates will ever be stored or transmitted through the application's backend.** All payment processing will be handled by the Stripe SDK on the client-side, which sends a secure token to the backend for charge creation.
    *   All communication with the Stripe API must be over HTTPS. Stripe API keys must be stored securely (e.g., environment variables, secrets manager) and never exposed on the client-side.
*   **Compliance Requirements:**
    *   **PCI DSS:** Adherence is mandatory. By using Stripe Elements/Terminal, the application's PCI compliance scope is drastically reduced to SAQ A or SAQ A-EP, as sensitive cardholder data is isolated from the application environment.

### 2.4 AI-Powered Vehicle Diagnostics
*   **Description:** An assistant tool to help staff diagnose vehicle problems.
    *   A simple text input field where staff can enter a customer's description of the issue (e.g., "car is making a grinding noise when I turn left").
    *   The backend will send this description to the Gemini 2.5 Pro API via a carefully crafted prompt.
    *   The AI's response, containing potential causes and a list of suggested parts, will be displayed to the user.
    *   Suggested parts will be automatically cross-referenced with the store's inventory to show availability and location.
*   **Security Implications:**
    *   All user input must be sanitized to prevent prompt injection attacks.
    *   The Gemini API key must be stored securely on the backend and never exposed to the client.
    *   Implement rate limiting on this feature to prevent API abuse and control costs.
    *   Establish a clear policy that no PII (e.g., customer name, license plate) should be entered into the diagnostic tool.
*   **Compliance Requirements:** If any PII is inadvertently entered, it could trigger GDPR/CCPA considerations. The system should be designed to avoid storing these diagnostic queries long-term.

## 3. Monetization Strategy
The application will operate on a Business-to-Business (B2B) Software-as-a-Service (SaaS) model. The auto parts store will be the customer.

*   **Revenue Streams:**
    *   **Subscription Plans:** A recurring monthly or annual fee. Tiers could be based on:
        *   **Basic:** Core inventory and POS functionality for a limited number of users.
        *   **Pro:** Includes advanced reporting, unlimited users, and the AI Diagnostics feature.
        *   **Enterprise:** Custom solutions for multi-store chains.
*   **Payment Security & Compliance:**
    *   All subscription payments from the auto parts store to "A Full Service Auto" will be processed through Stripe Subscriptions.
    *   This ensures PCI DSS compliance for the SaaS business itself, as no sensitive payment data from the store owner will be handled by our servers.

## 4. Data Architecture and Storage Requirements

### Data Models
A relational database (e.g., PostgreSQL) is recommended.

```sql
-- Users and Roles
CREATE TABLE Roles (
    role_id SERIAL PRIMARY KEY,
    role_name VARCHAR(50) UNIQUE NOT NULL -- 'Admin', 'Cashier', 'InventoryClerk'
);

CREATE TABLE Users (
    user_id SERIAL PRIMARY KEY,
    username VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role_id INT REFERENCES Roles(role_id),
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Inventory
CREATE TABLE Products (
    product_id SERIAL PRIMARY KEY,
    sku VARCHAR(100) UNIQUE NOT NULL,
    upc VARCHAR(50) UNIQUE,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    price DECIMAL(10, 2) NOT NULL,
    quantity INT NOT NULL DEFAULT 0,
    -- Other fields: supplier_id, category_id, etc.
    last_updated TIMESTAMPTZ DEFAULT NOW()
);

-- Sales
CREATE TABLE Sales (
    sale_id SERIAL PRIMARY KEY,
    user_id INT REFERENCES Users(user_id),
    total_amount DECIMAL(10, 2) NOT NULL,
    stripe_charge_id VARCHAR(255) UNIQUE NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE SaleItems (
    sale_item_id SERIAL PRIMARY KEY,
    sale_id INT REFERENCES Sales(sale_id),
    product_id INT REFERENCES Products(product_id),
    quantity_sold INT NOT NULL,
    price_at_sale DECIMAL(10, 2) NOT NULL
);

-- AI Logs (for auditing and improvement, not long-term storage of PII)
CREATE TABLE AiDiagnosticLogs (
    log_id SERIAL PRIMARY KEY,
    user_id INT REFERENCES Users(user_id),
    input_prompt_hash VARCHAR(255) NOT NULL, -- Hash of the prompt to avoid storing raw text
    api_response JSONB,
    created_at TIMESTAMPTZ DEFAULT NOW()
);
```

### Data Handling
*   **Sensitive Data:**
    *   `Users.password_hash`: Must be encrypted at rest.
    *   `stripe_charge_id`: While not card data, it's sensitive transaction information and should be protected.
    *   All PII related to the store's employees or customers (for receipts) must be encrypted at rest.
*   **Data Retention and Deletion:**
    *   **Sales Data:** Retain for a minimum of 7 years for financial auditing and tax purposes.
    *   **User Data:** Deleted upon request or when an employee account is terminated by an admin.
    *   **AI Logs:** Retain for 90 days for analysis, then automatically purged or anonymized.
*   **Backup and Disaster Recovery:**
    *   The primary database must be backed up automatically on a daily basis.
    *   Implement Point-In-Time Recovery (PITR) to allow restoration to any point within the last 7 days.
    *   Backups must be encrypted and stored in a separate, secure location (e.g., different geographic region).

## 5. UI/UX Requirements
*   **General UI:** A clean, high-contrast, and intuitive interface that is easy to use in a potentially busy and poorly lit workshop or retail environment. The design must be responsive, working seamlessly on desktops, tablets, and potentially mobile devices.
*   **User Experience (UX):**
    *   **Performance:** The application must be fast and responsive, especially for barcode scanning and POS transactions.
    *   **POS Flow:** The checkout process should require minimal clicks/taps.
    *   **AI Diagnostics:** The interface should be a simple text box, and the results should be presented in a clear, easy-to-scan format, with direct links to the relevant product pages in the inventory.
*   **Security-Friendly UX:**
    *   **Authentication:** The login flow must be clear and simple. Provide secure "Forgot Password" functionality.
    *   **Consent:** If any user data is collected for analytics, clear consent mechanisms must be provided.
    *   **Permissions:** Users should never see UI elements for actions they are not authorized to perform.
*   **Accessibility:** The application should strive for compliance with Web Content Accessibility Guidelines (WCAG) 2.1 Level AA to ensure it is usable by people with disabilities.

## 6. Technical Specifications
*   **Frontend:**
    *   **Framework:** React or Vue.js.
    *   **Barcode Scanning:** Utilize a library like `react-zxing` or a similar WebRTC-based solution for camera access.
*   **Backend:**
    *   **Framework:** Node.js with NestJS or Python with FastAPI for building a robust, typed API.
    *   **Database:** PostgreSQL.
*   **Authentication:**
    *   **Mechanism:** JWTs with an OAuth 2.0 Password Grant flow for the primary application.
    *   **Password Hashing:** Argon2id.
*   **API & Integrations:**
    *   **Internal API:** RESTful or GraphQL API, secured with JWT authentication and RBAC middleware.
    *   **Stripe API:** Use the official `stripe-node` library on the backend and `Stripe.js` with `Stripe Elements` on the frontend.
    *   **Google Gemini API:** Use the official Google AI client library for server-to-server communication.
*   **Infrastructure:**
    *   **Cloud Provider:** AWS, GCP, or Azure.
    *   **Hosting:** Containerized application (Docker) orchestrated with Kubernetes (EKS, GKE) or hosted on a serverless platform (e.g., AWS Lambda + API Gateway) for scalability.
    *   **Database:** Managed database service (e.g., AWS RDS, Google Cloud SQL).
    *   **Secrets Management:** Use a dedicated service like AWS Secrets Manager or HashiCorp Vault to store API keys and database credentials.
*   **Security & Encryption:**
    *   **In Transit:** Enforce TLS 1.3 across all endpoints.
    *   **At Rest:** Enable encryption on the managed database instance (e.g., AWS KMS) and any object storage (e.g., S3).
*   **Monitoring & Logging:**
    *   Implement centralized logging (e.g., ELK Stack, Datadog) to capture application logs, access logs, and security events.
    *   Set up alerts for critical errors and suspicious activities (e.g., multiple failed login attempts).

## 7. Security Integration
This project will adhere to a security-by-design methodology. All technical decisions must align with the following security blueprint:

*   **Data Protection:** All sensitive data identified in Section 4 will be encrypted at rest and in transit.
*   **Compliance:** The architecture for payment processing is explicitly designed to minimize PCI DSS scope. No raw cardholder data will enter the application environment.
*   **Authentication & Authorization:** Secure authentication with JWTs and strong password hashing is a baseline requirement. All API endpoints must be protected by middleware that validates the JWT and checks the user's role against the required permissions for that action.
*   **Security Best Practices:**
    *   Follow OWASP Top 10 recommendations (e.g., input validation, output encoding, security headers).
    *   Use a secrets management service for all credentials and API keys.
    *   Regularly scan dependencies for known vulnerabilities (e.g., `npm audit`, Snyk).
    *   Implement a strict Content Security Policy (CSP) to mitigate XSS attacks.

## 8. Actionable Next Steps for Developer
1.  **Environment Setup:** Configure a secure cloud environment (e.g., AWS VPC with private/public subnets). Provision a managed PostgreSQL database with encryption at rest enabled. Set up a secrets management service (e.g., AWS Secrets Manager).
2.  **Project Scaffolding:** Initialize the backend (e.g., NestJS) and frontend (e.g., React) projects. Set up Dockerfiles for containerization.
3.  **Implement Authentication & RBAC:** Build the User and Role data models. Implement the registration and login endpoints with secure password hashing (Argon2) and JWT generation. Create middleware to protect routes based on user roles.
4.  **Develop Core Inventory API:** Build the CRUD API endpoints for the `Products` resource. Ensure all endpoints are protected by the RBAC middleware created in the previous step.
5.  **Build Frontend Inventory UI:** Create the frontend components for listing, adding, editing, and deleting inventory items. Integrate a barcode scanning library to populate product lookup fields.
6.  **Integrate Stripe (Test Mode):** On the backend, install the Stripe SDK and create API endpoints to create a `PaymentIntent`. On the frontend, implement Stripe Elements to create a secure payment form. Do not handle any raw card details.
7.  **Build POS Interface:** Develop the frontend POS interface where users can add items to a cart and complete the checkout flow using the Stripe integration.
8.  **Integrate Gemini API:** Create a secure backend service that takes a user prompt, sanitizes it, and calls the Gemini 2.5 Pro API. Store the API key in the secrets manager. Develop the simple UI for this feature.
9.  **Implement Logging & Monitoring:** Configure the application to send structured logs (JSON) to a centralized logging service. Set up basic health check and error monitoring dashboards.
10. **Initial Security Review:** Conduct a preliminary review of the implemented features against the OWASP Top 10. Check for issues like missing input validation, insecure API endpoints, and exposed secrets. Begin setting up automated dependency scanning in the CI/CD pipeline.