# MEMO — Shock Card B: Data leak
**To:** CEO, NourishNest Meals · **From:** Chief AI & Risk Officer (with CFO, CCO, CHRO) · **Re:** Customer data pasted into a free AI tool and now public
**Status:** response plan + roadmap changes. Owner for viva: Chief AI & Risk Officer.

## 1. What happened (scenario)
An employee pasted ~1,800 customer records (names, phones, addresses, plan type — no payment data) **[ASSUMED]** into a free public AI tool; the content surfaced on social media.

## 2. First 72 hours (incident response)
| When | Action | Owner |
|---|---|---|
| 0–2 h | Declare P1. Preserve evidence (screenshots, chat links, logs). Ask the employee to stop using the tool; **no blame in the first conversation**. Request takedown from the platform. | AI & Risk Officer |
| ≤ 6 h | Report to CERT-In (its 2022 directions require reporting cyber incidents within 6 hours — **[VERIFY with counsel whether this incident qualifies]**). | AI & Risk Officer |
| 0–24 h | Freeze free AI tools on company devices; issue 3-line staff instruction. Hold line statement for press/social. | CEO + Comms |
| "Without delay" | Notify affected customers: what data, what risk, what we did, who to contact, no phishing-link advice. | CCO |
| ≤ 72 h | Detailed report to the Data Protection Board — the DPDP Rules (notified 13 Nov 2025) set a 72-hour window; most obligations commence 13 May 2027 under G.S.R. 843(E) and 846(E); use this as an internal readiness standard until applicable. | AI & Risk Officer |
| 24–72 h | Support agent switched to a holding script + human escalation for all data queries; goodwill credit on request. | CCO |
| Day 3–10 | Root-cause review; staff briefing; regulator/customer follow-up. | AI & Risk Officer + CHRO |

## 3. Root cause (what our plan must fix)
No approved AI tool, no data-classification rule staff understood, no technical block (DLP), and training that never covered "what not to paste".

## 4. Roadmap changes triggered by the shock
1. **Governance and security move to Month 1–2** (before any customer-facing prototype goes live): AI acceptable-use policy, approved enterprise AI workspace, DLP on browsers.
2. **Data-minimisation rule:** prompts use synthetic or masked data only; customer IDs, never names/phones.
3. **Mandatory 30-minute "AI do/don't" training** for all 1,500 staff (also added to HR onboarding SOP, Day 2).
4. Quarterly **breach simulation** drill.
5. UC5 (diet assistant, health-adjacent data) stays deferred.

## 5. Financial impact (from `NourishNest_ROI_Model.xlsx`, sheet *Shock_B_DataLeak*)
* Incident cost ≈ **₹17.2L** (forensics/legal 6.0, notification 3.0, comms 2.0, security pull-forward 2.5, retraining 1.5, goodwill 2.2).
* Covered by contingency (₹5.0L) + already-budgeted security (₹2.5L) + re-prioritisation of ₹9.7L (defer UC6 routing pilot and UC12; cut H3 creatives; trim measurement). **Total stays at ₹50L.**
* Base portfolio ROI moves from **98% to 70%** because the deferred use cases' benefits are lost.
* Statutory exposure is *not* budgeted: DPDP Act maximum penalties run to ₹250 crore (security safeguards) and ₹200 crore (failure to notify) — maximums, not predictions; this is why the controls above are a priority.

## 6. Customer message (draft — human approval required)
"We recently learned that some contact details of NourishNest customers were shared by mistake with a public tool. Our initial assessment indicates no payment information was involved; investigation is continuing. We are working to remove the content, investigate the incident and notify the appropriate authorities as applicable. We will provide updates as facts are confirmed. Please be cautious of calls or messages asking for OTPs or payments — we will never ask. Questions: privacy@nourishnest.example."

## 7. Lessons that apply to our own prototypes
The support agent never asks for more than order ID + last 4 phone digits; marketing/HR prototypes use synthetic data only; the resume screener strips names before AI sees them.
