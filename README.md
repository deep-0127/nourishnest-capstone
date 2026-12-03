# NourishNest Meals — AI Transformation Consultancy Challenge

Capstone for *Gen AI for Business* (Sessions 4–12). Team-built plan to adopt Gen AI at a
(fictional) mid-sized Indian company on a **₹50 lakh / 18-month** budget.

## Client (team-created, hybrid of the five brief companies)
**NourishNest Meals Pvt Ltd** — subscription meals for corporates, hospitals and student hostels
in Tier-2 cities. Blends tensions from QuickBite (attrition, thin margins, festive swings),
ShipSmart (fuel, driver shortage, B2B disputes), CareFirst (sensitive data) and WeaveWorks (compliance-driven buyers).
See `01_diagnose/00_client_profile.md`.

## Shock card: **B — Data leak** (employee pasted customer data into a free AI tool; it is public)
See `03_stress_test/`.

## Repo map (matches grading rubric, `00_brief/Grading_parameters.png`)
| Marks | Component | Where |
|---|---|---|
| 2 | Opportunity scan + 2x2 | `01_diagnose/` |
| 5 | Prototypes (quality, verification, prompt logs) | `02_build/` |
| 2 | Shock response memo | `03_stress_test/` |
| 3 | ROI model + sensitivity | `04_decide/NourishNest_ROI_Model.xlsx` |
| 3 | Governance pack + change plan | `04_decide/` |
| 3 | Roadmap + board pitch + funding | `04_decide/roadmap.md`, `05_defend/` |
| 2 | Individual reflection evidence guide (student-authored page required) | `06_individual/reflection_TEMPLATE.md` |
| 10 | Individual viva | `06_individual/viva_prep_*.md` |

## Ground rules applied
* See `STATUS_AND_TODO.md` for what still needs humans.
* All data synthetic (`scripts/` regenerate it with a fixed seed). No real personal data.
* Every statistic is cited or tagged **[ASSUMED]**; items needing human verification are tagged **[VERIFY]**.
* Functional ownership is assigned by role; actual student names and sign-off are not supplied (see `OWNERS.md`).

## Reproduce
```
python3 scripts/gen_marketing_data.py
python3 scripts/build_2x2.py
python3 scripts/build_roi_model.py && python3 scripts/build_decks.py
```
