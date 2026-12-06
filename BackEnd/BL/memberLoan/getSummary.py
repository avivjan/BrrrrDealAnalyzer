from datetime import date

from BL.memberLoan.common.member_loan_access import MemberLoanCaller
from BL.memberLoan.common.member_loan_interest_free_balances import interest_free_balances_as_of, non_zero_balances
from BL.memberLoan.common.member_loan_ledger_service import (
    interest_free_member_name,
    interest_free_parties,
    load_member_loan_ledger_snapshot,
    member_loan_position_as_of,
    member_loan_terms,
    proposals_waiting_for,
    proposals_waiting_for_other_member,
)
from BL.memberLoan.common.member_loan_outcome import MemberLoanOutcome
from BL.memberLoan.common.member_loan_views import buckets_res
from ReqRes.common.member_loan_schemas import MemberLoanInterestFreeBalanceRes, MemberLoanSummaryRes


def _interest_free_balances(snapshot, caller: MemberLoanCaller, as_of_date: date) -> list[MemberLoanInterestFreeBalanceRes]:
    balances = non_zero_balances(interest_free_balances_as_of(snapshot.effective_interest_free_events(), as_of_date))
    result = []
    for member_role, direction, balance in balances:
        lender_party, borrower_party = interest_free_parties(member_role, direction, caller.members, legal=False)
        result.append(MemberLoanInterestFreeBalanceRes(
            member_role=member_role,
            member_display_name=interest_free_member_name(member_role, caller.members),
            direction=direction,
            balance=f"{balance:.2f}",
            plain_description=f"Owed by {borrower_party} to {lender_party}",
        ))
    return result


def get_member_loan_summary(db, caller: MemberLoanCaller, as_of_date: date) -> MemberLoanOutcome:
    snapshot = load_member_loan_ledger_snapshot(db)
    position = member_loan_position_as_of(snapshot, as_of_date)
    terms = member_loan_terms()
    return MemberLoanOutcome(
        MemberLoanSummaryRes(
            as_of_date=as_of_date,
            buckets=buckets_res(position.buckets),
            loan_effective_date=terms.loan_effective_date,
            maturity_date=terms.maturity_date,
            original_principal_at_start=f"{terms.original_principal_at_start:.2f}",
            proposals_waiting_for_you=proposals_waiting_for(snapshot, caller.member.username),
            proposals_waiting_for_other_member=proposals_waiting_for_other_member(snapshot, caller.member.username),
            interest_free_balances=_interest_free_balances(snapshot, caller, as_of_date),
        ),
    )
