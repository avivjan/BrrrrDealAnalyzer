<p align="center">
  <img src="docs/readme/banner.svg" alt="BigWhales — BRRRR Deal Analyzer" width="100%">
</p>

<h1 align="center">BigWhales · BRRRR Deal Analyzer</h1>

<p align="center">
  <strong>Underwrite a rental or a flip in seconds, track it from offer to refinance, and see every dollar of cash flow before it happens.</strong>
</p>

<p align="center">
  <a href="https://github.com/avivjan/BrrrrDealAnalyzer/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/avivjan/BrrrrDealAnalyzer/actions/workflows/ci.yml/badge.svg?branch=main"></a>
  <a href="https://github.com/avivjan/BrrrrDealAnalyzer/actions/workflows/e2e-nightly.yml"><img alt="Nightly e2e" src="https://github.com/avivjan/BrrrrDealAnalyzer/actions/workflows/e2e-nightly.yml/badge.svg"></a>
  <img alt="Python 3.11" src="https://img.shields.io/badge/python-3.11-3776AB?logo=python&logoColor=white">
  <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-backend-009688?logo=fastapi&logoColor=white">
  <img alt="Vue 3" src="https://img.shields.io/badge/Vue-3.5-42b883?logo=vuedotjs&logoColor=white">
  <img alt="TypeScript" src="https://img.shields.io/badge/TypeScript-5.9-3178C6?logo=typescript&logoColor=white">
  <img alt="PostgreSQL" src="https://img.shields.io/badge/PostgreSQL-16-4169E1?logo=postgresql&logoColor=white">
  <img alt="Playwright" src="https://img.shields.io/badge/Playwright-5_projects-2EAD33?logo=playwright&logoColor=white">
</p>

<p align="center">
  <a href="https://bigwhales.netlify.app"><b>Live app</b></a> ·
  <a href="#-quick-start">Quick start</a> ·
  <a href="#-architecture">Architecture</a> ·
  <a href="#-api-reference">API</a> ·
  <a href="#-the-calculation-engine">Calc engine</a> ·
  <a href="#-testing--quality-gates">Tests</a> ·
  <a href="#-deployment--configuration">Deploy</a> ·
  <a href="#-for-ai-agents-and-new-contributors">For AI agents</a>
</p>

---

## 🐋 What is this?

**BigWhales** is the operating console of a small real-estate investing business. It is a
single web app with a FastAPI backend that does five things:

| | Module | What it does |
| --- | --- | --- |
| 🧮 | **Analyze** | Type a deal's numbers once and get the BRRRR *or* Flip verdict instantly: cash flow, DSCR, cash-on-cash, cash left in the deal, ROI, net profit, and a line-by-line **calculation breakdown** that shows the formula behind every metric. |
| 🗂️ | **My Deals** | A Kanban board of deals being underwritten (*New → Working → Brought → Keep in Mind → Dead*). Cards auto-save and re-analyze as you tweak numbers. Duplicate, delete, copy a summary for an AI, or e-mail an offer to the listing agent. |
| 🏠 | **Bought** | Deals under contract or owned, moving through an **editable pipeline** (BRRRR: Purchase → Prepare for Closing → Closed → Rehab → Rent → Prepare for Refi → Refinanced; Flip: … → Rehab → Sell → Sold) with sub-stage checklists and per-stage stats. One click exports a branded PDF report. |
| 💧 | **Liquidity** | A cash-runway timeline: starting balance, one-off transactions and recurring rules projected day by day, with a live Mercury bank balance when configured. |
| ⏱️ | **REPS** | A Real Estate Professional Status hour tracker for two users: a timer with GPS, evidence uploads to Google Cloud Storage, and an audit log appended to a Google Sheet. |

Everything is one page app, four switchable looks (Obsidian Terminal, Aurora Glass,
Neo-Brutal Fintech, Quiet Luxury) in light and dark, a ⌘K command palette, and a
mobile layout that is tested on emulated iPhone and Pixel devices every night.

## 📸 Screenshots

<table>
  <tr>
    <td width="50%"><img src="docs/ui-overhaul/screenshots/v3/final-luxury-dark-home.png" alt="Dashboard, Quiet Luxury dark"></td>
    <td width="50%"><img src="docs/ui-overhaul/screenshots/v3/final-luxury-dark-analyze.png" alt="Analyze a deal, Quiet Luxury dark"></td>
  </tr>
  <tr>
    <td align="center"><sub><b>Dashboard</b> — portfolio KPIs and every tool one click away</sub></td>
    <td align="center"><sub><b>Analyze</b> — BRRRR / Flip toggle, the analysis runs on save</sub></td>
  </tr>
  <tr>
    <td width="50%"><img src="docs/ui-overhaul/screenshots/v3/final-luxury-dark-bought-deals.png" alt="Bought deals pipeline"></td>
    <td width="50%"><img src="docs/ui-overhaul/screenshots/v3/final-luxury-dark-liquidity.png" alt="Liquidity timeline"></td>
  </tr>
  <tr>
    <td align="center"><sub><b>Bought</b> — stage rail with sub-stage checklists</sub></td>
    <td align="center"><sub><b>Liquidity</b> — projected balance, inflows and outflows</sub></td>
  </tr>
</table>

<details>
<summary><b>More looks and the mobile layout</b></summary>
<br>
<table>
  <tr>
    <td width="50%"><img src="docs/ui-overhaul/screenshots/v3/final-aurora-dark-my-deals.png" alt="My Deals board, Aurora Glass dark"></td>
    <td width="50%"><img src="docs/ui-overhaul/screenshots/v3/final-aurora-dark-reps.png" alt="REPS tracker, Aurora Glass dark"></td>
  </tr>
  <tr>
    <td align="center"><sub><b>My Deals</b> — Aurora Glass, dark</sub></td>
    <td align="center"><sub><b>REPS tracker</b> — Aurora Glass, dark</sub></td>
  </tr>
  <tr>
    <td align="center">
      <img src="docs/ui-overhaul/screenshots/v3/final-aurora-light-390-home.png" alt="Home on a 390px phone" width="32%">
      <img src="docs/ui-overhaul/screenshots/v3/final-aurora-light-390-analyze.png" alt="Analyze on a 390px phone" width="32%">
      <img src="docs/ui-overhaul/screenshots/v3/final-aurora-light-390-liquidity.png" alt="Liquidity on a 390px phone" width="32%">
    </td>
    <td align="center">
      <img src="docs/ui-overhaul/screenshots/v3/final-aurora-light-390-my-deals.png" alt="My Deals on a 390px phone" width="32%">
      <img src="docs/ui-overhaul/screenshots/v3/final-aurora-light-390-bought-deals.png" alt="Bought on a 390px phone" width="32%">
      <img src="docs/ui-overhaul/screenshots/v3/final-aurora-light-390-reps.png" alt="REPS on a 390px phone" width="32%">
    </td>
  </tr>
  <tr>
    <td align="center" colspan="2"><sub>Aurora Glass, light, at 390 px — the iPhone 14 viewport the nightly suite runs against</sub></td>
  </tr>
</table>
<p>Every route at 390 / 768 / 1024 / 1440 px is in <code>docs/ui-overhaul/screenshots/</code>.</p>
</details>

## ⚡ Quick start

You need **Python 3.11** (`runtime.txt` pins 3.11.9), **Node 22** and **Docker** (for a
local PostgreSQL). Three terminals.

**1 · Database**

```bash
# Any PostgreSQL 14+ works. A throwaway one in Docker:
docker run -d --name bigwhales-dev -p 5432:5432 \
  -e POSTGRES_USER=bigwhales -e POSTGRES_PASSWORD=bigwhales -e POSTGRES_DB=bigwhales postgres:16
```

> No Docker? `DATABASE_URL=sqlite:///./dev.db` still boots the API for a quick look, but
> production is PostgreSQL and the migrations are written for it, so use Postgres for
> anything you intend to keep.

**2 · Backend** (FastAPI on <http://127.0.0.1:8000>, interactive docs at `/docs`)

```bash
cd BackEnd
python3 -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export DATABASE_URL=postgresql://bigwhales:bigwhales@127.0.0.1:5432/bigwhales   # required — the app refuses to start without it
uvicorn main:app --reload
```

On import the app creates missing tables, runs the idempotent migrations in
`BackEnd/migrations/`, and seeds the default pipeline templates and REPS categories.
Every optional integration (Gmail, Mercury, Google Sheets / GCS) is **graceful**: leave its
variables unset and the matching feature reports "not configured" instead of failing.
`BackEnd/.env` is read automatically and is git-ignored.

**3 · Frontend** (Vite on <http://localhost:5173>, hot reload)

```bash
cd frontend
npm install
npm run dev
```

The UI talks to `VITE_API_URL`, defaulting to `http://localhost:8000`. Nothing else is
hard-coded. Open <http://localhost:5173>, go to **Analyze**, fill in a purchase price, ARV,
rent and a rate, and press **Analyze & Save**. The deal lands on **My Deals**.

<details>
<summary><b>Run the test suites</b></summary>

```bash
# Backend — needs the throwaway test Postgres (loopback, port 55432, data on tmpfs)
docker compose -f BackEnd/docker-compose.test.yml up -d --wait
cd BackEnd && pytest                       # results pinned to reference values, so a formula change fails loudly
python3 verify_regression.py verify        # bit-for-bit contract snapshot (OpenAPI, schema, calcs, 45 endpoints)

# Frontend
cd frontend
npm test                                   # Vitest unit + contract tests
npm run build                              # vue-tsc type-check + production bundle
npx playwright install                     # once
npm run e2e                                # Playwright, 5 projects, boots both servers itself
npm run verify:ui                          # every behaviour-freeze gate, one PASS/FAIL line each
```

See [Testing & quality gates](#-testing--quality-gates) for what each of these proves.
</details>

## 🏛️ Architecture

```mermaid
flowchart LR
    subgraph Client["Browser"]
        SPA["Vue 3 SPA<br/>Vite · Pinia · Tailwind · PrimeVue (unstyled) · GSAP"]
    end
    subgraph Netlify["Netlify"]
        Static["static build<br/>bigwhales.netlify.app"]
    end
    subgraph Render["Render"]
        API["FastAPI<br/>routers → BL → DAL"]
        PG[("PostgreSQL 16")]
    end
    subgraph External["Optional integrations"]
        Gmail["Gmail SMTP<br/>send offers"]
        Mercury["Mercury API<br/>bank balance"]
        Sheets["Google Sheets + GCS<br/>REPS audit log & evidence"]
    end
    Static -- serves --> SPA
    SPA -- "axios · VITE_API_URL" --> API
    API --> PG
    API -. EMAIL_PASSWORD .-> Gmail
    API -. MERCURY_API_TOKEN .-> Mercury
    API -. REPS_* / GOOGLE_APPLICATION_CREDENTIALS .-> Sheets
```

Sign-in is by passkey (see [Passkeys](#passkeys-face-id--touch-id-sign-in)), behind `AUTH_MODE`
(`off` by default, `enforce` in production). The [Member Loan](#member-loan) gates itself on a
passkey session of its two members whatever `AUTH_MODE` says. Looks, theme and motion
preferences persist per browser in `localStorage`.

### How a request flows through the backend

```mermaid
flowchart TB
    R["routers/&lt;division&gt;.py<br/><i>HTTP only: path, method, status codes, exception mapping — one-line delegation</i>"]
    B["BL/&lt;division&gt;/&lt;endpoint&gt;.py<br/><i>framework-agnostic business logic; plain types, Pydantic models, a Session</i>"]
    D["DAL/crud/&lt;division&gt;.py + DAL/data_models/&lt;division&gt;/<br/><i>SQLAlchemy queries only: no logic, no Pydantic, no commits</i>"]
    RR["ReqRes/common/*.py<br/><i>every Pydantic request/response model, defined once</i>"]
    DB[("PostgreSQL")]
    R --> B --> D --> DB
    R -.imports.-> RR
    B -.imports.-> RR
```

The same **nine divisions** repeat in every layer, so a feature is always found at the same
relative path: `analyze`, `reports`, `activeDeal`, `boughtDeal`, `email`, `liquidity`,
`pipelineTemplate`, `reps`, `health`. Routers are deliberately unprefixed and untagged so the
OpenAPI contract stays byte-identical to the pre-refactor app (it is snapshotted, see
[`verify_regression.py`](BackEnd/README.md#regression-harness)).

### Deal lifecycle

```mermaid
flowchart LR
    A["<b>Analyze</b><br/>POST /analyze/brrr | flip"] -->|"Analyze & Save<br/>POST /active-deals"| M
    subgraph M["<b>My Deals</b> (active deals board)"]
        direction LR
        N["New"] --> W["Working"] --> Br["Brought"]
        W --> K["Keep in Mind"]
        W --> Dd["Dead"]
    end
    M -->|"autosave on edit<br/>PUT /active-deals/{id}"| M
    M -->|"Move to Bought<br/>POST /bought-deals/from-active/{id}"| Bo
    subgraph Bo["<b>Bought</b> (pipeline template per deal type)"]
        direction LR
        P["Purchase"] --> PC["Prepare for<br/>Closing"] --> C["Closed"] --> Rh["Rehab"]
        Rh -->|BRRRR| Rn["Rent"] --> PR["Prepare<br/>for Refi"] --> Rf["Refinanced"]
        Rh -->|Flip| Se["Sell"] --> So["Sold"]
    end
    Bo -->|"POST /reports/{brrr,flip}-pdf"| PDF["Branded PDF"]
    M -->|"POST /send-offer"| Mail["Offer e-mail"]
```

*Move to Bought* **copies** the deal into the first stage of its pipeline; the active card
stays on the board. Stage ids are string slugs held in the editable pipeline template, and
every deal type (BRRRR / FLIP) has its own template.

## 🗺️ Repository map

```
.
├── BackEnd/                     FastAPI service (Python 3.11)
│   ├── main.py                  app + bootstrap + CORS + mount every router (~40 lines)
│   ├── db.py                    engine / SessionLocal / Base — reads DATABASE_URL (required)
│   ├── bootstrap.py             create_all → migrations → seed templates & REPS categories, at import
│   ├── migrations/              hand-rolled, idempotent schema migrations (no Alembic)
│   ├── routers/                 one file per division, one-line handlers
│   ├── BL/                      business logic; BL/analyze/ is the results engine
│   │   └── analyze/{brrrSteps,flipSteps}/   one file per calculation subject
│   ├── DAL/{data_models,crud}/  SQLAlchemy tables and query functions
│   ├── ReqRes/common/           every Pydantic model, defined once
│   ├── tests/                   pytest suite + db_isolation_guard + _regression_snapshots/
│   ├── verify_regression.py     golden-snapshot harness for the whole observable contract
│   └── docker-compose.test.yml  throwaway test Postgres on 127.0.0.1:55432
├── frontend/                    Vue 3 + Vite + TypeScript SPA (Node 22)
│   ├── src/{views,components,stores,api,utils,types,config,router}/
│   ├── src/{design,motion,assets}/          tokens, looks, GSAP layer
│   ├── e2e/                     Playwright characterization suite + network goldens
│   ├── scripts/audit/           the verify:ui gate implementations
│   └── README.md                the UI guide: tokens, primitives, motion rules, gates
├── .github/workflows/           ci.yml (PR + push) · e2e-nightly.yml (midnight Israel time)
├── .github/scripts/nightly/     the nightly HTML e-mail report package
├── docs/                        plans, decisions, quality snapshots, screenshots
├── design-system/               generated + annotated design-system reference (docs only)
├── tasks/                       working plans (tasks/todo/<Task>.md) — see .claude/CLAUDE.md
├── REPS_README.md               Google Cloud setup for the REPS tracker
└── runtime.txt                  Python version pin for Render
```

## 🔌 API reference

Every route, grouped by division. `{deal_type}` is `BRRRR` or `FLIP`. The live OpenAPI
document is at `/docs` on a running backend.

<details open>
<summary><b>Analyze & reports</b></summary>

| Method | Path | Purpose |
| --- | --- | --- |
| `POST` | `/analyze/brrr` | Validate and run the BRRRR calculation; returns metrics, messages and breakdowns |
| `POST` | `/analyze/flip` | Same for a Flip |
| `POST` | `/reports/brrr-pdf` | Branded BRRRR PDF. Query: `address`, `disposition=inline\|attachment` |
| `POST` | `/reports/flip-pdf` | Same for a Flip |
</details>

<details>
<summary><b>Active deals (My Deals board)</b></summary>

| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/active-deals` | List every active BRRRR and Flip deal |
| `POST` | `/active-deals` | Create one (body is the BRRRR or Flip create model) |
| `PUT` | `/active-deals/{id}` | Full update: **every** field is written, so defaults matter |
| `DELETE` | `/active-deals/{id}?deal_type=` | Delete |
| `POST` | `/active-deals/{id}/duplicate?deal_type=` | Clone |
</details>

<details>
<summary><b>Bought deals & pipeline templates</b></summary>

| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/bought-deals` | List |
| `POST` | `/bought-deals` | Create directly |
| `PUT` | `/bought-deals/{id}` | Full update (stage, sub-stage ticks, numbers) |
| `DELETE` | `/bought-deals/{id}?deal_type=` | Delete |
| `POST` | `/bought-deals/from-active/{id}?deal_type=` | Copy an active deal into the first pipeline stage |
| `GET` | `/pipeline-templates` | Both templates |
| `PUT` | `/pipeline-templates/{deal_type}` | Replace a template's stages |
| `GET` | `/pipeline-templates/{deal_type}/stats` | Deal counts per stage |
</details>

<details>
<summary><b>Liquidity</b></summary>

| Method | Path | Purpose |
| --- | --- | --- |
| `GET` `POST` | `/liquidity/transactions` | One-off transactions |
| `PUT` `DELETE` | `/liquidity/transactions/{id}` | |
| `GET` `POST` | `/liquidity/recurring` | Recurring rules |
| `PUT` `DELETE` | `/liquidity/recurring/{id}` | |
| `GET` `PUT` | `/liquidity/settings` | Starting balance and horizon |
| `GET` | `/liquidity/mercury-balance` | Live bank balance; `503` when no token is configured |
</details>

<details>
<summary><b>REPS tracker</b></summary>

| Method | Path | Purpose |
| --- | --- | --- |
| `POST` | `/reps/log` | Log an activity → appends a row to the user's Google Sheet |
| `GET` | `/reps/entries?user=` | Entries for a user |
| `POST` | `/reps/upload`, `/reps/upload-batch` | Evidence files → GCS |
| `GET` `POST` | `/reps/properties` | Prospects for the dropdown |
| `DELETE` | `/reps/properties/{id}` | |
| `GET` `POST` | `/reps/people` | People involved |
| `PUT` `DELETE` | `/reps/people/{id}` | |
| `GET` `POST` | `/reps/activity-categories` | Categories |
| `DELETE` | `/reps/activity-categories/{id}` | |
| `GET` | `/reps/config-status` | `{configured: bool, …}` — is Google wired up |
</details>

<details>
<summary><b>Other</b></summary>

| Method | Path | Purpose |
| --- | --- | --- |
| `POST` | `/send-offer` | E-mail an offer to a listing agent over Gmail SMTP |
| `GET` | `/helloworld` | Liveness probe; also the Playwright readiness URL |
</details>

<details>
<summary><b>Member Loan (the two members only; never an MCP tool)</b></summary>

| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/member-loan/access` | Role, and how many proposals and documents wait for the caller's signature |
| `GET` | `/member-loan/summary?as_of_date=` | Every bucket and Amount Owed on a date the device sends |
| `GET` | `/member-loan/ledger?through_date=` · `/member-loan/ledger.csv` | Every change and Interest Date, with who proposed and approved it |
| `POST` | `/member-loan/event-previews` | The before → after figures of a change, saving nothing |
| `POST` | `/member-loan/change-documents` · `/member-loan/events/{id}/reversal-documents` | Start proposing a change (or a reversal): renders its Loan Change Record to sign, saving nothing on the loan |
| `POST` | `/member-loan/documents/{id}/signing-requests` | Start signing (or, for a statement, objecting to) an existing document |
| `GET` | `/member-loan/signing-requests/{id}/pdf` | The exact PDF being signed (the signer only) |
| `POST` | `/member-loan/signing-requests/{id}/passkey-options` · `/signature` | Passkey options bound to the PDF's SHA-256, then the signature (legal name, consent, drawn signature, assertion). The other member's signature on a change approves it |
| `GET` | `/member-loan/documents[?waiting_for_me=true]` · `/documents/{id}` · `/pdf` · `/signed-pdf` | Documents with who signed, the PDF as signed, the signed copy |
| `GET` | `/member-loan/events[?state=]` · `/member-loan/events/{id}` | Proposals with their live preview and their signing document |
| `POST` | `/member-loan/events/{id}/rejection` · `/cancellation` | Reject (the other member, with a reason) or cancel (the proposer); step-up |
| `POST` | `/member-loan/events` · `/events/{id}/approval` · `/events/{id}/reversal` | 410 Gone: a change is proposed and approved by signing |
| `GET` | `/member-loan/statements/{yyyy-mm}` · `/pdf` | One month's statement, final once sent |
| `GET` | `/member-loan/audit` · `/member-loan/integrity` · `/member-loan/explanation` | Audit trail, hash-chain check, how it is calculated |
</details>

### Try it

Prices are entered **in thousands** (`purchasePrice: 200` is $200,000); rent, taxes and
insurance are in dollars; rates are percentages. The field names are the ones the UI's
`DealInputsForm` emits, camelCase aliases included.

```bash
curl -s http://127.0.0.1:8000/analyze/brrr -H 'content-type: application/json' -d '{
  "purchasePrice": 200, "rehabCost": 50, "rehabContingency": 10, "closingCostsBuy": 5,
  "down_payment": 20, "hmlPoints": 2, "HMLInterestRate": 11, "use_HM_for_rehab": true,
  "arv_in_thousands": 320, "daysUntilRefi": 180, "closingCostsRefi": 6, "refiPoints": 1.5,
  "cashReserve": 0, "loanTermYears": 30, "ltv_as_precent": 75, "interestRate": 6.5,
  "rent": 2600, "vacancyPercent": 5, "property_managment_fee_precentages_from_rent": 8,
  "maintenancePercent": 5, "capexPercent": 5,
  "annual_property_taxes": 3600, "annual_insurance": 1200, "montly_hoa": 0
}'
```

```jsonc
{
  "cash_flow": 85.04, "dscr": 1.36, "cash_out": -48125.0, "cash_out_routi": 15400.0,
  "cash_on_cash": 2.12, "roi": 68.35, "equity": 80000.0, "net_profit": 31875.0,
  "total_cash_needed_for_deal": 63525.0, "total_cash_needed_for_deal_with_buffer": 76637.5,
  "messages": null,
  "breakdowns": {                       // one list of CalcStep per metric; the PDF renders these
    "cash_flow": [
      { "label": "Monthly Operating Expenses", "value": 998.0,
        "unit": "money",
        "formula": "Vacancy 5% of rent ($130) + Management 8% of rent ($208) + Maintenance 5% of rent ($130) + CapEx 5% of rent ($130) + Taxes ÷ 12 ($300) + Insurance ÷ 12 ($100) + HOA ($0) = $998",
        "terms": [ { "label": "Vacancy 5% of rent", "value": 130, "sign": "+" }, "..." ] },
      { "label": "Monthly Mortgage Payment", "value": 1516.96,
        "unit": "money",
        "formula": "Refi Loan ($240,000) amortized at 6.5%/yr over 30 years = $1,516.96" },
      { "label": "Net Operating Income (NOI)", "value": 1602.0,
        "unit": "money", "formula": "Rent ($2,600) − Operating Expenses ($998) = $1,602",
        "terms": [ { "label": "Rent", "value": 2600, "sign": "+" }, { "label": "Operating Expenses", "value": 998, "sign": "-" } ] },
      { "label": "Monthly Cash Flow", "value": 85.04,
        "unit": "money", "formula": "NOI ($1,602) − Mortgage ($1,516.96) = $85.04",
        "terms": [ { "label": "NOI", "value": 1602, "sign": "+" }, { "label": "Mortgage", "value": 1516.96, "sign": "-" } ] }
    ],
    "dscr": [ /* … */ ], "cash_out": [ /* … */ ], "roi": [ /* … */ ]
  }
}
```

(Values rounded here; the API returns full-precision floats. A negative `cash_out` means
cash is left in the deal after the refinance.)

<details open>
<summary><b>Compact deal views (both boards)</b></summary>

| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/deals` | Compact rows across the My Deals and Bought Deals boards, no breakdowns. Query: `board=all\|active\|bought`, `deal_type`, `stage`, `q` (words in address, notes, task, niche, contact), `limit` |
| `GET` | `/deals/search` | Same rows, `q` required |
| `GET` | `/deals/portfolio` | Counts by board/type/stage, totals over bought deals, top deals by equity, cash flow and cash-on-cash |
| `GET` | `/deals/{deal_id}` | One deal in full (inputs, metrics, breakdowns, comps), whichever board it is on |
</details>

### MCP server (Claude connector)

Every route above is also an **MCP tool**, so Claude can use the site directly: analyze
and save deals, move them across the boards, render the PDF reports, manage the liquidity
timeline and pipeline templates, log REPS hours, send offers. `BackEnd/mcp_server.py`
builds the tool list from the app's own OpenAPI document and executes each call against the
app in-process, so nothing is duplicated and a new endpoint becomes a tool automatically —
give it a line in `DESCRIPTIONS` there, or `tests/test_mcp.py` fails.

For deal questions a chat should start with the compact tools (`portfolio_summary`,
`list_deals`, `search_deals`) and use `get_deal` for one deal's breakdown; the full board
dumps (`get_active_deals`, `get_bought_deals`) are megabytes. Tests keep this true:
`tests/test_mcp.py` checks that a table of user phrases ("best deal", "properties we
bought", "log hours", ...) each match a tool's name or description, that the compact
tools stay under a size budget with 70 deals seeded, and that every tool carries the
right read-only / destructive annotation. The nightly's **MCP connector probe** job asks
Claude the real question through the API with the connector attached and fails unless a
compact tool was used and the answer quotes the money left in a bought deal correctly
(needs the `ANTHROPIC_API_KEY` and `MCP_PROBE_URL` secrets; it skips without them).

Every output is explained, not just every input: each result field carries a description
with its unit and sign convention (for example `cash_out` negative = money still left in
the deal; `cash_out_routi` = the cash wire received at the refinance closing table;
`cash_to_close_buy` = the wire to the title company on purchase day; `stolen_money` =
construction budget minus actual rehab; the `*_conservative` twins are the same figures at
the lowest ARV), every JSON tool publishes an output schema built from those descriptions
and returns structured content that validates against it, and the server instructions carry
a glossary (including which BRRRR inputs are "None = formula" and which legacy lumps are
deprecated). The compact rows add `cash_left_in_deal`, `cash_wire_at_refi`,
`cash_wire_at_refi_conservative`, `cash_to_close_buy` and `stolen_money` so the common
questions need no sign reading at all. A test fails on any undocumented output field.

The transport is stateless Streamable HTTP, served by the same `uvicorn` process at
`/mcp/<MCP_PATH_SECRET>`. Set `MCP_PATH_SECRET` (32+ random characters) on the Render
service; in production the app refuses to start without it, and in development the endpoint
is served unprotected at `/mcp`. The path secret never appears in the uvicorn access log. The
API's own gate (`APP_KEY_MODE`) is honoured by tool calls automatically. Keep the URL private;
the full authentication roadmap is in `SECURITY_PLAN.md`.

- **claude.ai**: Settings → Connectors → *Add custom connector* → URL
  `https://brrrrdealanalyzer.onrender.com/mcp/<MCP_PATH_SECRET>`, no OAuth.
- **Claude Code**: `claude mcp add --transport http brrrr https://brrrrdealanalyzer.onrender.com/mcp/<MCP_PATH_SECRET>`
- **Locally**: start the backend and point a client at `http://127.0.0.1:8000/mcp`.

**OAuth mode** (`MCP_AUTH_MODE=oauth`, `SECURITY_PLAN.md` §3.6) replaces the path secret with
OAuth 2.1 + PKCE, served by the MCP SDK on the same host (`/.well-known/oauth-authorization-server`,
`/authorize`, `/token`, `/register`, `/revoke`). Add the connector with the plain
`https://brrrrdealanalyzer.onrender.com/mcp` URL and choose OAuth: the browser lands on the
site's `/connect` page, a signed-in owner approves, and the connector becomes a device of its
own (`manage.py list-devices` shows it as `mcp`; `revoke-device` ends all its tokens). Every
tool call then runs as that owner, through the same session gate as the browser. Set
`MCP_ISSUER_URL` if the API is served from another host.

## 🧮 The calculation engine

`BackEnd/BL/analyze/` is the core of the product, split in two so the math stays clean and the
explanation cannot drift from it:

* **The engine.** `compute_brrr_with_intermediates(payload)` / `compute_flip_with_intermediates(payload)` run the calculation and return a
  frozen `BrrrResultsWithIntermediates` / `FlipResultsWithIntermediates` record (`brrr_results_with_intermediates.py`, `flip_results_with_intermediates.py`) holding every number the
  calculation produces: dollar basis, intermediates and headline metrics, as unrounded `Decimal`s.
  The orchestrator reads top-to-bottom as the calculation itself; each line calls one pure step
  from `brrrSteps/` / `flipSteps/`, and the shared primitives live in `common/deal_math.py`. No
  strings, no formatting, nothing about the PDF.
* **The explanation.** `explain/brrr.py` / `explain/flip.py` read the finished record and build the
  `breakdowns` the PDF renders and the API and MCP pass through. Every value comes from the record;
  every equation a step narrates is first checked against it (`check`, or the fold inside
  `add_sum`), so a change to the math that is not mirrored in the text raises
  `CalcExplainMismatch` instead of printing a stale formula. `tests/test_explain.py` also fails if a
  record field is added and never explained.
* **`analyze_*`** (validate, then calculate; what the route calls) and **`calculate_*_results`**
  (calculation plus explanation, no validation; used when a saved deal is re-read and by the PDF
  reports) sit on top. Both accept the request model **or** an ORM row.

The BRRRR steps follow the deal's lifecycle — **Buy → Rehab → Rent/Holding → Refinance** — and
the engine has two modes with no switch: with the defaults untouched it is a quick estimator;
with the real closing date and settlement lines typed in, **Cash to Close (Buy)** and the
**Cash-Out Wire** reconcile to the settlement statements, and **Cash Needed** (=
total cash invested + rehab cushion + the cash brought to the refi table and the reserves the wire cannot
fund at the lowest ARV, to the cent, no floor and no clamping) is the single out-of-pocket figure, planned on
the stress test. The monthly items (HOA, insurance, utilities, rent, hard-money interest) are paid on real
1sts, never prorated; the contract and buy closing dates are mandatory.
A field left `null` where the schema says "None = formula" takes its formula default and the
result reports the value used as `*_effective`.

| # | BRRRR step (`brrrSteps/`) | Produces | | # | Flip step (`flipSteps/`) | Produces |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `dollar_basis` | dollar basis, rehab with contingency, construction budget, lowest ARV | | 1 | `dollar_basis` | dollar basis, rehab with contingency |
| 2 | `purchase_loan` | purchase loan, down payment, hard-money principal (purchase loan + budget) | | 2 | `hml_costs` | HML amount, points, interest over the hold |
| 3 | `timeline` | refi / tenant dates, the prepaid · monthly · accrued interest day split | | 3 | `holding_costs` | monthly operating, `total_holding_costs` |
| 4 | `hml_and_holding_costs` | points, per diem, interest and its split, holding, utilities, pre-refi rent | | 4 | `selling_costs` | agent fees, selling closing costs |
| 5 | `closing_costs_buy` | the buy settlement lines, seller tax credit, **`cash_to_close_buy`**, **`total_hard_money_cost`** | | 5 | `total_cash_needed` | `total_cash_needed(_with_buffer)` and the buffer components |
| 6 | `rehab_draw` | **`stolen_money`** (budget − rehab), rehab out of pocket | | 6 | `cost_basis` | cash invested, cost basis, gross profit |
| 7 | `operating_expenses` | monthly operating expenses and their components | | 7 | `net_profit` | capital-gains tax, **`net_profit`** |
| 8 | `refi_terms` | refi loan, the refi settlement lines, prepaid interest, reserves — at ARV and at the lowest ARV | | 8 | `roi` | **`roi`**, `annualized_roi` |
| 9 | `cash_out` | HML payoff, total cash invested, **`cash_out_routi`** (+ conservative), **`cash_out`** | | | | |
| 10 | `mortgage_payment` | monthly DSCR-loan payment | | | | |
| 11 | `cash_flow` | NOI, **`cash_flow`** | | | | |
| 12 | `dscr` | PITIA, **`dscr`** | | | | |
| 13 | `cash_on_cash` | **`cash_on_cash`** | | | | |
| 14 | `equity_and_net_profit` | `equity` (with the recoverable reserves), `net_profit` | | | | |
| 15 | `roi` | **`roi`** | | | | |
| 16 | `total_cash_needed` | **`total_cash_needed_for_deal`** (planned on the lowest ARV) | | | | |

The explanation carries the reconcile identities as guarded sum steps: the buy settlement
(sources = uses), the three interest slices (prepaid + monthly + accrued = total), the refi
settlement (loan = payoff + costs + prepaid + reserves + wire) and the cash identity
(cash out = wire − invested). `tests/test_brrr_lifecycle.py` asserts them on every scenario
and pins the legacy parity: with every lifecycle input neutralised (`legacy_brrrr_payload`)
the engine reproduces the pre-lifecycle figures to the last digit.

Each breakdown step carries a `unit` (`money`, `pct` or `ratio`), the `formula` with the numbers
filled in, an optional `note`, and, on sum-type steps, the `terms` that add up to its value, which
the PDF stacks one operand per line. A term that is itself a step names it in `step_label` (derived from the identity of the `Decimal`
object the explain layer passed, so the narratives need no edit), which the website's calculation popup
follows to drill a total down to its inputs. Sum-type totals in `deal_math.py` are flat left-to-right sums
in the order the explanation lists the terms; that is what lets the guard use exact equality on
unrounded Decimals. Sentinel values `-1` and `-2` render as `∞` and `-∞`.
`tests/test_analyze.py` pins the reference results, so a formula change fails loudly.

**To add a metric or an intermediate:** compute it in the engine and add a field to the record;
`tests/test_explain.py` then tells you it is unexplained; add its step in `explain/` (an `add_sum`
with the terms in the engine's order, or an `add` with a `check`); add it to `*_SECTIONS` if it is a
headline metric, and the PDF summary and sections follow.

## 🎨 Frontend

Vue 3.5 · Vite 7 · TypeScript 5.9 · Pinia 3 · Vue Router 4 · Tailwind 3.4 · PrimeVue 4
(**unstyled**, one global pass-through preset) · GSAP 3.15 · vue-draggable-plus · axios.
Support floor: iOS/Safari 15.4+ and Chrome 108+.

| Route | View | What's there |
| --- | --- | --- |
| `/` | `LandingPage.vue` | Dashboard: doors, value, debt, equity; tool tiles; professional resources |
| `/analyze` | `AnalyzeDeal.vue` | BRRRR / Flip form with a live summary rail |
| `/my-deals` | `MyDeals.vue` | Five stage columns, drag-and-drop, card modal with autosave |
| `/bought-deals` | `BoughtDeals.vue` | Stage-rail board, sub-stage checklists, template editor, PDF |
| `/liquidity` | `LiquidityTimeline.vue` | Balance line, transactions, recurring rules, settings |
| `/reps` | `RepsTracker.vue` | Timer, entries, people, prospects, evidence upload |

| Folder (`frontend/src/`) | Holds |
| --- | --- |
| `api/` | the one axios client (`VITE_API_URL`) and every call |
| `stores/` | six Pinia stores: deals, bought deals, pipeline templates, liquidity, REPS, connection |
| `utils/` | `dealUtils.ts` (empty form, defaults, validation, clipboard summary), `liquidityEngine.ts` (pure timeline math), `money.ts` |
| `types/`, `config/` | request/response types; bought-deal stage definitions and `canAdvance` |
| `components/` | feature components; `ui/` 25 globally registered `Ui*` primitives; `shell/` sidebar, topbar, mobile nav, ⌘K, settings; `board/`, `liquidity/`, `reps/` |
| `design/` | `tokens` runtime, `looks.ts`, `theme.ts`, `cn.ts`, `primevue-pt.ts` |
| `motion/` | GSAP presets (`page`, `modal`, `hero`, …) and directives (`v-reveal`, `v-press`, `v-tilt`, `v-count-up`, …) |
| `assets/` | `tokens.css` (single source of truth) and the four generated `looks/*.css` |

The three places a user types deal numbers (Analyze, the My Deals modal, the Bought modal)
render the **same** `DealInputsForm.vue`, which mutates the deal object in place so the
modals' deep watchers drive autosave and re-analysis.
[`frontend/README.md`](frontend/README.md) is the full guide: design tokens, primitives,
looks, the motion rules a change must not break, and the gate set.

## ✅ Testing & quality gates

| Layer | Command | What it proves |
| --- | --- | --- |
| Backend unit + API | `cd BackEnd && pytest` | `/analyze/*` results pinned to reference values, deal CRUD, duplicate/delete, move-to-bought, autosave, PDF reports, the DB isolation guard itself |
| MCP server | part of `cd BackEnd && pytest` (`tests/test_mcp*.py`, discovered like any other file) | All 45 tools exist with valid schemas, every feature area works through its tool, and a real `uvicorn` with a path secret answers the official MCP client over Streamable HTTP |
| Backend contract | `python3 verify_regression.py verify` | OpenAPI, every ORM column, every Pydantic model, every metric across ~40 payloads and a scripted pass through all 45 endpoints — bit-for-bit against `tests/_regression_snapshots/` |
| Frontend unit | `cd frontend && npm test` | Vitest: component contracts, stores, engines, the e2e **hook inventory** |
| Frontend build | `npm run build` | `vue-tsc` type-check + Vite production bundle (what Netlify runs) |
| End-to-end | `npm run e2e` | Playwright: 17 flow specs replay every user journey and assert its **exact HTTP contract** against committed goldens; 8 check specs cover axe, CLS, modal scroll, theme, no live tweens |
| The whole gate set | `npm run verify:ui` (`--fast` skips the browser, `--phase` adds the backend proofs) | G1 nothing outside `frontend/` moved · G2 behavioural dirs byte-identical · G-HOVER touch fallbacks · **G8 no absolute filesystem path in any tracked file** · G6 test + build · G5/G7 Playwright · GOLDEN-POLICY goldens only change in `Golden update:` commits |

**Database safety.** The backend suites never touch `DATABASE_URL`. `tests/conftest.py`
overwrites it with `TEST_DATABASE_URL` (default: the compose container on
`127.0.0.1:55432`) *before* any application module is imported, stubs out `load_dotenv`,
and then verifies at import, at session start and before every test that the engine is
PostgreSQL, on a loopback host, on a database whose name ends in `_test`, with no hosted
provider marker in the URL. Otherwise the run aborts with a `TEST DATABASE SAFETY ABORT`
banner. This matters because a Render pre-deploy command runs with the production URL in
its environment.

**Playwright** boots both servers itself: the real FastAPI app on `:8011` against the
throwaway Postgres with every credential scrubbed, and a production build on `:5173`. Five
projects: `chromium`, `webkit`, `Mobile Safari` (iPhone 14), `Mobile Chrome` (Pixel 7), all
with reduced motion, plus `chromium-motion` for the `@motion` specs.

### CI and the nightly

- **`ci.yml`** runs on every pull request and every push to `main`: **Security checks** (`pip-audit` on the pinned requirements, Bandit, `npm audit` on production dependencies, Gitleaks), **Backend tests**
  (pytest on a `postgres:16` service, a migration smoke that boots the app twice against a
  fresh database, the nightly package's unit tests; pytest discovers every
  `tests/test_*.py`, the MCP server files included, so a new test file needs no workflow
  edit) and **Frontend tests + build**. Make those two checks required under
  *Settings → Branches → main* to block red merges.
- **`e2e-nightly.yml`** runs at midnight Israel time (crons at 21:07 and 22:07 UTC; a gate
  job keeps the one that is midnight for Israel's current UTC offset, so summer and winter
  time both work) and on demand: the CI jobs, the full Playwright matrix and the MCP
  connector probe (see the MCP section above). GitHub often starts scheduled runs an hour
  or two late, so the mail can land well after midnight; the gate keys on which cron fired,
  not on the clock, so a late start still runs.
  When every job has finished, a styled HTML report is e-mailed over Gmail SMTP, pass or
  fail. It needs the repository secrets `NIGHTLY_MAIL_USERNAME` and `NIGHTLY_MAIL_PASSWORD`
  (a Gmail app password). The report explains every skipped test against
  `.github/nightly/known_skips.json`, flags anomalies, breaks each suite down and draws
  trend charts from `history.jsonl` on the orphan branch `nightly-history`.

<p align="center">
  <img src="docs/nightly/preview-pass.png" alt="Nightly report e-mail, passing" width="49%">
  <img src="docs/nightly/preview-fail.png" alt="Nightly report e-mail, failing" width="49%">
</p>

<details>
<summary>Preview the nightly e-mail locally without sending</summary>

```bash
python3 .github/scripts/nightly/make_preview_fixtures.py          # writes .github/scripts/nightly/out/{pass,fail}
python3 .github/scripts/nightly_e2e_email.py \
  --playwright .github/scripts/nightly/out/fail/report.json \
  --history .github/scripts/nightly/out/fail/history.jsonl \
  --write-html nightly-preview.html --no-send
python3 -m unittest discover -s .github/scripts/nightly/tests -t .github/scripts
```

A Playwright spec that skips on some projects must add or bump its reason in
`known_skips.json` in the same PR, or the next nightly flags it.
</details>

## 🚀 Deployment & configuration

| Piece | Where | How |
| --- | --- | --- |
| Frontend | **Netlify** → <https://bigwhales.netlify.app> | Build `npm run build` in `frontend/`; set `VITE_API_URL` to the backend URL. The router uses history mode; the SPA redirect (`/* → /index.html 200`) and the security headers (HSTS, nosniff, a report-only CSP) ship from `frontend/public/_redirects` and `frontend/public/_headers`. There is no `netlify.toml` in the repo. |
| Backend | **Render** web service | Python from `runtime.txt`, `pip install -r BackEnd/requirements.txt`, a `uvicorn main:app` start command from `BackEnd/`. Set **Pre-Deploy Command** to `cd BackEnd && pytest` to gate a deploy on the suite (that is why `pytest` and `httpx` are in `requirements.txt`, and why `pytest.ini` disables the cache for the read-only filesystem). No `render.yaml` in the repo. |
| Database | Render PostgreSQL | `DATABASE_URL`; schema is created and migrated at boot |

Neither test suite runs inside a Netlify build. A new frontend origin must be added to the
CORS allow-list in `BackEnd/main.py`.

### Passkeys (Face ID / Touch ID sign-in)

`SECURITY_PLAN.md` §3.2. Off by default (`AUTH_MODE=off`): nothing changes until it is turned on.

1. Enrol the two owners from the Render shell (or locally):
   `python manage.py enroll aviv --reps-user Aviv2026 --display-name "Aviv"` prints a one-time
   link (15 minutes). Open it on the device to enrol; the browser creates a passkey (synced by
   iCloud Keychain across that person's Apple devices) and signs in.
2. Set `AUTH_MODE=shadow` for a day or two and watch the logs for "auth shadow: would reject".
3. Set `AUTH_MODE=enforce`. Every data route now needs the session cookies; the SPA shows
   `/login` (passkey) when it has none, refreshes an expired session silently, and the claude.ai
   connector keeps working through its own trusted device (`mcp-connector`).
4. Same-origin cookies: set `VITE_API_URL=/api` in Netlify so the browser calls
   `bigwhales.netlify.app/api/...` (rewritten to Render by `frontend/public/_redirects`);
   Safari drops cross-site cookies otherwise. In development `vite` proxies `/api` the same way.

Other commands: `manage.py list-devices`, `approve-device <id>`, `revoke-device <id>`,
`revoke-sessions [--user <name>]`. A signed-in owner can also issue an enrollment link for their
other devices from the app (`POST /auth/enrollment-tokens`, after a fresh passkey prompt).

**Devices & passkeys** (`/settings/devices`, linked from the strip above every page while a
session exists): every browser and Claude connector on the account with approve / revoke /
rename, the owner's sessions (end one, end all others) and passkeys (add one on another device,
remove one — never the last). With `DEVICE_POLICY=enforce` a new browser signs in but waits on
`/pending` until a trusted device approves it here. Approving, revoking, removing a passkey and
sending an offer ask for a fresh passkey prompt (`AUTH_REAUTH_SECONDS`, default 600) when
`AUTH_MODE=enforce`; the SPA answers the API's `reauth_required` with one prompt and retries.
The SPA's Content-Security-Policy (`frontend/public/_headers`) is enforcing;
`e2e/checks/csp.spec.ts` replays it on every route.

### Environment variables

| Variable | Used by | Notes |
| --- | --- | --- |
| `DATABASE_URL` | `BackEnd/db.py` | **Required.** `postgresql://…` in production; TLS (`sslmode=require`) is added automatically in production unless the URL sets `sslmode` itself |
| `VITE_API_URL` | `frontend/src/api/index.ts` | Build-time. Defaults to `http://localhost:8000` |
| `EMAIL_PASSWORD` | `/send-offer` | Gmail app password for the sending account; unset → `{success: false}` |
| `MERCURY_API_TOKEN`, `MERCURY_API_TOKEN_<LABEL>` | `/liquidity/mercury-balance` | One per workspace; the suffix is the label |
| `MERCURY_TRANSFER_API_TOKEN_<LABEL>` | Deposit and Steal on the Construction Accounts page | Write-capable, separate from the read token, IP-allow-listed; only `BL/liquidity/common/mercury_transfers.py` reads it (`SECURITY_PLAN.md` §3.3.1) |
| `REPS_SHEET_ID_AVIV`, `REPS_SHEET_ID_YARDEN` | REPS | One Google Sheet per user |
| `REPS_GCS_BUCKET`, `REPS_GCS_BASE_PREFIX` | REPS | Evidence bucket and prefix (default `evidence/2026`) |
| `REPS_SHEET_TAB` | REPS | Default `Log` |
| `REPS_LINK_STYLE` | REPS | `public` (default) · `auth` · `signed` |
| `GOOGLE_APPLICATION_CREDENTIALS` | REPS | Path to the service-account JSON |
| `MCP_PATH_SECRET` | `BackEnd/mcp_server.py` | Secret path segment of the MCP endpoint (`/mcp/<secret>`); **required in production** (the app refuses to start without it on Render), unset → unprotected `/mcp` in development with a startup warning |
| `APP_ENV` | `BackEnd/main.py` | `production` or `development`. Defaults to `production` on Render (`RENDER=true`), `development` elsewhere. Production serves no `/docs`, `/redoc` or `/openapi.json` |
| `APP_KEY_MODE`, `APP_KEY` | `BackEnd/BL/auth/common/app_key.py` | Phase 0 shared-key gate on every route except `/helloworld`: `off` (default), `shadow` (log only), `enforce` (401 without the `X-App-Key` header). The browser asks for the key once and keeps it in `localStorage`. Replaced by passkeys in Phase 2 of `SECURITY_PLAN.md` |
| `REPS_OBJECT_ACL_PUBLIC` | REPS | Default `true`: with `REPS_LINK_STYLE=public`, also flip each object's legacy ACL. Set `false` once the bucket grants `allUsers` read at the bucket level |
| `MCP_SCOPES` | `BackEnd/mcp_server.py` | Comma-separated tool names the connector may see and call; `*` (default) = all 45 |
| `AUTH_MODE` | `BackEnd/BL/auth/common/session_dependency.py` | Passkey sessions on every route except `/helloworld` and `/auth/*`: `off` (default), `shadow` (log only), `enforce` (401 without a session). See *Passkeys* below |
| `AUTH_RP_ID`, `AUTH_ORIGINS`, `AUTH_COOKIE_SECURE`, `AUTH_ACCESS_MINUTES`, `AUTH_REFRESH_DAYS`, `AUTH_ENROLL_MINUTES`, `AUTH_REAUTH_SECONDS` | `BackEnd/BL/auth/common/settings.py` | WebAuthn relying-party id and origins (defaults: `bigwhales.netlify.app` in production, `localhost` in development), cookie flags and lifetimes |
| `MCP_AUTH_MODE`, `MCP_ISSUER_URL`, `AUTH_MCP_ACCESS_MINUTES` | `BackEnd/BL/auth/oauth.py` | `path` (default: the secret URL above) or `oauth` (OAuth 2.1 + PKCE; the connector is approved on `/connect` and holds a revocable device session). Issuer defaults to the Render host; access tokens last 60 minutes and refresh silently |
| `DEVICE_POLICY` | `BackEnd/BL/auth/device.py` | `off` (default: every browser is trusted on first sign-in), `log`, `enforce` (a new browser waits for approval from a trusted one) |
| `SEND_OFFER_PER_HOUR` | `/send-offer` | Offers per hour per caller before a 429 (default 30) |
| `ANTHROPIC_API_KEY` | `/arv-estimate` | Claude API key for the *Estimate ARV with Claude* popup (backend only, redacted from logs); unset → 503 "not configured" |
| `ARV_ESTIMATE_PER_HOUR`, `ARV_ESTIMATE_MODEL` | `/arv-estimate` | Estimates per hour per caller before a 429 (default 20; each spends API credit and runs web searches); model override (default `claude-opus-5-5`) |
| `MERCURY_CACHE_SECONDS` | `/liquidity/mercury-balance` | How long a fetched balance summary is reused (default 60; 0 disables) |
| `MAX_BODY_BYTES` | `BackEnd/BL/common/body_limit.py` | Request-body ceiling (default 30 MB); larger bodies get a 413 before they are read |
| `MEMBER_LOAN_LENDER_USERNAME`, `MEMBER_LOAN_YARDEN_USERNAME`, `MEMBER_LOAN_ALLOWED_USERNAMES` | `BackEnd/BL/memberLoan/common/member_loan_settings.py` | The two members' passkey usernames; the allow-list must name exactly those two, otherwise every `/member-loan` route answers 503 |
| `MEMBER_LOAN_LENDER_EMAIL`, `MEMBER_LOAN_YARDEN_EMAIL` | Member Loan | Where each member's e-mail goes (never sent to the frontend) |
| `MEMBER_LOAN_COMPANY_EMAIL` | Member Loan | The Borrower's notice address (`bigwhalesllc@gmail.com`); every signed copy goes to it too. Unset, the signed-copy e-mail fails and is retried |
| `MEMBER_LOAN_LENDER_LEGAL_NAME`, `MEMBER_LOAN_YARDEN_LEGAL_NAME` | Member Loan | The full legal names typed to sign (default `Aviv Jan`, `Yarden Kelly`) |
| `MEMBER_LOAN_DRIVE_UPLOAD_URL`, `MEMBER_LOAN_DRIVE_UPLOAD_SECRET` | `BackEnd/BL/memberLoan/common/member_loan_google_drive.py` | The Apps Script web app that saves signed copies to the Drive folder `RealEstate/Docs/loan agreements`, and the secret that signs each upload (see [Member Loan](#member-loan)) |
| `INSPECTION_PHOTOS_DRIVE_UPLOAD_URL`, `INSPECTION_PHOTOS_DRIVE_UPLOAD_SECRET` | `BackEnd/BL/inspection/common/inspection_photo_google_drive.py` | The Apps Script web app that keeps inspection photos and finished reports in the Drive folder `inspections` (one sub-folder per inspection), and the secret that signs each request (see [Property inspections](#property-inspections)). Unset, photo uploads answer 503 and stay queued on the device |
| `INSPECTION_REPORT_EMAIL`, `INSPECTION_REPORT_SENDER`, `INSPECTION_APP_ORIGIN`, `INSPECTION_REPORT_RETRY_SCHEDULE` | `BackEnd/BL/inspection/common/inspection_report.py` | Where each finished inspection's PDF report is e-mailed and from which Gmail account (both default `bigwhalesllc@gmail.com`; the app password is `EMAIL_PASSWORD`), the site address for its links (default `AUTH_APP_ORIGIN`), and `off` to stop retrying failed deliveries |
| `REHAB_SUMMARY_EMAIL`, `REHAB_SUMMARY_SENDER`, `REHAB_SUMMARY_RETRY_SCHEDULE` | `BackEnd/BL/liquidity/constructionAccount/rehab_summary_*.py` | Where each rehab summary is e-mailed (the owner's address; unset, the e-mail fails and is retried) and from which Gmail account (default the company Gmail; its app password is `EMAIL_PASSWORD`), and `off` to stop retrying failed deliveries |
| `DEAL_DRIVE_FOLDERS_UPLOAD_URL`, `DEAL_DRIVE_FOLDERS_UPLOAD_SECRET` | `BackEnd/BL/common/deal_drive_folder.py` | The Apps Script that saves into each Bought deal's own Drive folder (the rehab summary in `Rehab`, HTML to Drive) |
| `MEMBER_LOAN_SENDER_ADDRESS` | Member Loan | Sending Gmail account (default `bigwhalesllc@gmail.com`); its app password is `EMAIL_PASSWORD` |
| `MEMBER_LOAN_EMAIL_DRY_RUN` | Member Loan | `true` (default): the monthly statement is not sent. Set `false` to send it on the 1st |
| `MEMBER_LOAN_STATEMENT_SCHEDULE` | Member Loan | `on` (default): production sends the monthly statement itself; `off` stops that |
| `MEMBER_LOAN_APP_ORIGIN`, `MEMBER_LOAN_WRITES_PER_HOUR`, `MEMBER_LOAN_DRY_RUN_DIRECTORY` | Member Loan | Link base in e-mails (default `AUTH_APP_ORIGIN`), write rate limit per member (30), dry-run output folder |
| `TEST_DATABASE_URL` | tests only | Defaults to the compose container |
| `NIGHTLY_MAIL_USERNAME`, `NIGHTLY_MAIL_PASSWORD` | GitHub Actions secrets | Nightly e-mail |
| `ANTHROPIC_API_KEY`, `MCP_PROBE_URL` | GitHub Actions secrets | Nightly MCP connector probe (optional; the job skips without them) |

The full Google Cloud walk-through for the REPS tracker (project, service account, bucket,
sheets, smoke test) is [`REPS_README.md`](REPS_README.md).

### Member Loan

The loan from Aviv Jan (Lender) to Big Whales AY LLC. The signed agreement names this app as
the deciding calculator, and Amendment No. 1 makes signing in it a signature. The plans,
decisions and tests are in [`tasks/todo/MemberLoan.md`](tasks/todo/MemberLoan.md) and
[`tasks/todo/MemberLoanSigning.md`](tasks/todo/MemberLoanSigning.md).

- **Who.** Exactly the two members, on a passkey web session, whatever `AUTH_MODE` says. The
  link sits in the strip above every page, for them only. MCP never sees it.
- **Every change is signed by both members.** Proposing a change opens its *Loan Change Record*
  (what changes, the section of the Agreement that allows it, the figures before and after); the
  proposer signs it, and the other member's signature on it approves it. A signature is: read the
  record, type the full legal name, draw the signature, tick the consent, confirm with the passkey.
  The passkey's WebAuthn challenge is SHA-256 of the PDF's SHA-256 and a nonce, so the
  authenticator's signature covers that exact PDF (`member_loan_signing_ceremony.py`). If other
  changes alter the printed figures first, the record expires and is proposed again. Rejecting and
  cancelling stay as they were. A proposal expires after 14 days. Reversals work the same way.
- **Signed copies.** Once everyone has signed, the record plus a signature certificate page is
  e-mailed to the Lender, Yarden and the company (subject `whales loan update`, or
  `whales loan statement` for a statement) and saved to the Drive folder `RealEstate/Docs/loan agreements`.
  A failed delivery is retried by the schedule below, three times.
- **The calculation** (`BL/memberLoan/common/member_loan_engine.py`, `Decimal` only): 1% a month,
  every month counted as 30 days (30/360). A change on any day splits the month into stretches,
  each `balance × 1% × days/30`, rounded half-up to the cent. On the 1st the interest is added to
  the debt, or paid in cash if Aviv chose so. Interest keeps running after maturity.
- **Interest-free loans, both ways** ([`tasks/todo/MemberLoanInterestFreeLoans.md`](tasks/todo/MemberLoanInterestFreeLoans.md)).
  Either member may propose that Aviv or Yarden lends the company money with no interest, or that
  the company lends Aviv or Yarden money with no interest, and each repayment. Each is its own balance
  (`member_loan_interest_free_balances.py`) and never touches the 1% loan's figures; a repayment can
  never exceed what is still owed. Its signed Loan Change Record is the loan agreement: lender and
  borrower, 0%, repayable at any time and within 30 days of a written demand. The member signs
  personally, the other member for the company. Today lists the balances still owed; a statement adds
  an "Interest-free loans" section only in a month with a change or a balance.
- **The Lender's capital account** (credited by Yarden's contributions under §7, debited by Yarden's
  withdrawals under §7A) is still calculated, but only the event's own sentence and Change Record show
  it, so a past §7A withdrawal is not repeated on every statement.
- **History cannot be rewritten.** Postgres triggers refuse UPDATE and DELETE on the loan tables;
  proposals, decisions and audit entries are SHA-256 hash-chained (`GET /member-loan/integrity`).
  A month locks once its statement is sent.
- **E-mail** (Gmail SMTP, `EMAIL_PASSWORD`): a proposal goes to the other member
  (`whales loan update – please sign`) with the record attached and a link that only opens the app;
  rejections, cancellations and expiries go to both. Failures are audited and never undo a change.

**Monthly statement: automatic, inside the web service.** In production a background thread
checks every 30 minutes; from 06:00 in New York on the 1st it e-mails the statement for the
month that just ended to both members (`BL/memberLoan/common/member_loan_statement_schedule.py`).
No cron job is needed. The database guarantees a month is never sent twice; a failed send is
retried up to three times; an interrupted one is never repeated. The statement e-mail
(`whales loan statement – please sign`) attaches the statement with an acknowledgment page: Aviv
confirms the figures; Yarden, for the company and as Guarantor, acknowledges the debt and promises
to pay. Either may object with a reason instead. From 09:00 New York time each member who has not
acted gets one reminder a day, until both have or the 30 days to object end. While
`MEMBER_LOAN_EMAIL_DRY_RUN` is not `false` it sends nothing. By hand:
`cd BackEnd && python manage.py send-member-loan-statement [--dry-run --output-dir <path-to>/statement]`.
`MEMBER_LOAN_STATEMENT_SCHEDULE=off` turns the automatic send off.

**Saving signed copies to Google Drive (once).** A service account cannot keep files in a
personal Gmail Drive, so a small Apps Script owned by the owner's personal Google account does it
(it moved there from the company account; the PDFs saved before stay in the company Drive):
[`BackEnd/integrations/google_drive_loan_agreements.gs`](BackEnd/integrations/google_drive_loan_agreements.gs).
Its header lists the three steps: paste it into a new project at script.google.com, add the
script property `MEMBER_LOAN_DRIVE_UPLOAD_SECRET`, and deploy it as a web app (execute as me,
anyone may call it). Then set the same secret and the web app URL (`…/exec`) on Render as
`MEMBER_LOAN_DRIVE_UPLOAD_SECRET` and `MEMBER_LOAN_DRIVE_UPLOAD_URL`. Every upload is
HMAC-signed and at most five minutes old, so the URL alone lets nobody write to the Drive.

**Owner to check:** the Render Postgres plan and its backup retention. The loan's history lives
only in this database.

### Construction accounts

One Mercury construction account per rehab (plan, decisions and tests: `tasks/todo/ConstructionAccountPerRehab.md`).
The lender's draws land in it and the rehab is paid from it, so the liquidity timeline shows only your own money: the
deposit at the purchase closing, what comes back at rehab end, and a top-up when the account runs short.

- **Page:** `/liquidity/construction-accounts` (sidebar, ⌘K, `g c`, the Liquidity bar, the Dashboard tile). One compact
  card per Bought BRRRR deal (tasks/todo/ConstructionAccountsCompactCardsAndRehabSummary.md): the money in the account,
  the lender draws against the lender's budget, the money paid to contractors against the rehab cost, what comes back at
  the end, and the one thing to do now. Under the bars: what is left to draw and left to pay; a fifth figure, **Safe to take
  out now (steal)**. The (i) beside "Back to you at the end" and "Safe to take out now" (hover, keyboard focus or a tap) shows
  the calculation line by line (tasks/todo/ConstructionAccountCardExplanations.md). A click opens the detail in tabs (Overview, Draws & payments, Bank transactions,
  Entered by hand, Timeline & transfers, Account), with every number and where it comes from; rehab figures, the
  cushion, the buffer and the before-this-account amounts edit in place. Cards needing you come first.
- **Rehab summary at close-out:** the first close-out (the Close out transfer or Mark closed out) makes a PDF of the
  rehab's numbers, every bank transaction, the manual entries and the in-app transfers, plus a CSV of the transactions.
  Both are e-mailed to `REHAB_SUMMARY_EMAIL` and saved in the `Rehab` subfolder of the deal's own Drive folder (its
  Google Drive Link, below), in the background; a failed channel is retried every 30 minutes, three tries
  in all. The card's Account tab shows where it went, downloads both files, and has **Send again** (10 a day per deal).
- **Transfer approvals:** Deposit and Steal are approval requests in Mercury. Each refresh asks Mercury about the ones
  still waiting; one rejected or cancelled there shows "Rejected in Mercury" / "Cancelled in Mercury" and stops counting.
  The transfer token needs the "Fetch Transfer Money Requests" scope for this (without it, the rows just keep waiting).
- **Every change that moves the timeline asks first** ("This changes the liquidity timeline", Confirm or Cancel); what the
  bank changed opens an OK-only window. Every write route takes `preview_only`.
- **Deposit / Steal / Close out** move money at Mercury: a passkey step-up each, the accounts from the stored link, the kill
  switch and limits in the page's settings, one idempotency key per transfer. Never MCP tools.
- **Live:** one paced Mercury read per LLC (10 s floor, back-off on 429) shared by every reader; the pages poll, refresh on
  focus, and with **instant updates** (a Mercury webhook to `POST /webhooks/mercury/<token>`, signed) change within seconds.
- **Settings:** in the page's drawer (stored in `liquidity_settings`); tokens stay in the hosting secrets, and the drawer
  shows which ones the backend found and the exact names of the missing ones.
- **Verify against the real Mercury yourself:** the first transfer (make it $1), and turning on instant updates.

### Each Bought deal's own Google Drive folder

Every Bought deal has its own Drive folder: its **Google Drive Link** (plan: `tasks/todo/DealDriveFolderRehabSummaryAndProjection.md`).

- **Required at Move to Bought.** The dialog asks for it, prefilled from the deal. The server refuses a move, or a Bought
  deal added directly, without a Google Drive *folder* link (`https://drive.google.com/drive/folders/…`; a file, a doc
  or another site is refused). MCP `move_to_bought` takes it too. Deals moved before this rule show **Add Drive folder**
  on their card.
- **The rehab summary** is saved in the deal folder's `Rehab` subfolder.
- **HTML to Drive** (the Bought deal window, under the link; MCP `save_bought_deal_projection_to_drive`) saves the deal's
  interactive HTML report in the deal folder as `<date> deal projection.html`.

**Saving to deal folders (once).** A small Apps Script owned by the owner's personal Google account does it:
[`BackEnd/integrations/google_drive_deal_folders.gs`](BackEnd/integrations/google_drive_deal_folders.gs).
1. Signed in as that account, paste it into a new project at script.google.com.
2. Add the script property `DEAL_DRIVE_FOLDERS_UPLOAD_SECRET`.
3. Deploy it as a web app (execute as me, anyone may call it).
4. On Render, set the same secret and the web app URL (`…/exec`) as `DEAL_DRIVE_FOLDERS_UPLOAD_SECRET` and
   `DEAL_DRIVE_FOLDERS_UPLOAD_URL`.

The script writes only into a folder that account owns, only into that folder or its `Rehab` subfolder, and only `.pdf`,
`.csv` and `.html` files. It never reads, lists or deletes, and it refuses any request that is not HMAC-signed and less
than five minutes old.

### Property inspections

The pre-purchase walkthrough that replaces the PDF checklist (plan, decisions and tests:
[`tasks/todo/PropertyInspection.md`](tasks/todo/PropertyInspection.md)). The **Inspect** tab.

- **Public by link.** `/inspections/<id>` needs no login. The id is a random uuid4. There is
  no public list: an inspector finds their inspections through the link or "Recent on this device"
  (localStorage). The public routes live under `/public/inspections/...` in
  `routers/public_inspection.py`, which protects itself: per-IP rate limits, CSRF headers on
  writes, a 32 KB JSON cap, JPEG-only photos within size caps, and every field validated against
  the checklist config. Public responses never carry deal data, only `linked: true/false`.
- **Logged in** (the site's normal gates, `routers/inspection.py`): list every inspection, delete
  one, and link or unlink it to a deal on **My Deals** or **Bought Deals**
  (`PUT/DELETE /inspections/<id>/deal-link`, with `deal_board` `my_deals` or `bought`). Both deal
  windows have an *Inspections* section with **New inspection** (linked, address prefilled).
  Moving a My Deals deal to Bought carries its inspections onto the new Bought Deal.
- **The checklist is config.** `BackEnd/BL/inspection/inspection_checklist_config.json` defines
  sections (levels), items, CRITICAL flags, fields and follow-ups (`show_when`). The frontend
  keeps a byte-identical copy; after editing the backend file run
  `cp BackEnd/BL/inspection/inspection_checklist_config.json frontend/src/inspection/inspectionChecklistConfig.json`
  (a backend test fails until you do). Adding the interior, lot or permits sections later is
  a config change only.
- **Finishing** is refused (409) while a CRITICAL item is *Not checked*, unless an override
  reason of at least 10 characters is given; the reason is stored and shown on the summary.
- **Saving.** Every answer is a PATCH of that one item, sent 600 ms after the last tap, with field
  values merged key by key, so two people on two devices don't overwrite each other. Changes
  wait in localStorage and photos in IndexedDB while offline, and sync when the signal returns.
  The page polls every 10 s to show the other person's changes.
- **Photos.** The browser shrinks each photo to at most 1600 px (JPEG 0.8, which also strips
  EXIF and GPS) plus a 320 px thumbnail. Thumbnails are stored in Postgres; full photos go to
  Google Drive, one folder per inspection under `inspections`.
- **Each finish sends a report** (`BL/inspection/common/inspection_report_delivery.py`). Finishing
  stores a PDF of the inspection as it is then: start info, Replace and Repair items with their
  fields, notes and photo thumbnails, windows to replace, OK and not-checked items, and the link.
  It is e-mailed to `INSPECTION_REPORT_EMAIL` (default bigwhalesllc@gmail.com, subject
  `Inspection completed – <address>`) and saved in the inspection's own Drive folder,
  `inspections/<date> <address> (<id>)/Inspection report <date time>.pdf`, next to its photos.
  It runs in the background, so a failure never undoes the finish. A failed channel is
  retried every 30 minutes, three attempts in all. Finishing again sends a new report, at most
  10 per inspection per day. The finish screen and the summary show "e-mailed and saved",
  "sending" or "will retry".
- **MCP.** Every inspection route is a tool (`list_inspections`, `get_inspection` with its
  summary, `create_inspection`, `update_inspection_item`, `link_inspection_to_deal`,
  `unlink_inspection_from_deal`, …), except the three binary photo routes.

**Saving photos to Google Drive (once).** Same pattern as the loan agreements, with its own
script and secret: [`BackEnd/integrations/google_drive_inspection_photos.gs`](BackEnd/integrations/google_drive_inspection_photos.gs).
Signed in as bigwhalesllc@gmail.com, paste it into a new project at script.google.com, add the
script property `INSPECTION_PHOTOS_DRIVE_UPLOAD_SECRET`, deploy it as a web app (execute as me,
anyone may call it), and set the same secret and the web app URL (`…/exec`) on Render as
`INSPECTION_PHOTOS_DRIVE_UPLOAD_SECRET` and `INSPECTION_PHOTOS_DRIVE_UPLOAD_URL`. The script
only reads or trashes files inside `inspections`, and refuses any request that is not
HMAC-signed and less than five minutes old.

## 🧩 Adding an input to the deal form

<details>
<summary>The twelve-step checklist (also in the header comment of <code>DealInputsForm.vue</code>)</summary>

**Frontend**

1. **BRRRR:** the lifecycle section that owns the input under
   `components/deal/brrr/` (`BuySection`, `RehabSection`, `RentHoldingSection`,
   `RefinanceSection`). Read with `f.get('field')`, write with `f.set('field', v)`
   (`composables/useDealField.ts`); a "null = formula default" field uses
   `AutoDefaultMoneyInput` with `f.getNullable` / `f.setNullable`. Give it
   `:info="impactText('field')"` and a row in `config/brrrInputImpacts.ts` (the (i)
   tooltip); an inline figure goes in `utils/brrrAutoCalc.ts`.
   **FLIP:** `components/DealInputsForm.vue`.
2. **`types/index.ts`** — add the field to `BaseDealReq` (shared) or to `BrrrAnalyzeReq` /
   `FlipAnalyzeReq`. `DealInputModel`, `BrrrDealCreate`, `FlipDealCreate` and
   `AnalyzeDealReq` derive from those.
3. **`utils/dealUtils.ts`** — a starting value in `createEmptyDealForm`. A BRRRR field with
   a *server* default also goes in `BRRR_LEGACY_DEFAULTS` so `ensureBrrrLegacyDefaults`
   backfills deals saved before it existed. Add a line to `formatDealForClipboard` if it
   belongs in the "Copy Summary for AI" text.
4. **`utils/dealUtils.ts`** — bounds checks in `validateDealInputs`.

**Backend**

5. **BRRRR lifecycle input:** `ReqRes/common/brrr_lifecycle_inputs.py` — one declaration,
   inherited by `analyzeBRRRReq` and `BrrrActiveDealCreate` (bought inherits from that).
   **Shared or FLIP input:** `ReqRes/common/analyze_inputs.py` *and*
   `ReqRes/common/active_deal_schemas.py` / `base_deal.py`. The per-endpoint
   `ReqRes/<division>/<endpoint>/` files only re-export. **The Pydantic `alias=` must
   exactly match the field name used in step 1.**
6. **`ReqRes/common/analyze_results.py`** — only for a computed *output* metric.
7. **`DAL/data_models/`** — BRRRR: the `Column` on `common/brrr_lifecycle.py`'s
   `BrrrLifecycleColumns` mixin (both BRRRR tables at once). Shared: `common/base_deal.py`.
   FLIP: both Flip classes in `activeDeal/deals.py` and `boughtDeal/deals.py`. Column
   name is the non-aliased snake_case name; a `*_in_thousands` column also joins
   `migrations/money_columns.py`.
8. **`migrations/steps/brrr_lifecycle_columns.py`** (BRRRR: one row in the table) or
   **`migrations/runner.py`** — `add_column_if_missing` for every existing table.
   `create_all` only creates *new* tables. The DDL `DEFAULT` must equal the model
   `default=` and the Pydantic default, because `update_*_deal` dumps every field on each
   PUT; a formula-defaulted field is nullable with no default. Add a case to
   `tests/test_migrations.py`.
9. **`BL/analyze/brrrSteps/`** / **`flipSteps/`** — use the field in the step that owns
   the subject; any new intermediate is a field on `brrr_results_with_intermediates.py`
   and a step in `explain/brrr.py` (`tests/test_explain.py` fails otherwise). Range / sign
   check in `BL/analyze/common/validation.py`.
10. **`DAL/crud/`** — no change expected; they iterate `__table__.columns`. Confirm only.
11. **`BL/reports/common/deal_pdf.py`** — only if it is a headline metric.

**Then**

12. Extend `components/DealInputsForm.test.ts` (and `utils/brrrAutoCalc.test.ts` for an
    inline figure), run `npm test` and `npm run build`; add the field to
    `tests/conftest.py::brrrr_payload`, `tests/test_deal_crud.py`'s field lists and
    `verify_regression.py`'s payload; re-record the regression snapshots
    (`python3 verify_regression.py snapshot`, review the diff — `tests/test_mcp.py`
    compares `openapi.json` byte for byte), and smoke-test all three pages.
13. **MCP.** The field reaches Claude automatically through the tools generated from
    OpenAPI (`BackEnd/mcp_server.py`). If you added or renamed an *endpoint*, give it a
    line in `DESCRIPTIONS` there; `tests/test_mcp.py` fails otherwise.
</details>

## 🤖 For AI agents and new contributors

This section is written so an agent dropped into a fresh checkout can be productive without
reading the whole tree.

**The working agreement** is [`.claude/CLAUDE.md`](.claude/CLAUDE.md): write a plan to
`tasks/todo/<NameOfTask>.md` first, with a time estimate on every item and the tests each
change needs; check in before starting; tick items off as you go; keep every change as small
and simple as possible; finish with a **Review** section in the same file.

### Where to look

| I want to… | Start at |
| --- | --- |
| change a formula or add a metric | `BackEnd/BL/analyze/{brrrSteps,flipSteps}/<subject>.py` and the `BrrrResultsWithIntermediates`/`FlipResultsWithIntermediates` record, its step in `BL/analyze/explain/`, then `tests/test_analyze.py`, `tests/test_explain.py` and the regression snapshots |
| add a field to the deal form | the [twelve-step checklist](#-adding-an-input-to-the-deal-form) above |
| add or change an endpoint | `routers/<division>.py` → `BL/<division>/<endpoint>.py` → `DAL/crud/<division>.py` → `ReqRes/common/`; then `verify_regression.py snapshot` |
| change what a page does | `frontend/src/views/<Page>.vue` and its store in `src/stores/`; re-record the network golden with `npm run e2e:record` in a separate `Golden update:` commit |
| restyle something | `frontend/src/assets/tokens.css` and the `Ui*` primitives in `src/components/ui/`; never a PrimeVue theme, never a new PrimeVue component |
| add or change a look | `frontend/scripts/design/looks.data.mjs` → `npm run build:looks` → `src/design/looks.ts` |
| touch motion | `frontend/src/motion/`; read the "rules a change must not break" in `frontend/README.md` first |
| change the schema | `DAL/data_models/` **and** an idempotent step in `BackEnd/migrations/` |
| change CI or the nightly | `.github/workflows/`, `.github/scripts/nightly/` (has its own unittest suite) |

### Invariants to keep

- **Every deal number is `Decimal` on the backend.** Prices are in thousands, rates are
  percentages. Sentinels `-1` / `-2` mean `∞` / `-∞`.
- **Layers point one way.** `routers → BL → DAL`. BL never sees a FastAPI request;
  DAL never commits or builds Pydantic; `ReqRes/common/` is the one place a model is defined.
- **Routers stay unprefixed and untagged**, and `verify_regression.py` must still pass, or
  the OpenAPI snapshot must be re-recorded deliberately.
- **`PUT` writes every field**, so a new column needs the same default in the model, the
  Pydantic schema and the migration.
- **`DealInputsForm` mutates in place** and is shared by three pages. Do not make it emit
  a replacement object.
- **No absolute filesystem path in any tracked file** (gate G8: no macOS or Linux home
  directory, no Windows drive letter, no temp directory; write `<path-to>/…` instead).
  No suppression comment exists on purpose.
- **Goldens change only in `Golden update:` commits** that change nothing else
  (`e2e/golden`, `e2e/reports`, `e2e/flows`, `e2e/fixtures`, `scripts/audit/golden`,
  `scripts/audit/allowlist.json`), logged in `docs/ui-overhaul/golden-update-log.md`.
- **Tests never see the real database.** Do not weaken `tests/db_isolation_guard.py`.
- **Motion never delays a mount**, never touches SortableJS, and the page transition stays
  opacity-only. The reasons are in `frontend/README.md`.
- **A Playwright skip needs a reason in `.github/nightly/known_skips.json`.**

### Prove a change before you push

```bash
cd BackEnd && pytest && python3 verify_regression.py verify     # backend
cd frontend && npm test && npm run build                          # frontend, fast
cd frontend && npm run verify:ui -- --fast                        # every static gate
cd frontend && npm run verify:ui -- --phase                       # the full proof, including Playwright and the backend
```

CI runs the first two lines and the build on every pull request; the nightly runs the
same jobs and the Playwright matrix, and its e-mail breaks the MCP tests out of the backend
run by module name.

### Known gaps

- Deployment config (Netlify redirect, Render service) is not in version control.
- The two CI checks are not yet required status checks on `main`.
- The REPS prospect endpoints never expose a prospect id (create and list return name +
  source only), so the delete route can only be driven from the database.

## 📚 Documentation index

| Document | What it is |
| --- | --- |
| [`frontend/README.md`](frontend/README.md) | The UI guide: tokens, primitives, looks, shell, motion rules, the gate set, the e2e suite |
| [`BackEnd/README.md`](BackEnd/README.md) | Backend layout, tests, the regression harness |
| [`REPS_README.md`](REPS_README.md) | Google Cloud setup for the REPS tracker |
| [`.claude/CLAUDE.md`](.claude/CLAUDE.md) | The working agreement for agents |
| [`docs/ui-overhaul/decisions.md`](docs/ui-overhaul/decisions.md) | Every design and execution decision of the UI overhaul, and what it postponed |
| [`docs/ui-overhaul/primitives.md`](docs/ui-overhaul/primitives.md) | The contract of each `Ui*` primitive |
| [`docs/ui-overhaul/device-checklist.md`](docs/ui-overhaul/device-checklist.md) | The manual iPhone / desktop pass emulation cannot replace |
| [`docs/ui-overhaul/golden-update-log.md`](docs/ui-overhaul/golden-update-log.md) | Every `Golden update:` commit and why |
| [`docs/ui-overhaul/v3-quality-snapshot.md`](docs/ui-overhaul/v3-quality-snapshot.md) | axe, CLS, bundle and contrast numbers at the end of UI v3 |
| [`docs/plans/`](docs/plans/) | The UI v2 and v3 plans and progress logs |
| [`design-system/brrrr-deal-analyzer/MASTER.md`](design-system/brrrr-deal-analyzer/MASTER.md) | The design-system reference the tokens came from (the "Approved overrides" section wins) |
| [`tasks/todo.md`](tasks/todo.md) | The running work log: UI v3, CI, Postgres-everywhere, the nightly report |
| [`tasks/todo/McpServer.md`](tasks/todo/McpServer.md) | The MCP server: plan, tests, CI/nightly wiring and reviews |

## 🔧 Troubleshooting

<details>
<summary><code>RuntimeError: DATABASE_URL environment variable is not set.</code></summary>

The backend needs it before anything imports. Export it in the shell or put it in
`BackEnd/.env`.
</details>

<details>
<summary>The UI shows "Server Disconnected" / requests fail with a CORS error</summary>

The backend is not running on the URL in `VITE_API_URL`, or the frontend is served from an
origin that is not in the allow-list in `BackEnd/main.py`. Vite on `5173` and `3000` are
allowed; a different port is not.
</details>

<details>
<summary><code>TEST DATABASE SAFETY ABORT</code></summary>

The suite refused to run because the engine it resolved is not a loopback PostgreSQL with a
`_test` database. Start the throwaway container
(`docker compose -f BackEnd/docker-compose.test.yml up -d --wait`) or point
`TEST_DATABASE_URL` at one that satisfies the guard. Never point it at a real database.
</details>

<details>
<summary>Playwright says <code>command not found</code> / no browser</summary>

`npx playwright install` once. In a sandbox that cannot download browsers set
`PW_CHROMIUM_PATH` to a system Chromium.
</details>

<details>
<summary>Gate G8 fails on a documentation change</summary>

An absolute path is a fact about one laptop. Replace it with a repo-relative path or a
`<path-to>/…` placeholder. `node scripts/audit/paths.mjs` (from `frontend/`) lists every
offending line.
</details>

<details>
<summary><code>pytest</code> fails with <code>command not found</code> on Render</summary>

`pytest` and `httpx` are installed from `BackEnd/requirements.txt`; the pre-deploy command
must run after the build step that installs it, and must `cd BackEnd` first.
</details>

## 🤝 Contributing

1. Branch from `main`. Write commit subjects as a short imperative line; a golden
   re-record is its own `Golden update: <what>` commit that changes nothing else.
2. Keep the change small; write the plan in `tasks/todo/<Task>.md` first.
3. Run the [proof commands](#prove-a-change-before-you-push) that apply.
4. Open a pull request. CI must be green: **Backend tests** and **Frontend tests + build**.

<p align="center"><sub>Built for Big Whales LLC · FastAPI + Vue · tested every night on five browsers</sub></p>
