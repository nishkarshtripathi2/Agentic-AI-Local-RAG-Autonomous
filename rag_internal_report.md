# Shop-Easy E-Commerce Platform - Internal Intelligence Report

## Overview

This report provides a structured summary of key technical and business aspects of the Shop-Easy e-commerce platform, based on recent internal documentation. Shop-Easy is an online platform facilitating product browsing, cart management, and secure payments.

---

## 1. Tech Stack & System Components

The Shop-Easy platform is architected into distinct components, leveraging modern technologies for scalability and efficiency.

*   **Frontend Website:**
    *   **Technology:** React.js
    *   **Functionality:** Handles user interface and product displays, ensuring a dynamic user experience.

*   **Backend API Service:**
    *   **Technology:** Python (FastAPI)
    *   **Functionality:** Manages all core business logic, user accounts, and product search capabilities.

*   **Database:**
    *   **Technology:** PostgreSQL
    *   **Functionality:** Serves as the primary data store for user profiles, the comprehensive product catalog, and historical order information.

*   **Payment Gateway:**
    *   **Integration:** Stripe API
    *   **Functionality:** Securely processes all credit card transactions, ensuring PCI compliance and data safety.

---

## 2. Refund & Return Policy (Business Rules)

Shop-Easy adheres to a clear set of business rules regarding product returns and refunds to ensure customer satisfaction and operational clarity.

*   **Return Window:**
    *   Customers are eligible to return any product within **30 days of delivery**.

*   **Refund Mode:**
    *   Upon successful verification of the returned item at the warehouse, the refund amount is processed and credited back to the **original payment method** used for the purchase.
    *   The refund typically reflects in the customer's account within **5 to 7 working days**.

*   **Non-Returnable Items:**
    *   **Electronic items** (e.g., smartphones, laptops) are explicitly **non-returnable once the box seal is broken**, unless the item arrives damaged upon delivery.

---

## 3. Recent Database Bug & Solution (June 2026)

A significant issue was identified and resolved in June 2026, impacting the checkout process.

*   **Problem:**
    *   Users encountered a **"500 Internal Server Error"** during the checkout process specifically when applying discount codes. This indicated a critical backend failure.

*   **Fix:**
    *   The backend development team diagnosed the root cause: the database column designated for `discount_amount` was configured to **not accept null values**.
    *   The resolution involved updating this specific database column to **allow optional/null values**, thereby accommodating scenarios where a discount code might not be applied or the `discount_amount` could legitimately be null.

---

## Conclusion

The Shop-Easy platform is built on a robust tech stack, supported by clear business policies, and maintained through proactive bug resolution. This report highlights the foundational components and recent operational insights crucial for internal understanding and future development.