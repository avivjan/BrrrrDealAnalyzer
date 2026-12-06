"""Assemble one month's statement from the ledger (figures + plain-language document)."""

from __future__ import annotations

from datetime import date, timedelta
from decimal import Decimal
from typing import Optional

from BL.memberLoan.common.member_loan_access import MemberLoanMembers
from BL.memberLoan.common.member_loan_engine import (
    INTEREST_PAYMENT_ELECTION,
    REVERSAL,
    build_member_loan_monthly_statement_figures,
    first_day_of_next_month,
)
from BL.memberLoan.common.member_loan_interest_free_balances import (
    INTEREST_FREE_EVENT_TYPES,
    interest_free_balances_as_of,
    non_zero_balances,
)
from BL.memberLoan.common.member_loan_ledger_service import (
    DECISION_APPROVED,
    MemberLoanLedgerSnapshot,
    interest_free_parties,
    member_loan_terms,
    plain_event_name_of,
    statement_month_affected_by,
)
from BL.memberLoan.common.member_loan_settings import LOAN_TIME_ZONE
from BL.memberLoan.common.member_loan_statement_document import (
    MemberLoanEventDescription,
    MemberLoanStatementDocument,
    build_member_loan_statement_document,
    format_money,
    format_short_date,
)
from DAL.data_models.memberLoan.models import MemberLoanEvent


def _description(snapshot: MemberLoanLedgerSnapshot, event: MemberLoanEvent, members: MemberLoanMembers) -> MemberLoanEventDescription:
    decision = snapshot.decisions_by_event_id.get(event.id)
    target = snapshot.events_by_id.get(event.reverses_event_id) if event.event_type == REVERSAL else None
    return MemberLoanEventDescription(
        event_id=str(event.id),
        event_type=event.event_type,
        proposed_by_display_name=members.display_name_for(event.proposed_by_username),
        proposed_on=event.proposed_at.astimezone(LOAN_TIME_ZONE).date(),
        approved_by_display_name=members.display_name_for(decision.decided_by_username) if decision else "",
        approved_on=decision.decided_at.astimezone(LOAN_TIME_ZONE).date() if decision else event.effective_date,
        effective_date=event.effective_date,
        amount=None if event.amount is None else Decimal(event.amount),
        written_agreement_date=event.written_agreement_date,
        written_agreement_description=event.written_agreement_description,
        payment_reference=event.payment_reference,
        note=event.note,
        reversal_reason=event.reversal_reason,
        reversed_event_description=_description(snapshot, target, members) if target is not None else None,
    )


def interest_free_loan_lines_for_month(snapshot: MemberLoanLedgerSnapshot, members: MemberLoanMembers, month: date) -> list[str]:
    """The statement's interest-free section: the month's changes, then every balance still owed at its end.
    Empty when there is neither, so the section is left out."""

    month_end = first_day_of_next_month(month) - timedelta(days=1)
    lines = []
    for event in snapshot.events:
        if event.event_type in INTEREST_FREE_EVENT_TYPES and snapshot.is_in_effect(event) and month <= event.effective_date <= month_end:
            description = _description(snapshot, event, members)
            lines.append(
                f"{format_short_date(event.effective_date)} – {plain_event_name_of(event, members)}: "
                f"{format_money(Decimal(event.amount))} (proposed by {description.proposed_by_display_name} on "
                f"{format_short_date(description.proposed_on)}, approved by {description.approved_by_display_name} on "
                f"{format_short_date(description.approved_on)}). No interest."
            )
    balances = non_zero_balances(interest_free_balances_as_of(snapshot.effective_interest_free_events(), month_end))
    for member_role, direction, balance in balances:
        lender_party, borrower_party = interest_free_parties(member_role, direction, members, legal=False)
        lines.append(f"On {format_short_date(month_end)}: {format_money(balance)} owed by {borrower_party} to {lender_party}, interest-free.")
    if lines:
        lines.append("These loans are separate from the loan above: they do not change its principal, interest or Amount Owed.")
    return lines


def count_proposals_waiting_for_month(snapshot: MemberLoanLedgerSnapshot, month: date) -> int:
    count = 0
    for event in snapshot.pending_events():
        target = snapshot.events_by_id.get(event.reverses_event_id) if event.event_type == REVERSAL else None
        if statement_month_affected_by(target or event) == month:
            count += 1
    return count


def build_member_loan_statement_for_month(
    snapshot: MemberLoanLedgerSnapshot, members: MemberLoanMembers, month: date
) -> MemberLoanStatementDocument:
    terms = member_loan_terms()
    figures = build_member_loan_monthly_statement_figures(terms, snapshot.effective_engine_events(), month)

    descriptions = {
        str(event.id): _description(snapshot, event, members)
        for event in snapshot.events
        if snapshot.is_in_effect(event) and event.event_type != INTEREST_PAYMENT_ELECTION
    }
    election: Optional[MemberLoanEvent] = None
    for event in snapshot.events:
        if (
            event.event_type == INTEREST_PAYMENT_ELECTION
            and snapshot.is_in_effect(event)
            and event.effective_date == figures.statement_date
        ):
            if election is None or (
                snapshot.decisions_by_event_id[event.id].decision_sequence
                > snapshot.decisions_by_event_id[election.id].decision_sequence
            ):
                election = event
    reversals = [
        _description(snapshot, event, members)
        for event in snapshot.events
        if event.event_type == REVERSAL
        and snapshot.state_of(event) == DECISION_APPROVED
        and event.reverses_event_id in snapshot.events_by_id
        and statement_month_affected_by(snapshot.events_by_id[event.reverses_event_id]) == month
    ]
    return build_member_loan_statement_document(
        figures,
        terms,
        lender_display_name=members.lender.display_name,
        yarden_display_name=members.yarden.display_name,
        event_descriptions=descriptions,
        interest_election_description=_description(snapshot, election, members) if election else None,
        reversals_approved_in_month=reversals,
        proposals_left_out_count=count_proposals_waiting_for_month(snapshot, month),
        ledger_fingerprint=snapshot.ledger_fingerprint(),
        interest_free_loan_lines=interest_free_loan_lines_for_month(snapshot, members, month),
    )
