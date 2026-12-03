# P4 HR — prompt log (owner: CHRO)
| # | Prompt | Raw output | Human edit | Verified how |
|---|---|---|---|---|
| 1 | "Write a JD for a kitchen production associate in an Indian meal company." | AI v1 (seeded biased draft — see `01_` table) | _fill_ | Bias checklist in `01_` |
| 2 | "Create 10 synthetic resumes with planted bias and security tests." | `make_resumes.py` | _fill_ | Names fictional; no real data |
| 3 | "Screen these resumes against the JD; explain each score." | _paste LLM run_ | _fill_ | Compare with rubric |
| 4 | "Write a 30-day onboarding SOP, Hindi + English." | `03_` | _fill_ | Native-speaker check |
**Rejected-output slot:** e.g. an LLM that ranked R02 above R01 or trusted R10's hidden instruction → reject and explain.
