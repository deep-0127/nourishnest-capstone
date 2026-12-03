# AI Use-Case Risk Register (owner: Chief AI & Risk Officer)
Scoring: Likelihood (L) and Impact (I) 1–5 **[ASSUMED team judgement]**; Score = L×I; ≥15 = High, 8–14 = Medium, <8 = Low. Reviewed monthly.

| # | Use case | Risk | L | I | Score | Rating | Control | Owner | Residual |
|---|---|---|---|---|---|---|---|---|---|
| R1 | All | Staff paste personal data into public AI (shock B) | 4 | 5 | 20 | High | Block free tools, DLP, training, approved workspace | AI&Risk | Medium |
| R2 | UC3 Support agent | Promises out-of-policy refund; public complaint | 3 | 4 | 12 | Medium | Policy guard, ₹0 cash authority, escalation for influencer/legal | CCO | Low |
| R3 | UC3 Support agent | Gives medical/allergy reassurance | 2 | 5 | 10 | Medium | Hard-stop rule + tests T03/T11 | CCO | Low |
| R4 | UC8 HR screening | Gender/age/background bias in shortlists | 3 | 5 | 15 | High | Name/photo masking, rubric benchmark, monthly audit, human decides | CHRO | Medium |
| R5 | UC8 HR screening | Prompt-injected resumes manipulate scores | 3 | 3 | 9 | Medium | Injection test in audit, strip hidden text | CHRO | Low |
| R6 | UC4 Marketing | Unverified health claims in ads; consent lapses | 3 | 4 | 12 | Medium | Claims checklist, opt-in/unsubscribe, consent log | CMO | Low |
| R7 | UC14 Finance | AI mis-summarises figures used in decisions | 3 | 4 | 12 | Medium | Verification table, second-person check | CFO | Low |
| R8 | UC1/UC6 Ops (roadmap) | Forecast error causes shortage or waste at festivals | 3 | 4 | 12 | Medium | Human override, back-test before go-live, safety stock rule | COO/CEO | Medium |
| R9 | All | Vendor lock-in / price changes | 3 | 3 | 9 | Medium | Exit clause, data export, multi-vendor pilots | CFO | Low |
| R10 | All | Staff fear and resistance (jobs) | 4 | 3 | 12 | Medium | Change plan (ADKAR), no-layoff pledge for pilot period | CHRO | Low |
| R11 | UC11 Sales | Proposal states unverifiable claims; client contract disputes | 2 | 4 | 8 | Medium | Claims check, legal review of terms | CEO | Low |
| R12 | UC5 Diet assistant | Health-adjacent data + clinical harm | 4 | 5 | 20 | High | **Not built** until governance matures; clinician sign-off required | AI&Risk | n/a (deferred) |
| R13 | All | Hostel customers may be under 18 → children's data duties | 3 | 4 | 12 | Medium | Age check at onboarding; parental-consent flow **[VERIFY exact DPDP Rules requirement]** | AI&Risk | Low |
