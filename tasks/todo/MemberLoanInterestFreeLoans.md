# Member Loan: interest-free loans both ways, and the capital-account line off every report

Branch `MemberLoanInterestFreeLoans`, cut from `main` (after PR #133).

## בקצרה (עברית)

1. **ה-10k:** זו המשיכה של ירדן מ-15 באוקטובר (סעיף 7A). היא נכנסה נכון לקרן ההלוואה. אבל האתר מציג את "חשבון ההון של אביב" כסכום מצטבר (‎-$10,000) בכל דוח חודשי, בלשונית "היום" ובכל מסמך שינוי, ולכן זה נראה כמו משיכה נפרדת שלך. אחרי התיקון החישוב נשאר כמו שהוא, אבל השורה מופיעה רק בחודש ובמסמך של הפעולה עצמה.
2. **הלוואה ללא ריבית, בשני הכיוונים:**
   - אביב או ירדן מלווה לחברה בלי ריבית, או החברה מלווה לאביב או לירדן בלי ריבית.
   - לכל אחד ארבע אפשרויות הצעה: מתן הלוואה והחזר, בכל אחד משני הכיוונים.
   - כל אחת נחתמת כמו היום (מציע ואז הצד השני). המסמך החתום הוא הסכם ההלוואה עצמו.
   - כל הלוואה ללא ריבית היא יתרה נפרדת, ולא נוגעת בהלוואה של 1%.

## Context

**The $10,000 line.** On Oct 15, Yarden's additional withdrawal of $10,000 (§7A, Change Record No. 1) was approved. It correctly raised the principal. It also debited the same amount from Aviv's capital account (`lender_capital_credited -= amount`, `member_loan_engine.py`). That running total is then printed everywhere:
- every monthly statement ("Credited to Aviv's capital account so far: -$10,000.00", `member_loan_statement_document.py:361`);
- the Today tab (`MemberLoan.vue:251`, `show-capital-credited`);
- every later Loan Change Record's figures table, where it is shown whenever it is not zero (`member_loan_signing_documents.py:178`).

So a past event looks like a separate, recurring "withdrawal of Aviv's". The owner wants it treated as an ordinary transaction: counted in the figures, but described only where it happened.

**Interest-free loans.** The owner wants Aviv and Yarden each able to propose an interest-free loan in both directions: member → company, and company → member.

## Decisions

| # | Decision |
|---|---|
| F1 | **Calculation unchanged.** `lender_capital_credited` is still computed and kept. |
| F2 | **Removed from:** the statement's Amount Owed lines (from now on; already-sent statements are stored snapshots and stay as sent), and the Today tab. |
| F3 | **Change Records** show the capital-account row only when that record changes it (a §7 contribution or a §7A withdrawal). |
| F4 | **Kept:** the event's own sentence in its month ("Aviv's capital account is debited by the same $10,000.00"), and the ledger CSV, which is a full data export. |
| I1 | **Four new proposable types,** each naming the member (`aviv` \| `yarden`): `interest_free_loan_to_company`, `interest_free_repayment_by_company`, `interest_free_loan_to_member`, `interest_free_repayment_by_member`. |
| I2 | **Four separate balances,** one per member and direction, with no interest ever. They never touch the 1% loan's buckets, interest or Amount Owed. A repayment may not exceed the balance it repays on its date. |
| I3 | **Same flow as today:** propose by signing a Loan Change Record, approve by the other member's signature, reject or cancel, reversal, the month lock, the 14-day expiry, e-mail to all three addresses, the Drive. |
| I4 | **The signed record is the loan agreement itself:** amount, 0% interest, who lends to whom, repayment terms. Signing goes through Amendment No. 1 §1 (electronic signatures). The company signs through the member who is not the lender or borrower: Aviv for a loan with Yarden, Yarden for a loan with Aviv. Since that is always the other member, every record needs exactly the two signatures it has today. |
| I5 | **Repayment terms printed on the record** (recommended; the owner may change them at review): repayable at any time without penalty, and due within 30 days after the lender's written demand. A company → member loan to Yarden is also Aviv's consent under §6.5. |
| I6 | **Where balances appear.** Today tab: an "Interest-free loans" card listing only the non-zero balances. Monthly statement: an "Interest-free loans" section, only in a month where an interest-free event happened or a balance is not zero, so nothing is dragged in when there is nothing to show. The acknowledgment page stays about the 1% loan. |
| I7 | **Storage.** The same `member_loan_events` table gets one new nullable column, `interest_free_loan_member_username`. A new pure module, `member_loan_interest_free_balances.py`, keeps the balances. The interest engine ignores these types: `effective_engine_events` passes only `EVENT_TYPES_THE_ENGINE_APPLIES`. |
| I8 | **MCP** keeps excluding `/member-loan`. No new routes: the propose, preview and signing routes take the new types. |

## Todo (agent wall-clock)

- [x] **1** (25 min): The capital-account line, F1–F4: statement, Today, Change Record rows. Tests.
- [x] **2** (40 min): `member_loan_interest_free_balances.py`:
  - balances as of a date, per member and direction;
  - a repayment's validation;
  - the preview before and after;
  - the reversal preview.
- [x] **3** (40 min): Wire into the ledger service:
  - the new types and the member field (schema, column migration step);
  - `effective_engine_events` filters to the interest engine's types;
  - the preview and fingerprint for interest-free events;
  - reversal, month lock, expiry.
- [x] **4** (35 min): The Loan Change Record content for the 4 types: parties, terms (I5), signer roles and statements (I4), the balance before and after.
- [x] **5** (30 min): The statement section (I6), the Today card, the summary and API response (`interest_free_balances`).
- [x] **6** (45 min): Frontend:
  - the propose form's 4 types with a member picker and plain help text;
  - the proposal card wording;
  - the Today card;
  - the statement panel section.
- [x] **7** (10 min): MCP stays excluded (the existing test); regression snapshot and `Golden update:` commit.
- [x] **8** (20 min): Security task.
- [x] **9** (15 min): README, Review section, push, PR.

Total is about 4.5 hours.

## Security task (contents of `.claude/security.md`)

> "Please check through all the code you just wrote and make sure it follows security best practices. make sure there are no sensitive information in the frontend and there are no vulnerabilities that can be exploited throughout all the code in this repo"

On top of that:
- **Member field:** only `aviv` or `yarden`, checked server-side.
- **Repayments:** never above the balance.
- **Signers:** the counterparty and company-signer rules enforced server-side.
- **Then** bandit, pip-audit and npm audit.

## Tests

### Unit

- **Capital-account line:**
  - the statement has no capital-account line;
  - a Change Record without a §7 or §7A event has no capital row;
  - with one, the row shows.
- **Interest-free balances:**
  - loan then repayment per member and direction;
  - partial repayments;
  - a repayment above the balance is refused;
  - a reversal restores the balance;
  - the four balances are independent of each other and of the 1% loan, whose figures are identical with or without them.
- **The interest-free Change Record:**
  - the right parties, terms and signer statements for each of the 4 types and each member.

### Integration (test Postgres)

- **Propose and countersign each type:**
  - the balances move;
  - the 1% summary is unchanged;
  - the signed copy goes to 3 addresses.
- **Refusals:**
  - a repayment above the balance gets 422;
  - an invalid member gets 422.
- **Statements:**
  - the section appears only in a month with a change or a non-zero balance.
- **Reversal and the month lock** apply to the new types.

### E2E (Playwright, chromium and Mobile Chrome)

- Yarden proposes an interest-free loan to the company and signs; Aviv signs it; the Today card shows Yarden's balance.
- The company repays part of it, by both signing; the balance drops.
- The Today tab has no capital-account row.

## Verification

1. Backend:
   ```
   pytest && python3 verify_regression.py verify
   ```
2. Frontend:
   ```
   npm test && npm run build && npx playwright test e2e/checks/member-loan.spec.ts
   ```
3. After deploy: the December statement (sent Jan 1) no longer prints the capital-account line. One real $1 interest-free loan cycle, then its reversal.

## Review

**Results.**

| Check | Result |
|---|---|
| Backend `pytest` | Full suite passes, including `tests/test_member_loan_interest_free.py` (14 tests: balances, records, the app, statements, the capital-account line) |
| `verify_regression.py verify` | Identical; OpenAPI and schema refreshed in a `Golden update:` commit (only `MemberLoan*` schemas and the new events column) |
| Frontend `vitest` | 2,010 tests pass |
| `npm run build` | Succeeds |
| E2E `member-loan.spec.ts` | Passes on chromium and Mobile Chrome, now with a signed interest-free loan and its repayment |
| bandit, pip-audit, npm audit | All clean |

**Notes.**

1. **The new column is in the hash chain only when set.** `member_loan_events.interest_free_loan_member_role` is listed in `COLUMNS_HASHED_ONLY_WHEN_SET`. A NULL value is left out of the row hash, so rows written before the column existed still verify. A value set later is hashed, so tampering is still detected.
2. **An interest-free preview's fingerprint covers only its own balance.** Approving a change to the 1% loan never makes a pending interest-free record stale. There is a test for this.
3. **The record stores the member's role, not the username.** It holds `lender` or `yarden`, so a changed username cannot point a loan at the wrong member.
4. **Statements already sent stay as sent.** They are stored snapshots, so the capital-account line is gone only from statements sent from now on.
5. **The ledger CSV keeps its capital-account column,** since it is the full data export.

**Security notes.**
- The member is a `Literal` in the request and is checked again in the business layer.
- A repayment is checked against the balance under the write lock, and again on approval and on reversal.
- The counterparty and company-signer rules come from the existing signing service.
- Nothing new reaches the frontend beyond the balances and names the members already see.
