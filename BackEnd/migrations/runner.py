"""Hand-rolled schema migrations, run once at import time by `bootstrap`.

`Base.metadata.create_all` only creates tables that do not exist yet, so every
column added after a table shipped is reconciled here. All migrations are
Postgres-only and idempotent; SQLite (the test harness) gets correct tables
straight from `create_all`.

The module-global `engine` that these functions used to close over is now passed
in explicitly -- that is the only change from the code that lived in `main.py`.
"""

from contextlib import contextmanager

from sqlalchemy import text, inspect as sa_inspect

from DAL.data_models import (
    LiquidityTransaction,
    DEFAULT_BRRRR_STAGE_SLUGS_BY_LEGACY_INT,
    DEFAULT_FLIP_STAGE_SLUGS_BY_LEGACY_INT,
)
from migrations.add_column import add_column_if_missing  # noqa: F401  (re-exported; steps import it from here too)
from migrations.steps.bought_stage_to_string import migrate_bought_stage_to_string
from migrations.steps.months_to_days import migrate_months_until_refi_to_days
from migrations.steps.widen_money_columns import widen_money_columns
from migrations.steps.widen_rate_columns import widen_rate_columns
from migrations.steps.brrr_lifecycle_columns import add_brrr_lifecycle_columns
from migrations.steps.liquidity_amounts_in_dollars import convert_liquidity_amounts_to_dollars
from migrations.steps.brrr_contract_date_and_required_buy_closing_date import require_brrr_contract_date_and_buy_closing_date
from migrations.steps.member_loan_append_only_triggers import add_member_loan_append_only_triggers
from migrations.steps.inspection_link_to_active_deals import add_inspection_links_to_active_deals
from migrations.steps.construction_account_rows_replace_cushion_and_stolen_money import (
    flag_deals_with_cushion_or_stolen_money_rows_as_liquidity_out_of_date,
)


# Arbitrary but fixed key identifying "this app's schema migration".
MIGRATION_LOCK_KEY = 8_147_233_901


@contextmanager
def migration_lock(engine):
    """Serialise `run_migrations` across processes.

    Migrations run at *import* time, so every uvicorn worker runs them at once
    on boot. Two workers both seeing `days_until_refi` missing would both try
    to add it; one wins, the other dies on "column already exists" and takes
    the deploy with it. A Postgres advisory lock makes the second worker wait
    and then find the work already done.

    Held for the duration of the `with` block by its own transaction, and
    released when that commits. A no-op off Postgres -- SQLite in the tests is
    single-process by construction.
    """
    if engine.dialect.name != "postgresql":
        yield
        return
    with engine.begin() as lock_conn:
        lock_conn.execute(
            text("SELECT pg_advisory_xact_lock(:key)"),
            {"key": MIGRATION_LOCK_KEY},
        )
        yield


def run_migrations(engine):
    with migration_lock(engine):
        _run_migrations_locked(engine)


def _run_migrations_locked(engine):
    inspector = sa_inspect(engine)
    table_names = inspector.get_table_names()

    # BRRRR-specific columns added after initial schema. New rows pick up the
    # default from the model; existing rows are backfilled here so all reads
    # are safe (no NULLs, no surprise KeyErrors in the response models).
    for brrr_table in ("active_deals", "bought_brrrr_deals"):
        add_column_if_missing(
            engine,
            inspector,
            brrr_table,
            "refi_points",
            "NUMERIC(5,2) DEFAULT 1.5",
            "1.5",
        )
        add_column_if_missing(
            engine,
            inspector,
            brrr_table,
            "cash_reserve_in_thousands",
            "NUMERIC(12,2) DEFAULT 0",
            "0",
        )

    if "liquidity_transactions" in table_names:
        columns = [col["name"] for col in inspector.get_columns("liquidity_transactions")]

        # Rename legacy columns to their current model names
        renames = {"date": "effective_date", "amount": "amount_k"}
        for old_name, new_name in renames.items():
            if old_name in columns and new_name not in columns:
                with engine.begin() as conn:
                    conn.execute(text(
                        f"ALTER TABLE liquidity_transactions RENAME COLUMN {old_name} TO {new_name}"
                    ))
                columns = [new_name if c == old_name else c for c in columns]
            elif old_name in columns and new_name in columns:
                with engine.begin() as conn:
                    conn.execute(text(
                        f"UPDATE liquidity_transactions SET {new_name} = {old_name} WHERE {new_name} IS NULL"
                    ))
                    conn.execute(text(
                        f"ALTER TABLE liquidity_transactions DROP COLUMN {old_name}"
                    ))
                columns = [c for c in columns if c != old_name]

        # Drop any leftover columns not in the current model. Read from the model, so a column
        # added to it is never dropped here; `amount_k` is kept for the dollars step below.
        expected = {column.name for column in LiquidityTransaction.__table__.columns} | {"amount_k"}
        for col in columns:
            if col not in expected:
                with engine.begin() as conn:
                    conn.execute(text(
                        f"ALTER TABLE liquidity_transactions DROP COLUMN {col}"
                    ))

    # `liquidity_recurring_transactions` is created by `Base.metadata.create_all` on first boot; columns added
    # later are backfilled here. An existing rule's occurrences before today are history (already in the bank
    # balance): they can be overdue from the migration date on, so the series do not all turn overdue at once.
    if "liquidity_recurring_transactions" in table_names:
        add_column_if_missing(engine, inspector, "liquidity_recurring_transactions",
                              "occurrences_can_be_overdue_from", "DATE", "CURRENT_DATE")

    if "liquidity_settings" in table_names:
        columns = [col["name"] for col in inspector.get_columns("liquidity_settings")]
        if "opening_balance_date" not in columns:
            with engine.begin() as conn:
                conn.execute(text(
                    "ALTER TABLE liquidity_settings ADD COLUMN opening_balance_date DATE DEFAULT CURRENT_DATE NOT NULL"
                ))
        if "reserve_k" not in columns and "reserve_dollars" not in columns:
            with engine.begin() as conn:
                conn.execute(text(
                    "ALTER TABLE liquidity_settings ADD COLUMN reserve_k NUMERIC(14,4) DEFAULT 5 NOT NULL"
                ))
        if "opening_balance_k" not in columns and "opening_balance_dollars" not in columns:
            with engine.begin() as conn:
                conn.execute(text(
                    "ALTER TABLE liquidity_settings ADD COLUMN opening_balance_k NUMERIC(14,4) DEFAULT 0 NOT NULL"
                ))

    # The Mercury accounts counted as cash on hand (NULL = every active account).
    add_column_if_missing(engine, sa_inspect(engine), "liquidity_settings", "mercury_account_ids_counted_as_cash", "JSON", None)
    add_column_if_missing(engine, sa_inspect(engine), "liquidity_settings", "timezone_name",
                          "VARCHAR(64) DEFAULT 'America/New_York' NOT NULL", None)
    # The construction account settings, edited in the UI (tasks/todo/ConstructionAccountPerRehab.md).
    for column_name, column_ddl in (
        ("construction_account_refresh_interval_seconds", "INTEGER DEFAULT 30 NOT NULL"),
        ("construction_account_refresh_when_window_regains_focus", "BOOLEAN DEFAULT TRUE NOT NULL"),
        ("construction_account_in_app_transfers_enabled", "BOOLEAN DEFAULT TRUE NOT NULL"),
        ("construction_account_transfers_per_hour_limit", "INTEGER DEFAULT 5 NOT NULL"),
        ("construction_account_maximum_single_transfer_dollars", "NUMERIC(16,2) DEFAULT 100000 NOT NULL"),
    ):
        if "liquidity_settings" in table_names:
            add_column_if_missing(engine, sa_inspect(engine), "liquidity_settings", column_name, column_ddl, None)
    # Why Mercury refused an in-app transfer: its HTTP status (tasks/todo/MercuryTransferRefusalReason.md).
    if "liquidity_construction_account_transfers" in table_names:
        add_column_if_missing(engine, sa_inspect(engine), "liquidity_construction_account_transfers", "mercury_refusal_http_status", "INTEGER", None)
    # What the last instant update (a Mercury webhook) changed, for the open pages (ConstructionAccountPerRehab, Step F).
    if "liquidity_mercury_workspace_reads" in table_names:
        for column_name, column_ddl in (("last_instant_update_at", "TIMESTAMP WITH TIME ZONE"),
                                        ("bank_reported_row_changes_of_last_instant_update", "JSON")):
            add_column_if_missing(engine, sa_inspect(engine), "liquidity_mercury_workspace_reads", column_name, column_ddl, None)
    # The deal milestones approved in the liquidity timeline, and the "rows out of date" flag.
    for brrr_table in ("active_deals", "bought_brrrr_deals"):
        for column_name, column_ddl in (
            ("contract_signed_approved_at", "TIMESTAMP WITH TIME ZONE"),
            ("purchase_closed_approved_at", "TIMESTAMP WITH TIME ZONE"),
            ("rehab_completed_approved_at", "TIMESTAMP WITH TIME ZONE"),
            ("tenant_moved_in_approved_at", "TIMESTAMP WITH TIME ZONE"),
            ("refi_closed_approved_at", "TIMESTAMP WITH TIME ZONE"),
            ("liquidity_rows_out_of_date", "BOOLEAN DEFAULT FALSE NOT NULL"),
        ):
            add_column_if_missing(engine, sa_inspect(engine), brrr_table, column_name, column_ddl, None)

    # Done / overdue on the one-off transactions. Every row already dated in the past was
    # treated as gone by the old timeline, so it starts done: the history never turns overdue.
    for column_name, column_ddl, backfill_value in (
        ("done_at", "TIMESTAMP WITH TIME ZONE", "CASE WHEN effective_date < CURRENT_DATE THEN now() ELSE NULL END"),
        ("originally_planned_date", "DATE", "effective_date"),
        ("user_overrode_date", "BOOLEAN DEFAULT FALSE NOT NULL", None),
        ("user_overrode_amount", "BOOLEAN DEFAULT FALSE NOT NULL", None),
        # Rows imported from a deal's Cash Needed schedule (NULL on a manual transaction).
        ("source_deal_board", "VARCHAR(20)", None),
        ("source_deal_id", "UUID", None),
        ("source_item_key", "VARCHAR(80)", None),
        ("source_occurrence_number", "INTEGER", None),
        ("sequence_within_day", "INTEGER", None),
        ("created_because_refi_is_late", "BOOLEAN DEFAULT FALSE NOT NULL", None),
        ("no_longer_in_the_deal", "BOOLEAN DEFAULT FALSE NOT NULL", None),
    ):
        add_column_if_missing(engine, sa_inspect(engine), "liquidity_transactions", column_name, column_ddl, backfill_value)

    # The liquidity amounts move from thousands to exact dollars. Reflects fresh: the
    # block above may have added a `_k` column. Idempotent.
    convert_liquidity_amounts_to_dollars(engine, sa_inspect(engine))

    # Migrate `bought_stage` from INTEGER -> TEXT, mapping legacy numeric IDs
    # to the stable slug IDs used by the default pipeline template. Idempotent.
    migrate_bought_stage_to_string(engine, inspector, "bought_brrrr_deals", DEFAULT_BRRRR_STAGE_SLUGS_BY_LEGACY_INT)
    migrate_bought_stage_to_string(engine, inspector, "bought_flip_deals", DEFAULT_FLIP_STAGE_SLUGS_BY_LEGACY_INT)

    # Replace `Months_until_refi` with whole `days_until_refi`. Idempotent.
    for brrr_table in ("active_deals", "bought_brrrr_deals"):
        migrate_months_until_refi_to_days(engine, brrr_table)

    # The BRRRR lifecycle columns (dates, granular closing costs, construction
    # budget, holding items, reserves, lowest ARV). Reflects fresh: the steps
    # above may have altered these tables. Idempotent.
    add_brrr_lifecycle_columns(engine, sa_inspect(engine))
    # Both BRRRR dates are mandatory: contract_date is added and every missing date filled. Idempotent.
    require_brrr_contract_date_and_buy_closing_date(engine, sa_inspect(engine))

    # Widen the money columns so a thousands value can hold an exact dollar.
    widen_money_columns(engine)

    # Widen the rate columns so a rate quoted in eighths (7.125%) is stored as typed.
    widen_rate_columns(engine)

    # Google Drive folder link on every deal table (active and bought, both types).
    # Nullable free text, no backfill. Reflects fresh: the lifecycle step above may
    # have altered these tables since the inspector at the top was created.
    google_drive_link_inspector = sa_inspect(engine)
    for deal_table in ("active_deals", "flip_deals", "bought_brrrr_deals", "bought_flip_deals"):
        add_column_if_missing(
            engine,
            google_drive_link_inspector,
            deal_table,
            "google_drive_link",
            "VARCHAR",
            None,
        )

    # Member Loan history is append-only in the database itself: row triggers
    # refuse UPDATE and DELETE (a statement send may only move out of `sending`).
    # The tables come from `create_all`; this only (re)installs the triggers.
    if "member_loan_events" in sa_inspect(engine).get_table_names():
        add_member_loan_append_only_triggers(engine)
        # Whose interest-free loan an event is (tasks/todo/MemberLoanInterestFreeLoans.md). ADD COLUMN
        # fires no row trigger, and the hash chain skips it while NULL, so existing rows still verify.
        add_column_if_missing(
            engine, sa_inspect(engine), "member_loan_events", "interest_free_loan_member_role", "VARCHAR(16)", None
        )

    # An inspection may link to a My Deals deal too (tasks/todo/InspectionLinkToMyDeals.md).
    add_inspection_links_to_active_deals(engine, sa_inspect(engine))

    # The schedule's `rehab_cushion` and `stolen_money` rows became the construction account's deposit and return rows
    # (tasks/todo/ConstructionAccountPerRehab.md): deals that still have a legacy row show Re-sync. Flags each deal once.
    flag_deals_with_cushion_or_stolen_money_rows_as_liquidity_out_of_date(engine, sa_inspect(engine))
