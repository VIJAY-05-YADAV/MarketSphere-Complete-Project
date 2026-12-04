# MarketSphere — Multi-Vendor Commerce, Inventory & Order Platform

A full-stack educational marketplace starter built against the supplied Project 04 assessment brief. It includes a Next.js operations dashboard/storefront, Express REST API, PostgreSQL data model, Redis service, FastAPI pricing/recommendation/feed engine, Docker Compose, and API documentation.

> **Important honesty note:** this is a local, demonstrable educational implementation. Payment is a deterministic sandbox record (no real money is moved); shipping provider callbacks, email, object storage, production CDN/HTTPS, cloud deployment, CI registry publishing, and rollback are not connected to real third-party accounts. Do not represent those as live integrations. Use synthetic data only.

## Run locally (Docker recommended)

1. Install Docker Desktop and start its Linux engine.
2. In this folder copy `.env.example` to `.env` and replace `JWT_SECRET` with a long random value.
3. Run:

```bash
docker compose up --build
```

4. Open the dashboard at http://localhost:3000, API at http://localhost:4000, Swagger at http://localhost:8000/docs.
5. API health: `GET http://localhost:4000/health`; analytics health: `GET http://localhost:8000/health`.

Demo users (seeded password is `password`):

| Role | Email |
|---|---|
| Marketplace admin | admin@marketsphere.local |
| Customer | customer@marketsphere.local |
| Seller | seller@marketsphere.local |

For production, replace demo credentials, configure secrets, TLS/reverse proxy, backups, private DB networking, monitoring, and external sandbox providers.

## Implemented capabilities

- Role-based authentication: customer, seller, warehouse, support, admin. Public registration always creates a customer.
- Product catalog, search/filter, product detail API, seller-owned product creation/update, SKU and stock constraints.
- Cart management and transactional checkout with row locks, stock decrement, stock ledger, promotion code support, and sandbox payment record.
- Order listing and staff status transitions; customer order privacy.
- Return requests and support/admin review/refund status; product reviews.
- Seller onboarding, seller directory, inventory listing, audit log, dashboard metrics and seven-day revenue series. Product variants, customer/payment views, and per-order seller commission settlements are also included.
- FastAPI pricing/commission calculator, bulk feed normalization, and explainable recommendation fallback.
- PostgreSQL constraints/indexes, Redis container, health checks, Dockerized services, basic API tests.

## Assessment coverage matrix (15)

| # | Assessment | Included / evidence |
|---|---|---|
| 01 | Storefront and seller UI | Responsive storefront, product search, operations dashboard, inventory/orders views |
| 02 | Commerce backend APIs | Auth, catalog, cart, checkout, orders, promotion, returns, reviews, sellers |
| 03 | Database model | PostgreSQL schema for users, sellers, products/SKUs, carts, orders, ledger, payments, returns, reviews, audit |
| 04 | Marketplace security | JWT, RBAC, seller ownership checks, validation, Helmet, rate limiting, customer order isolation |
| 05 | Python pricing/feed engine | `/pricing/calculate`, `/feeds/normalize` |
| 06 | FastAPI recommendations | `/recommendations`, explainable no-history fallback |
| 07 | Inventory reservation engine | Transaction + `FOR UPDATE`, atomic stock decrement, stock ledger; reservation expiry worker remains a future extension |
| 08 | Third-party integrations | Sandbox payment record; real provider webhook/email/storage connectors are documented as not connected |
| 09 | Docker marketplace environment | Compose for web, API, FastAPI, PostgreSQL, Redis; worker is not separately deployed |
| 10 | Git collaboration/reviews | GitHub workflow template and PR template; branch protection/owners must be enabled in repository settings |
| 11 | CI/CD | GitHub Actions quality/build workflow; deployment publishing and production rollback require secrets/hosting |
| 12 | Commerce test suite | Basic API contract tests included; full concurrency, duplicate webhook, partial refund and Playwright suites are follow-up work |
| 13 | API documentation | Swagger at `/docs`, `postman_collection.json` |
| 14 | Deployment | Docker-ready local environment; production HTTPS/CDN/backups/monitoring are deployment tasks |
| 15 | Incident simulation | RCA runbook and verification checklist in `docs/incident-runbook.md` |

## API quick start

Login:

```bash
curl -X POST http://localhost:4000/api/auth/login -H 'Content-Type: application/json' -d '{"email":"admin@marketsphere.local","password":"password"}'
```

Use the returned token as `Authorization: Bearer <token>`.

- `GET /api/dashboard`
- `GET /api/products?q=headphones&category=Electronics`
- `POST /api/cart/items` with `{ "product_id": 1, "quantity": 1 }`
- `POST /api/checkout` with optional `{ "promo_code": "WELCOME10" }`
- `GET /api/orders`, `PATCH /api/orders/:id/status`
- `POST /api/returns`, `PATCH /api/returns/:id`
- `POST /api/reviews`, `GET /api/inventory`, `GET /api/sellers`, `GET /api/audit-logs`, `GET /api/payments`, `GET /api/customers`, `GET /api/returns`, `GET /api/settlements`, `POST /api/settlements/run`

## Local development without Docker

- API: `cd apps/api && npm install && npm start`
- Web: `cd apps/web && npm install && npm run dev`
- Analytics: `cd services/analytics && python -m venv .venv && pip install -r requirements.txt && uvicorn main:app --reload --port 8000`
- PostgreSQL and Redis must be running; set environment variables from `.env.example`.

## Testing

- API smoke/contract tests: `cd apps/api && npm test`
- Analytics tests can be added/run with `cd services/analytics && pytest`.
- For a rigorous submission, add database-backed integration tests, concurrent last-item checkout tests, webhook idempotency tests, refund dedupe tests, frontend RTL/Playwright tests, and attach CI evidence.

## Architecture

- Next.js owns presentation and browser state.
- Express owns authentication and authoritative commerce writes.
- PostgreSQL is the system of record.
- Redis is provisioned for caching/job infrastructure; current core checkout is synchronous and does not yet enqueue BullMQ jobs.
- FastAPI owns deterministic pricing/feed processing and recommendation ranking.

See `docs/architecture.md`, `docs/api.md`, and `docs/incident-runbook.md`.
