"""Seed the database with initial data."""

import json
from pathlib import Path
from typing import Any

from sqlalchemy import Engine, insert

from backend.database import (
    claims,
    customers,
    engine_for,
    handlers,
    metadata,
    policies,
    settings,
)

DATA_DIR = Path("data")


def load_json_data(filename: str) -> Any:
    """Load JSON data from a file."""
    return json.loads((DATA_DIR / filename).read_text(encoding="utf-8"))


def seed_database(engine: Engine) -> None:
    """Resets data and seeds the database with initial data."""
    metadata.drop_all(engine)
    metadata.create_all(engine)

    handler_rows: list[dict[str, Any]] = load_json_data("handlers.json")
    policy_rows: list[dict[str, Any]] = load_json_data("policies.json")
    customer_rows: list[dict[str, Any]] = load_json_data("customers.json")
    claim_rows: list[dict[str, Any]] = load_json_data("claims.json")
    company: dict[str, Any] = load_json_data("company.json")

    claim_rows = [
        {**claim, "status": "waiting", "attempt_count": 0, "updated_at": ""}
        for claim in claim_rows
    ]
    setting_rows = [
        {"key": "payout_approval_limit", "value": company["payout_approval_limit"]}
    ]

    with engine.begin() as conn:
        conn.execute(insert(handlers), handler_rows)
        conn.execute(insert(policies), policy_rows)
        conn.execute(insert(customers), customer_rows)
        conn.execute(insert(claims), claim_rows)
        conn.execute(insert(settings), setting_rows)


if __name__ == "__main__":
    engine = engine_for()
    seed_database(engine)
