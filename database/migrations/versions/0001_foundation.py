"""foundation schema

Revision ID: 0001_foundation
Revises:
Create Date: 2026-08-20
"""
from alembic import op
import sqlalchemy as sa

revision = "0001_foundation"
down_revision = None
branch_labels = None
depends_on = None


def uuid_pk():
    return sa.Column("id", sa.String(length=36), primary_key=True, nullable=False)


def timestamps():
    return [
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
    ]


def upgrade():
    op.create_table("users", uuid_pk(), sa.Column("email", sa.String(320), nullable=False), sa.Column("hashed_password", sa.String(255), nullable=False), sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.text("1")), *timestamps())
    op.create_index("ix_users_email", "users", ["email"], unique=True)
    op.create_table("brokers", uuid_pk(), sa.Column("code", sa.String(50), nullable=False), sa.Column("name", sa.String(120), nullable=False), *timestamps())
    op.create_index("ix_brokers_code", "brokers", ["code"], unique=True)
    op.create_table("instruments", uuid_pk(), sa.Column("symbol", sa.String(120), nullable=False), sa.Column("exchange", sa.String(30), nullable=False), sa.Column("segment", sa.String(50), nullable=False), sa.Column("instrument_type", sa.String(50), nullable=False), *timestamps())
    op.create_index("ix_instruments_symbol", "instruments", ["symbol"])
    op.create_index("ix_instruments_exchange", "instruments", ["exchange"])
    op.create_index("ix_instruments_segment", "instruments", ["segment"])
    op.create_table("user_profiles", uuid_pk(), sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False), sa.Column("full_name", sa.String(200)), sa.Column("timezone", sa.String(64), nullable=False, server_default="Asia/Kolkata"), *timestamps())
    op.create_index("ix_user_profiles_user_id", "user_profiles", ["user_id"], unique=True)
    op.create_table("broker_accounts", uuid_pk(), sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False), sa.Column("broker_id", sa.String(36), sa.ForeignKey("brokers.id"), nullable=False), sa.Column("account_alias", sa.String(120), nullable=False), sa.Column("client_code_reference", sa.String(120)), sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.text("1")), *timestamps(), sa.UniqueConstraint("user_id", "account_alias", name="uq_broker_account_alias_user"))
    op.create_index("ix_broker_accounts_user_id", "broker_accounts", ["user_id"])
    op.create_index("ix_broker_accounts_broker_id", "broker_accounts", ["broker_id"])
    op.create_table("strategies", uuid_pk(), sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False), sa.Column("name", sa.String(160), nullable=False), sa.Column("strategy_type", sa.String(60), nullable=False, server_default="positional"), sa.Column("description", sa.Text()), *timestamps())
    op.create_index("ix_strategies_user_id", "strategies", ["user_id"])
    op.create_table("trades", uuid_pk(), sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False), sa.Column("instrument_id", sa.String(36), sa.ForeignKey("instruments.id")), sa.Column("strategy_id", sa.String(36), sa.ForeignKey("strategies.id")), sa.Column("status", sa.String(30), nullable=False, server_default="open"), sa.Column("gross_pnl", sa.Numeric(18, 4), nullable=False, server_default="0"), sa.Column("charges", sa.Numeric(18, 4), nullable=False, server_default="0"), sa.Column("net_pnl", sa.Numeric(18, 4), nullable=False, server_default="0"), *timestamps())
    op.create_index("ix_trades_user_id", "trades", ["user_id"])
    op.create_index("ix_trades_status", "trades", ["status"])
    op.create_table("user_preferences", uuid_pk(), sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False), sa.Column("theme", sa.String(20), nullable=False, server_default="system"), sa.Column("ai_analysis_enabled", sa.Boolean(), nullable=False, server_default=sa.text("0")), *timestamps())
    op.create_index("ix_user_preferences_user_id", "user_preferences", ["user_id"], unique=True)
    op.create_table("audit_logs", uuid_pk(), sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id", ondelete="SET NULL")), sa.Column("action", sa.String(100), nullable=False), sa.Column("entity_type", sa.String(100)), sa.Column("entity_id", sa.String(36)), sa.Column("metadata_json", sa.Text()), sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False))
    op.create_index("ix_audit_logs_user_id", "audit_logs", ["user_id"])
    op.create_index("ix_audit_logs_action", "audit_logs", ["action"])
    op.create_index("ix_audit_logs_created_at", "audit_logs", ["created_at"])


def downgrade():
    for table in ["audit_logs", "user_preferences", "trades", "strategies", "broker_accounts", "user_profiles", "instruments", "brokers", "users"]:
        op.drop_table(table)
