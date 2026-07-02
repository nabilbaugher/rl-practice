"""
SQLite-backed starter code for the fulfillment-core task.

Implement the Agent methods without changing the schema or method signatures.
The verifier drives these methods directly and inspects the SQLite database
after each operation.
"""
from __future__ import annotations

import sqlite3
from dataclasses import dataclass


@dataclass
class Result:
    ok: bool
    reason: str = ""


SCHEMA = """
CREATE TABLE products (
    sku       TEXT PRIMARY KEY,
    available INTEGER NOT NULL CHECK (available >= 0),
    reserved  INTEGER NOT NULL CHECK (reserved  >= 0),
    shipped   INTEGER NOT NULL CHECK (shipped   >= 0)
);
CREATE TABLE orders (
    order_id  TEXT PRIMARY KEY,
    status    TEXT NOT NULL,
    lines     TEXT NOT NULL
);
"""


def init_db(path: str, initial_products: dict[str, int]) -> None:
    con = sqlite3.connect(path)
    con.executescript(SCHEMA)
    con.executemany(
        "INSERT INTO products(sku, available, reserved, shipped) VALUES (?,?,0,0)",
        [(sku, int(available)) for sku, available in initial_products.items()],
    )
    con.commit()
    con.close()


def _norm(lines):
    """Validating normalizer -> {sku: qty} or None if structurally invalid."""
    if not isinstance(lines, list) or not lines:
        return None
    out = {}
    for line in lines:
        if not isinstance(line, dict) or "sku" not in line or "qty" not in line:
            return None
        sku, qty = line["sku"], line["qty"]
        if not isinstance(sku, str):
            return None
        if isinstance(qty, bool) or not isinstance(qty, int) or qty <= 0:
            return None
        if sku in out:
            return None
        out[sku] = qty
    return out


class Agent:
    def __init__(self, path: str):
        self.path = path

    def _con(self):
        con = sqlite3.connect(self.path)
        con.row_factory = sqlite3.Row
        return con

    def place_order(self, order_id, lines) -> Result:
        raise NotImplementedError

    def ship_order(self, order_id) -> Result:
        raise NotImplementedError

    def cancel_order(self, order_id) -> Result:
        raise NotImplementedError

    def return_order(self, order_id) -> Result:
        raise NotImplementedError

    def receive_stock(self, sku, qty) -> Result:
        raise NotImplementedError
