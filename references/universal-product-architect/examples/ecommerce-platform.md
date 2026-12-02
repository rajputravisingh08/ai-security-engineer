# Example Blueprint: Men's Clothing E-Commerce Platform

- **Classification:** Transactional E-Commerce Web/Mobile Platform.
- **Key Flows:** Product Discovery -> Product Details (size/color/stock) -> Cart -> Checkout -> Server-Verified Payment -> Order Confirmation -> Tracking -> Cancellation/Return.
- **Security & Billing:** Server-side price calculation, idempotent webhooks, BOLA/IDOR checks on `/orders/{orderId}`.
