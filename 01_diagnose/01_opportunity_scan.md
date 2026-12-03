# Phase 1 — Opportunity Scan (NourishNest Meals)
*Owner: CEO/PMO hat · Contributors: all functions · Status: draft v1 for team review*

## 1. Method
1. Mapped the value chain (see `00_client_profile.md`) and assumed pain points per link (no manager interview; add one if you want the real-world validation bonus).
2. Listed **15 use cases** across 9 functions (`use_cases_scored.csv`).
3. Scored each 0–10 on **value** (₹ impact, strategic fit) and **feasibility** (data readiness, skills, risk, time-to-value). Scores are team judgement **[ASSUMED]**; stress-tested by shifting every score ±1.5 points: UC3, UC4 and UC11 stay in the top-right quadrant under a −1.5 shift; UC8 and UC14 drop into fill-ins (they are kept because the brief requires HR and Finance prototypes and their effort is low).
4. Selected five prototypes to cover the brief's required functions and the client's biggest pain points.

## 2. The 2×2
![2x2](value_feasibility_2x2.png)

| Quadrant | Use cases | Action |
|---|---|---|
| Quick wins (high value, high feasibility) | UC3 support agent, UC4 segmentation, UC11 B2B proposals, UC8 HR screening/SOP, UC14 finance summariser, UC10 invoice disputes | Prototype now (UC3/4/8/11/14); UC10 in Horizon 2 |
| Big bets (high value, low feasibility) | UC1 demand forecast, UC2 menu planning, UC6 routing, UC5 diet assistant | Roadmap — need clean data, governance first. UC5 gated behind DPDP maturity |
| Fill-ins | UC7, UC12, UC13, UC15 | Opportunistic, bundled into other prototypes |
| Avoid | UC9 attrition early-warning | Employee-surveillance and trust risk outweighs value |

## 3. Why these five prototypes
| # | Prototype | Function owner | Why |
|---|---|---|---|
| P1 | Segmentation + campaign (UC4) | CMO | Fast, measurable churn/upsell lever; synthetic data only |
| P2 | WhatsApp support agent (UC3) | CCO | ~9,000 tickets/month **[ASSUMED]**; refund disputes are a public-reputation risk, so guardrails matter |
| P3 | Peer report summary + 3-scenario budget (UC14) | CFO | Demonstrates verification discipline for AI-drafted finance |
| P4 | HR stream: bias-checked JD, resume screening audit, onboarding SOP (UC8) | CHRO | 900+ kitchen hires/year; attrition is the #1 cost driver in people ops |
| P5 | B2B proposal deck for corporate canteens (UC11) | CMO / CEO hat | Corporate = 55% of revenue (largest segment) |

Ops (forecast + disruption decision matrix) is **not** prototyped; it appears in Horizon 2–3 of the roadmap, as the brief permits.

## 4. Top 3 risks surfaced at scan stage
* Dietary/health fields in hospital & wellness plans → DPDP exposure and clinical-risk if an AI gives diet advice. **Mitigation:** UC5 deferred; no diet-advice from any bot.
* Staff pasting customer data into public AI tools (shadow AI) → drives our shock-card response.
* Over-reliance on AI screening for high-churn, low-wage hiring → bias and legal exposure.

## 5. Source notes
* All business numbers: **[ASSUMED]** case parameters.
* DPDP Act 2023 / DPDP Rules 2025 referenced in governance pack with sources listed there.
