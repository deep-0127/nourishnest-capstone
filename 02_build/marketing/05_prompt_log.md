# Prompt log — P1 Marketing (prompt → raw AI output → edited version → owner decision)
Format required by brief. **CMO must fill the "Human edit" column with what they actually changed** and be ready to defend it.

| # | Prompt (summary) | Raw AI output (kept in files above) | Human edit by CMO | Verified how |
|---|---|---|---|---|
| 1 | "Generate a 600-row synthetic customer dataset for a Tier-2 Indian meal-subscription company with 3 hidden archetypes. No personal data." | `scripts/gen_marketing_data.py` | _fill_ | Checked columns contain no names/phones; seed reproducible |
| 2 | "Cluster into 3 segments; profile each." | `segment_profile.csv` | _fill_ | Re-ran twice, identical; compared to hidden archetype shares (45/30/25 vs 44/30/25) |
| 3 | "Write 2 personas + campaign concept; no health claims." | `01_`, `02_` | _fill_ | Checked against ground rules |
| 4 | "3-email sequence, 3-platform ad copy." | `03_`, `04_` | _fill_ | Claims check line in `04_` |

## Rejected-output slot (needed for the viva)
Candidate to reject: any ad line implying health benefits (e.g. "diabetic-safe meals"). Rejected because it is an unverifiable health claim and would require handling health data (DPDP). **Replace with a real rejection from your own prompting if you have one.**
