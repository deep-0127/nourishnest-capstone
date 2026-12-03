"""Builds the value x feasibility 2x2 from the scored use-case list."""
import csv, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rows = list(csv.DictReader(open("01_diagnose/use_cases_scored.csv")))
fig, ax = plt.subplots(figsize=(9, 7.5))
ax.axhline(5.5, color="#888", lw=1); ax.axvline(5.5, color="#888", lw=1)
ax.set_xlim(0, 10); ax.set_ylim(0, 10)
for q, (x, y) in {"QUICK WINS / BUILD NOW": (7.8, 9.6), "BIG BETS / ROADMAP": (2.2, 9.6),
                  "FILL-INS": (7.8, 0.3), "AVOID / REVISIT": (2.2, 0.3)}.items():
    ax.text(x, y, q, ha="center", va="center", fontsize=9, color="#555", weight="bold")
for r in rows:
    v, f = float(r["value"]), float(r["feasibility"])
    sel = r["decision"] == "PROTOTYPE"
    ax.scatter(f, v, s=420 if sel else 260, c="#1b7f4b" if sel else "#9aa5b1",
               edgecolors="k", zorder=3)
    ax.annotate(r["id"], (f, v), ha="center", va="center", fontsize=7, color="w" if sel else "k", weight="bold", zorder=4)
    ax.annotate(r["use_case"][:30], (f, v), xytext=(0, -17), textcoords="offset points", ha="center", fontsize=6.5, color="#333")
ax.set_xlabel("Feasibility (data readiness, skills, risk, time-to-value) →")
ax.set_ylabel("Business value (₹ impact, strategic fit) →")
ax.set_title("NourishNest Meals — AI use cases: value × feasibility\n(green = selected for prototype)")
plt.tight_layout(); plt.savefig("01_diagnose/value_feasibility_2x2.png", dpi=160)
print("saved")
