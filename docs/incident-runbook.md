# Incident simulation & RCA runbook

## 1. Overselling / last-item race
**Expected control:** checkout locks product rows using `FOR UPDATE`, verifies stock inside the transaction, decrements stock, and commits once. A competing checkout sees updated stock and receives HTTP 409. **Verify:** create one SKU with stock=1, place it in two different customer carts, send two checkouts concurrently, assert exactly one order/payment succeeds and stock is 0 (never negative).

## 2. Stale stock
Compare `products.stock` with the sum of `stock_ledger.delta` plus opening balance. Reconcile only through a reviewed adjustment transaction and write an audit event. Do not silently overwrite stock.

## 3. Payment/order mismatch
Sandbox currently creates payment and order in the same database transaction. For a real provider, persist a pending payment intent, verify signed callbacks, deduplicate by provider event ID, and reconcile provider status before fulfillment.

## 4. Slow search
Inspect query plans, retain category index, add measured trigram/full-text indexes as needed, enforce pagination, and measure p95 latency before/after.

## 5. Failed shipping callback
Use an inbox table with unique provider event ID, retry with bounded exponential backoff, dead-letter after max attempts, and provide a manual replay path. Provider callback is not live in this educational build.

## 6. Duplicate refund
Enforce a unique refund/provider idempotency key and cap cumulative refunds at captured amount. This build only marks a return as refunded; real payment refund execution is not connected.

## Evidence checklist
Capture request IDs/logs, before/after database rows, exact failing request, root cause, regression test output, and post-fix verification. Record any remaining limitation honestly.
