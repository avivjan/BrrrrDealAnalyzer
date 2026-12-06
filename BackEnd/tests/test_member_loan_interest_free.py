"""Interest-free loans both ways, and the capital-account line kept off every report
(tasks/todo/MemberLoanInterestFreeLoans.md, Tests)."""

from __future__ import annotations

import io
from datetime import date
from decimal import Decimal

import pytest
from fastapi.testclient import TestClient
from pypdf import PdfReader

from BL.memberLoan.common.member_loan_access import MemberLoanMember, MemberLoanMembers
from BL.memberLoan.common.member_loan_engine import (
    DEFAULT_MEMBER_LOAN_TERMS,
    EffectiveMemberLoanEvent,
    MemberLoanEventRejected,
    preview_member_loan_event,
)
from BL.memberLoan.common.member_loan_interest_free_balances import (
    DIRECTION_BY_EVENT_TYPE,
    DIRECTION_COMPANY_TO_MEMBER,
    DIRECTION_MEMBER_TO_COMPANY,
    InterestFreeLoanEvent,
    interest_free_balances_as_of,
    preview_interest_free_event,
    preview_interest_free_reversal,
)
from BL.memberLoan.common.member_loan_signing_documents import build_loan_change_document_content
from BL.memberLoan.common.member_loan_statement_sender import send_member_loan_statement
from DAL.crud import member_loan as member_loan_crud
from db import SessionLocal
from tests.member_loan_helpers import (
    COMPANY_EMAIL,
    LENDER_EMAIL,
    YARDEN_EMAIL,
    approve,
    configure_member_loan_environment,
    enrolled_member_client,
    member_loan_clock,  # noqa: F401  (fixture)
    member_loan_google_drive,  # noqa: F401  (fixture)
    member_loan_mailbox,  # noqa: F401  (fixture)
    propose,
    propose_reversal,
    summary,
)

D = Decimal
MEMBERS = MemberLoanMembers(
    lender=MemberLoanMember(None, "aviv", "Aviv", "lender", LENDER_EMAIL, "Aviv Jan"),
    yarden=MemberLoanMember(None, "yarden", "Yarden", "yarden", YARDEN_EMAIL, "Yarden Kelly"),
)


def _event(event_id, event_type, member_role, day, amount, order):
    return InterestFreeLoanEvent(event_id, event_type, member_role, date(2026, 12, day), D(amount), order)


# ---------------------------------------------------------------------------
# Unit: the balances
# ---------------------------------------------------------------------------


class TestInterestFreeBalances:
    def test_loans_and_repayments_per_member_and_direction(self):
        events = [
            _event("a", "interest_free_loan_to_company", "yarden", 2, "5000.00", 1),
            _event("b", "interest_free_repayment_by_company", "yarden", 10, "1500.00", 2),
            _event("c", "interest_free_loan_to_member", "lender", 5, "800.00", 3),
            _event("d", "interest_free_repayment_by_member", "lender", 20, "800.00", 4),
            _event("e", "interest_free_loan_to_company", "lender", 7, "300.00", 5),
        ]
        balances = interest_free_balances_as_of(events, date(2026, 12, 31))
        assert balances[("yarden", DIRECTION_MEMBER_TO_COMPANY)] == D("3500.00")
        assert balances[("lender", DIRECTION_COMPANY_TO_MEMBER)] == D("0.00")
        assert balances[("lender", DIRECTION_MEMBER_TO_COMPANY)] == D("300.00")
        assert interest_free_balances_as_of(events, date(2026, 12, 9))[("yarden", DIRECTION_MEMBER_TO_COMPANY)] == D("5000.00")

    def test_a_repayment_above_the_balance_is_refused(self):
        events = [_event("a", "interest_free_loan_to_company", "yarden", 2, "100.00", 1)]
        with pytest.raises(MemberLoanEventRejected, match="more than the \\$100.00 still owed"):
            preview_interest_free_event(events, _event("x", "interest_free_repayment_by_company", "yarden", 3, "100.01", 0))
        with pytest.raises(MemberLoanEventRejected):  # a repayment of another member's loan
            preview_interest_free_event(events, _event("x", "interest_free_repayment_by_company", "lender", 3, "1.00", 0))
        preview = preview_interest_free_event(events, _event("x", "interest_free_repayment_by_company", "yarden", 3, "100.00", 0))
        assert (preview.balance_before, preview.balance_after) == (D("100.00"), D("0.00"))

    def test_a_reversal_restores_the_balance_unless_a_later_repayment_needs_it(self):
        loan = _event("a", "interest_free_loan_to_member", "yarden", 2, "400.00", 1)
        preview = preview_interest_free_reversal([loan], "a")
        assert (preview.balance_before, preview.balance_after) == (D("400.00"), D("0.00"))
        repaid = _event("b", "interest_free_repayment_by_member", "yarden", 9, "100.00", 2)
        with pytest.raises(MemberLoanEventRejected):
            preview_interest_free_reversal([loan, repaid], "a")


class TestInterestFreeChangeRecord:
    def _content(self, event_type, member_role, proposer=MEMBERS.lender, amount="500.00"):
        buckets = preview_member_loan_event(
            DEFAULT_MEMBER_LOAN_TERMS, [],
            EffectiveMemberLoanEvent("x", "lender_withdrawal", date(2026, 12, 15), 0, D("1.00")),
        ).buckets_before.as_plain_dict()
        direction = DIRECTION_BY_EVENT_TYPE[event_type]
        repayment = "repayment" in event_type
        preview = {
            "effective_date": "2026-12-15", "buckets_before": buckets, "buckets_after": buckets, "allocation": None,
            "preview_fingerprint": "f" * 64, "interest_free_member_role": member_role, "interest_free_direction": direction,
            "interest_free_balance_before": "500.00" if repayment else "0.00", "interest_free_balance_after": "0.00" if repayment else "500.00",
        }
        change = {"event_type": event_type, "effective_date": "2026-12-15", "amount": amount, "interest_free_loan_member": member_role}
        return build_loan_change_document_content(change=change, preview=preview, record_number=4, proposer=proposer, members=MEMBERS,
                                                  prepared_on=date(2026, 12, 15))

    def test_a_loan_from_yarden_to_the_company_is_its_own_agreement(self):
        content = self._content("interest_free_loan_to_company", "yarden", proposer=MEMBERS.yarden)
        assert content["title"] == "Loan Change Record No. 4 – Interest-free loan from Yarden Kelly to the company"
        assert content["parties_lines"][:2] == ["Lender: Yarden Kelly", "Borrower: Big Whales AY LLC"]
        assert "signs through Aviv Jan" in content["parties_lines"][2]
        terms = " ".join(content["contract_basis_lines"])
        for needle in ("Interest: none", "repay all or part of it at any time", "within 30 days after the demand",
                       "does not change that loan's Original Principal"):
            assert needle in terms, needle
        yarden, aviv = content["signers"]
        assert yarden["role_label"] == "Lender, personally" and aviv["role_label"] == "Member, for Big Whales AY LLC"
        assert "agree to this interest-free loan of $500.00 from Yarden Kelly to Big Whales AY LLC" in aviv["statement_text"]
        assert content["figures_rows"] == [["Interest-free loan balance (Yarden Kelly to Big Whales AY LLC)", "$0.00", "$500.00"]]

    def test_a_company_loan_to_yarden_carries_the_lenders_section_6_5_consent(self):
        content = self._content("interest_free_loan_to_member", "yarden")
        assert any("Section 6.5" in line for line in content["contract_basis_lines"])
        aviv, yarden = content["signers"]
        assert aviv["role_label"] == "Member, for Big Whales AY LLC" and yarden["role_label"] == "Borrower, personally"
        assert not any("Section 6.5" in line for line in self._content("interest_free_loan_to_member", "lender")["contract_basis_lines"])

    def test_a_repayment_confirms_the_payment(self):
        content = self._content("interest_free_repayment_by_member", "lender", proposer=MEMBERS.lender)
        assert content["title"].endswith("Interest-free loan repaid by Aviv Jan to the company")
        yarden_statement = content["signers"][1]["statement_text"]
        assert "confirm that $500.00 of the interest-free loan from Big Whales AY LLC to Aviv Jan was repaid on Dec 15, 2026" in yarden_statement


# ---------------------------------------------------------------------------
# Integration
# ---------------------------------------------------------------------------


@pytest.fixture(autouse=True)
def _environment(monkeypatch, member_loan_clock, member_loan_mailbox, member_loan_google_drive):
    configure_member_loan_environment(monkeypatch)


@pytest.fixture
def aviv() -> TestClient:
    return enrolled_member_client("aviv")


@pytest.fixture
def yarden() -> TestClient:
    return enrolled_member_client("yarden")


def _interest_free(client, event_type, member, amount, effective_date="2026-12-10"):
    return propose(client, event_type=event_type, effective_date=effective_date, amount=amount, interest_free_loan_member=member)


class TestInterestFreeLoansThroughTheApp:
    def test_each_direction_moves_only_its_own_balance(self, aviv, yarden, member_loan_mailbox):
        before = summary(aviv, "2026-12-15")
        to_company = _interest_free(yarden, "interest_free_loan_to_company", "yarden", "2500.00")
        assert to_company.status_code == 201, to_company.text
        assert to_company.json()["plain_event_name"] == "Interest-free loan from Yarden to the company"
        assert to_company.json()["preview_at_proposal"]["interest_free_balance_after"] == "2500.00"
        assert approve(aviv, to_company.json()["id"]).status_code == 200
        to_aviv = _interest_free(yarden, "interest_free_loan_to_member", "lender", "700.00")
        assert approve(aviv, to_aviv.json()["id"]).status_code == 200

        after = summary(aviv, "2026-12-15")
        assert after["buckets"] == before["buckets"]  # the 1% loan never moves
        assert [(b["member_role"], b["direction"], b["balance"], b["plain_description"]) for b in after["interest_free_balances"]] == [
            ("lender", "company_to_member", "700.00", "Owed by Aviv to the company"),
            ("yarden", "member_to_company", "2500.00", "Owed by the company to Yarden"),
        ]
        signed = [m for m in member_loan_mailbox.sent if m["subject"] == "whales loan update"]
        assert len(signed) == 2 and signed[0]["recipients"] == [LENDER_EMAIL, YARDEN_EMAIL, COMPANY_EMAIL]
        assert "Interest-free loan from Yarden Kelly to the company" in signed[0]["text_body"]

    def test_repayments_partial_then_too_much(self, aviv, yarden):
        loan = _interest_free(aviv, "interest_free_loan_to_company", "lender", "1000.00", "2026-12-05")
        approve(yarden, loan.json()["id"])
        partial = _interest_free(yarden, "interest_free_repayment_by_company", "lender", "400.00", "2026-12-12")
        assert partial.status_code == 201 and approve(aviv, partial.json()["id"]).status_code == 200
        too_much = _interest_free(yarden, "interest_free_repayment_by_company", "lender", "600.01", "2026-12-13")
        assert too_much.status_code == 422 and "still owed" in too_much.json()["detail"]["message"]
        assert summary(aviv, "2026-12-15")["interest_free_balances"][0]["balance"] == "600.00"

    def test_the_member_is_required_and_only_for_interest_free_types(self, aviv, yarden):
        missing = propose(aviv, event_type="interest_free_loan_to_company", effective_date="2026-12-10", amount="10.00")
        assert missing.status_code == 422 and missing.json()["detail"]["code"] == "interest_free_member_required"
        assert propose(aviv, event_type="interest_free_loan_to_company", effective_date="2026-12-10", amount="10.00",
                       interest_free_loan_member="mallory").status_code == 422
        assert propose(aviv, event_type="lender_withdrawal", effective_date="2026-12-10", amount="10.00",
                       interest_free_loan_member="yarden").status_code == 422

    def test_a_reversal_works_the_same_way(self, aviv, yarden):
        loan = _interest_free(aviv, "interest_free_loan_to_member", "yarden", "300.00")
        approve(yarden, loan.json()["id"])
        reversal = propose_reversal(yarden, loan.json()["id"], reason="Entered by mistake")
        assert reversal.status_code == 201, reversal.text
        assert reversal.json()["reversed_event_summary"].startswith("Interest-free loan from the company to Yarden of $300.00")
        assert approve(aviv, reversal.json()["id"]).status_code == 200
        assert summary(aviv, "2026-12-15")["interest_free_balances"] == []

    def test_approving_a_1_percent_change_never_stales_an_interest_free_proposal(self, aviv, yarden):
        pending = _interest_free(aviv, "interest_free_loan_to_company", "lender", "50.00", "2026-12-15")
        withdrawal = propose(aviv, event_type="lender_withdrawal", effective_date="2026-12-02", amount="100.00")
        assert approve(yarden, withdrawal.json()["id"]).status_code == 200
        assert yarden.get(f"/member-loan/events/{pending.json()['id']}").json()["state"] == "pending"
        assert approve(yarden, pending.json()["id"]).status_code == 200


class TestStatementsAndTheCapitalAccountLine:
    def _send_december(self, monkeypatch, member_loan_clock):
        monkeypatch.setenv("MEMBER_LOAN_EMAIL_DRY_RUN", "false")
        member_loan_clock.set(2027, 1, 1, hour=12)
        with SessionLocal() as db:
            assert send_member_loan_statement(db).outcome == "sent"
            return member_loan_crud.list_member_loan_statement_sends(db, date(2026, 12, 1))[0].statement_snapshot

    def test_no_interest_free_section_when_there_is_nothing_to_show(self, aviv, yarden, monkeypatch, member_loan_clock):
        document = self._send_december(monkeypatch, member_loan_clock)
        assert document["interest_free_loan_lines"] == []

    def test_the_section_shows_the_months_changes_and_balances(self, aviv, yarden, monkeypatch, member_loan_clock):
        loan = _interest_free(yarden, "interest_free_loan_to_company", "yarden", "2500.00")
        approve(aviv, loan.json()["id"])
        document = self._send_december(monkeypatch, member_loan_clock)
        lines = document["interest_free_loan_lines"]
        assert lines[0].startswith("Dec 10 – Interest-free loan from Yarden to the company: $2,500.00")
        assert "On Dec 31: $2,500.00 owed by the company to Yarden, interest-free." in lines
        assert document["summary_rows"][-1] == ["Amount Owed on Jan 1", "$31,331.45"]  # the 1% loan is untouched
        with SessionLocal() as db:
            pdf = member_loan_crud.get_member_loan_signing_document_for_statement_month(db, date(2026, 12, 1)).unsigned_pdf
        text = "".join(page.extract_text() for page in PdfReader(io.BytesIO(bytes(pdf))).pages)
        assert "6. Interest-free loans" in text and "7. Notes" in text

    def test_a_yarden_withdrawal_no_longer_follows_every_report(self, aviv, yarden, monkeypatch, member_loan_clock):
        member_loan_clock.set(2026, 12, 2)
        increase = propose(yarden, event_type="yarden_additional_withdrawal_increase", effective_date="2026-12-01", amount="10000.00",
                           written_agreement_date="2026-12-01", written_agreement_description="10k")
        approved = approve(aviv, increase.json()["id"])
        assert approved.status_code == 200
        increase_record = aviv.get(f"/member-loan/documents/{increase.json()['signing_document_id']}").json()
        assert any("capital account" in row[0] for row in increase_record["content"]["figures_rows"])  # its own record shows it

        member_loan_clock.set(2026, 12, 20)
        later = propose(aviv, event_type="lender_withdrawal", effective_date="2026-12-15", amount="10.00")
        later_record = aviv.get(f"/member-loan/documents/{later.json()['signing_document_id']}").json()
        assert not any("capital account" in row[0] for row in later_record["content"]["figures_rows"])
        document = self._send_december(monkeypatch, member_loan_clock)
        assert not any("capital account so far" in line for line in document["amount_owed_lines"])
        assert any("capital account is debited by the same $10,000.00" in s for s in document["what_happened_sentences"])
