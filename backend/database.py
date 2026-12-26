"""Database schema and engine helpers"""

from pathlib import Path

from sqlalchemy import (
    JSON,
    Boolean,
    Column,
    Engine,
    Float,
    ForeignKey,
    Integer,
    MetaData,
    String,
    Table,
    Text,
    create_engine,
)

metadata = MetaData()

handlers = Table(
    "handlers",
    metadata,
    Column("handler_id", String, primary_key=True),
    Column("name", String(255), nullable=False),
    Column("role", String, nullable=False),
    Column("email", String, nullable=False),
    Column("can_approve_over_limit", Boolean, default=False),
)

policies = Table(
    "policies",
    metadata,
    Column("policy_id", String, primary_key=True),
    Column("customer_id", String, nullable=False),
    Column("plan", String, nullable=False),
    Column("add_ons", JSON, nullable=False),
    Column("purchased_on", String, nullable=False),
    Column("sold_through", String, nullable=False),
    Column("trip", JSON, nullable=False),
    Column("travelers", JSON, nullable=False),
    Column("status", String, nullable=False),
)

customers = Table(
    "customers",
    metadata,
    Column("customer_id", String, primary_key=True),
    Column("name", String, nullable=False),
    Column("email", String, nullable=False),
    Column("phone", String, nullable=False),
    Column("date_of_birth", String, nullable=False),
    Column("address", JSON, nullable=False),
    Column("customer_since", String, nullable=False),
    Column("previous_claims", JSON, nullable=True),
)

claims = Table(
    "claims",
    metadata,
    Column("claim_id", String, primary_key=True),
    Column("policy_id", String, ForeignKey("policies.policy_id"), nullable=False),
    Column("customer_id", String, ForeignKey("customers.customer_id"), nullable=False),
    Column("claim_type", String, nullable=False),
    Column("submitted_on", String, nullable=False),
    Column("incident_date", String, nullable=False),
    Column("incident_location", String, nullable=False),
    Column("summary", Text, nullable=False),
    Column("story", Text, nullable=False),
    Column("items", JSON, nullable=False),
    Column("amount_claimed", Float, nullable=False),
    Column("documents", JSON, nullable=True),
    Column("status", String, nullable=False),
    Column("attempt_count", Integer, default=0),
    Column("updated_at", String, nullable=False),
)

decisions = Table(
    "decisions",
    metadata,
    Column("claim_id", String, primary_key=True),
    Column("decision", String, nullable=False),
    Column("payout", Float, nullable=True),
    Column("section", String, nullable=True),
    Column("reason", Text, nullable=True),
    Column("decided_at", String, nullable=False),
)

payments = Table(
    "payments",
    metadata,
    Column("claim_id", String, primary_key=True),
    Column("amount", Float, nullable=False),
    Column("signed_off_by", String, nullable=True),
    Column("signed_off_at", String, nullable=True),
    Column("paid_at", String, nullable=False),
)

agent_steps = Table(
    "agent_steps",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("claim_id", String, ForeignKey("claims.claim_id"), nullable=False),
    Column("thread_id", String, nullable=False),
    Column("step_type", String, nullable=False),
    Column("summary", Text, nullable=False),
    Column("details", JSON, nullable=True),
    Column("created_at", String, nullable=False),
)

settings = Table(
    "settings",
    metadata,
    Column("key", String, primary_key=True),
    Column("value", JSON, nullable=False),
)


def engine_for(db_path: str | Path = Path("backend/fastclaims.db")) -> Engine:
    """Create a SQLAlchemy engine for the given database path."""
    engine = create_engine(
        f"sqlite:///{db_path}", connect_args={"check_same_thread": False}
    )

    metadata.create_all(engine)
    return engine
