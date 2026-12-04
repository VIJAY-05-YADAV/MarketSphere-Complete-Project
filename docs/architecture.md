# Architecture & data flow

```mermaid
flowchart LR
  C[Customer / Seller / Staff] --> W[Next.js App Router]
  W -->|JWT REST| A[Express API]
  A --> P[(PostgreSQL)]
  A --> R[(Redis cache/jobs infrastructure)]
  A --> F[FastAPI pricing / feeds / recommendations]
  A --> S[Sandbox payment ledger]
```

Express is the authoritative owner of users, sellers, catalog, carts, orders, stock ledger, payments, returns, reviews and audit events. FastAPI receives explicit payloads for stateless computation and does not own marketplace records. PostgreSQL constraints protect uniqueness and non-negative stock. Checkout opens a transaction, locks cart and product rows, verifies available stock, writes the order and payment record, decrements stock, writes ledger rows, clears the cart, and commits atomically. A failure rolls back all changes.

## Trust boundaries

- Browser data is untrusted; request bodies are validated with Zod.
- JWT roles are enforced in API middleware.
- Seller product updates are scoped to the seller's own seller record.
- Customer order reads are scoped to their user ID; staff roles may read marketplace orders.
- Payment references are explicitly sandbox-only. Production integrations require provider signature verification, event deduplication, timeouts, retries and idempotency keys.

## ER overview

```mermaid
erDiagram
 USERS ||--o| SELLERS : owns
 SELLERS ||--o{ PRODUCTS : lists
 USERS ||--o| CARTS : has
 CARTS ||--o{ CART_ITEMS : contains
 PRODUCTS ||--o{ CART_ITEMS : selected
 USERS ||--o{ ORDERS : places
 ORDERS ||--o{ ORDER_ITEMS : contains
 PRODUCTS ||--o{ ORDER_ITEMS : purchased
 PRODUCTS ||--o{ STOCK_LEDGER : movement
 ORDERS ||--o| PAYMENTS : paid_by
 ORDERS ||--o{ RETURNS : may_have
 PRODUCTS ||--o{ REVIEWS : receives
 USERS ||--o{ REVIEWS : writes
```
