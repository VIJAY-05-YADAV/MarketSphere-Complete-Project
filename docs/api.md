# API reference

Base URL: `http://localhost:4000`. JSON requests; protected routes require `Authorization: Bearer <JWT>`.

| Method | Path | Access | Purpose |
|---|---|---|---|
| GET | `/health` | Public | DB health |
| POST | `/api/auth/register` | Public | Customer registration |
| POST | `/api/auth/login` | Public | Login, JWT |
| GET | `/api/me` | Auth | Current identity |
| GET | `/api/products` | Public | Search/filter catalog |
| GET | `/api/products/:id` | Public | Product detail and review aggregate |
| POST/PATCH | `/api/products` `/api/products/:id` | Seller/Admin | Seller-scoped catalog write |
| GET/POST | `/api/cart` `/api/cart/items` | Customer | Cart read/add |
| DELETE | `/api/cart/items/:productId` | Customer | Remove cart item |
| POST | `/api/checkout` | Customer | Atomic checkout, sandbox payment |
| GET | `/api/orders` | Auth | Own orders or staff orders |
| PATCH | `/api/orders/:id/status` | Staff | Fulfillment transition |
| POST | `/api/returns` | Customer | Return request |
| PATCH | `/api/returns/:id` | Support/Admin | Return decision |
| POST | `/api/reviews` | Auth | Upsert product review |
| POST | `/api/sellers/onboard` | Auth | Seller application |
| GET | `/api/sellers` | Admin | Seller directory |
| GET | `/api/inventory` | Seller/Warehouse/Admin | Stock list |
| GET | `/api/dashboard` | Staff | Marketplace KPIs and trend |
| GET | `/api/audit-logs` | Admin | Audit history |
| GET | `/api/promotions` | Public | Active promo codes |

FastAPI: `/health`, `/pricing/calculate`, `/recommendations`, `/feeds/normalize`; interactive docs at `/docs`.
