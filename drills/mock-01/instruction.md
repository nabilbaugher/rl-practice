# Task: Implement the fulfillment core

You are implementing the inventory operations for a single-warehouse fulfillment
service. Starter code in `/app/agents.py` provides the SQLite schema, DB
initializer, `Result`, and an `Agent` class with five operations left
unimplemented. Implement those methods to satisfy the contract below. Persist
all state in the provided SQLite database; do not change the schema or method
signatures.

## Data model (provided — do not change)

- Product: sku (str), available (int), reserved (int), shipped (int). All ≥ 0.
- Order: order_id (str), lines (list of {sku, qty}), status ∈
  {RESERVED, SHIPPED, CANCELLED, RETURNED}.

available = units sellable now. reserved = units held for placed, unshipped orders.
shipped = units sent to customers.

## Operations

### place_order(order_id, lines) -> Result

Reserve stock for a new order, atomically across all lines (all-or-nothing).

- Reject the whole order if: any qty is not a positive integer; any sku is unknown;
  the same sku appears in more than one line; or any line's qty exceeds that sku's
  current `available`. No partial fulfillment, no backorder.
- On success, for each line: available -= qty, reserved += qty. Store order,
  status RESERVED, with enough line data for later ship/cancel/return.
- order_id is the idempotency key:
  - Same order_id + identical lines: return the original outcome, change no stock.
  - Same order_id + different lines: reject as a conflict, change no state.
- Return a Result whose `ok` field is true on success, false on rejection; include a
  human-readable reason on rejection.

### ship_order(order_id) -> Result

Legal only when status == RESERVED. Each line: reserved -= qty, shipped += qty.
Status -> SHIPPED. Any other status (unknown, SHIPPED, CANCELLED, RETURNED): reject,
no state change.

### cancel_order(order_id) -> Result

Legal only when status == RESERVED. Each line: reserved -= qty, available += qty.
Status -> CANCELLED. Any other status: reject, no state change.

### return_order(order_id) -> Result

Legal only when status == SHIPPED. Each line: shipped -= qty, available += qty.
Status -> RETURNED. Any other status: reject, no state change.

### receive_stock(sku, qty) -> Result

Record a physical goods receipt.

- Reject if sku is unknown or qty is not a positive integer. No state change on reject.
- On success: available += qty.
- NOT idempotent: each call is a distinct physical receipt; repeated calls add repeatedly.
- Does not touch any existing order (no backorders exist, so nothing to auto-fulfill).

## Invariants

- available, reserved, shipped ≥ 0 for every sku, at all times.
- A successful place_order never drives available below 0 (no oversell).
- For each sku, total = available + reserved + shipped changes ONLY via receive_stock,
  and by exactly the received qty. Equivalently, total always equals its initial value
  plus the net received for that sku. No other operation creates or destroys units.

## Up to you

- The concrete type of Result beyond the `ok` field, and all reason text.
- Internal code structure, helpers, how you handle the transaction.
- The order in which independent lines within one order are processed.
