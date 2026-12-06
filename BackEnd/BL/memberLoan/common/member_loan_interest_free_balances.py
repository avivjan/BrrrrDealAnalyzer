"""Interest-free loans between a member and the company (tasks/todo/MemberLoanInterestFreeLoans.md).

Separate from the 1% loan: no interest is ever charged, and none of these
events touches the 1% loan's buckets, interest or Amount Owed. There are four
balances, one per member and direction:

    member_to_company   the member lent the company money; the company repays it
    company_to_member   the company lent the member money; the member repays it

A loan adds to its balance and a repayment takes from it. A repayment may never
take a balance below zero, at any point in the timeline (checked again when an
earlier change is approved or reversed). Pure: no database, no FastAPI, no float.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from typing import Sequence

from BL.memberLoan.common.member_loan_engine import ZERO_DOLLARS, MemberLoanEventRejected

INTEREST_FREE_LOAN_TO_COMPANY = "interest_free_loan_to_company"
INTEREST_FREE_REPAYMENT_BY_COMPANY = "interest_free_repayment_by_company"
INTEREST_FREE_LOAN_TO_MEMBER = "interest_free_loan_to_member"
INTEREST_FREE_REPAYMENT_BY_MEMBER = "interest_free_repayment_by_member"
INTEREST_FREE_EVENT_TYPES = (
    INTEREST_FREE_LOAN_TO_COMPANY,
    INTEREST_FREE_REPAYMENT_BY_COMPANY,
    INTEREST_FREE_LOAN_TO_MEMBER,
    INTEREST_FREE_REPAYMENT_BY_MEMBER,
)
DIRECTION_MEMBER_TO_COMPANY = "member_to_company"
DIRECTION_COMPANY_TO_MEMBER = "company_to_member"
DIRECTION_BY_EVENT_TYPE = {
    INTEREST_FREE_LOAN_TO_COMPANY: DIRECTION_MEMBER_TO_COMPANY,
    INTEREST_FREE_REPAYMENT_BY_COMPANY: DIRECTION_MEMBER_TO_COMPANY,
    INTEREST_FREE_LOAN_TO_MEMBER: DIRECTION_COMPANY_TO_MEMBER,
    INTEREST_FREE_REPAYMENT_BY_MEMBER: DIRECTION_COMPANY_TO_MEMBER,
}
INTEREST_FREE_REPAYMENT_EVENT_TYPES = (INTEREST_FREE_REPAYMENT_BY_COMPANY, INTEREST_FREE_REPAYMENT_BY_MEMBER)


@dataclass(frozen=True)
class InterestFreeLoanEvent:
    """An approved, not reversed interest-free event, as the balances need it."""

    event_id: str
    event_type: str
    member_role: str
    effective_date: date
    amount: Decimal
    application_order: int

    @property
    def direction(self) -> str:
        return DIRECTION_BY_EVENT_TYPE[self.event_type]

    @property
    def signed_amount(self) -> Decimal:
        return -self.amount if self.event_type in INTEREST_FREE_REPAYMENT_EVENT_TYPES else self.amount

    def canonical_dict(self) -> dict[str, str]:
        return {
            "event_id": self.event_id,
            "event_type": self.event_type,
            "member_role": self.member_role,
            "effective_date": self.effective_date.isoformat(),
            "amount": f"{self.amount:.2f}",
        }


InterestFreeBalanceKey = tuple[str, str]  # (member_role "lender" | "yarden", direction)


def interest_free_balances_as_of(events: Sequence[InterestFreeLoanEvent], as_of_date: date) -> dict[InterestFreeBalanceKey, Decimal]:
    """Every balance after all events up to and including `as_of_date`. Raises if any repayment overdraws."""

    balances: dict[InterestFreeBalanceKey, Decimal] = {}
    for event in sorted(events, key=lambda e: (e.effective_date, e.application_order)):
        if event.effective_date > as_of_date:
            break
        key = (event.member_role, event.direction)
        balance = balances.get(key, ZERO_DOLLARS) + event.signed_amount
        if balance < ZERO_DOLLARS:
            owed = balances.get(key, ZERO_DOLLARS)
            raise MemberLoanEventRejected(
                f"A repayment of ${event.amount:,.2f} on {event.effective_date.isoformat()} is more than the "
                f"${owed:,.2f} still owed on that interest-free loan.",
                event.event_id,
            )
        balances[key] = balance
    return balances


def validate_interest_free_events(events: Sequence[InterestFreeLoanEvent]) -> None:
    """Raise `MemberLoanEventRejected` if any repayment, in date order, takes a balance below zero."""

    if events:
        interest_free_balances_as_of(events, max(e.effective_date for e in events))


@dataclass(frozen=True)
class InterestFreeLoanPreview:
    """The one balance an interest-free change moves, before and after it, on its date."""

    member_role: str
    direction: str
    balance_before: Decimal
    balance_after: Decimal


def _next_application_order(events: Sequence[InterestFreeLoanEvent]) -> int:
    return max([0] + [e.application_order for e in events]) + 1


def interest_free_preview_fingerprint(candidate_description: dict, preview: InterestFreeLoanPreview) -> str:
    """Covers only the interest-free balance: approving a change to the 1% loan never makes an
    interest-free record stale."""

    canonical = json.dumps(
        {
            "candidate": candidate_description,
            "interest_free_balance_before": f"{preview.balance_before:.2f}",
            "interest_free_balance_after": f"{preview.balance_after:.2f}",
        },
        sort_keys=True,
        separators=(",", ":"),
    )
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def preview_interest_free_event(effective_events: Sequence[InterestFreeLoanEvent], candidate: InterestFreeLoanEvent) -> InterestFreeLoanPreview:
    """The balance before and after `candidate`, applied after every effective event on its date.

    Raises `MemberLoanEventRejected` when the candidate, or a later effective
    repayment once the candidate is in, would overdraw a balance."""

    candidate = InterestFreeLoanEvent(
        event_id=candidate.event_id,
        event_type=candidate.event_type,
        member_role=candidate.member_role,
        effective_date=candidate.effective_date,
        amount=candidate.amount,
        application_order=_next_application_order(effective_events),
    )
    validate_interest_free_events(list(effective_events) + [candidate])
    key = (candidate.member_role, candidate.direction)
    before = interest_free_balances_as_of(effective_events, candidate.effective_date).get(key, ZERO_DOLLARS)
    return InterestFreeLoanPreview(candidate.member_role, candidate.direction, before, before + candidate.signed_amount)


def preview_interest_free_reversal(effective_events: Sequence[InterestFreeLoanEvent], reversed_event_id: str) -> InterestFreeLoanPreview:
    """The balance on the reversed event's date with and without it."""

    target = next((e for e in effective_events if e.event_id == reversed_event_id), None)
    if target is None:
        raise MemberLoanEventRejected("That change is not in effect.", reversed_event_id)
    remaining = [e for e in effective_events if e.event_id != reversed_event_id]
    validate_interest_free_events(remaining)
    key = (target.member_role, target.direction)
    before = interest_free_balances_as_of(effective_events, target.effective_date).get(key, ZERO_DOLLARS)
    after = interest_free_balances_as_of(remaining, target.effective_date).get(key, ZERO_DOLLARS)
    return InterestFreeLoanPreview(target.member_role, target.direction, before, after)


def non_zero_balances(balances: dict[InterestFreeBalanceKey, Decimal]) -> list[tuple[str, str, Decimal]]:
    """(member_role, direction, balance) for every balance above zero, in a stable order."""

    return sorted(
        ((member, direction, amount) for (member, direction), amount in balances.items() if amount != ZERO_DOLLARS),
        key=lambda item: (item[0], item[1]),
    )

