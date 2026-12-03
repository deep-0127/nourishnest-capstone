"""Synthetic NourishNest customer dataset (600 rows, seed=42). No real people. All values ASSUMED."""
import numpy as np, pandas as pd
rng = np.random.default_rng(42)
N = 600
cities = ["Indore","Nagpur","Coimbatore","Jaipur","Lucknow","Bhubaneswar"]
archetypes = rng.choice(["office","hostel","family"], size=N, p=[.45,.30,.25])  # hidden generator labels
rows=[]
for i,a in enumerate(archetypes):
    if a=="office":
        age=rng.integers(24,45); plan=rng.choice(["Weekday Lunch","Weekday Lunch+Snack"],p=[.7,.3])
        opm=rng.normal(19,2.5); aov=rng.normal(135,18); tenure=rng.integers(2,36); ch=rng.choice(["App","WhatsApp","Corporate HR"],p=[.35,.3,.35])
    elif a=="hostel":
        age=rng.integers(18,26); plan=rng.choice(["Monthly Mess","Lunch+Dinner"],p=[.6,.4])
        opm=rng.normal(42,5); aov=rng.normal(78,10); tenure=rng.integers(1,20); ch=rng.choice(["App","WhatsApp","Campus rep"],p=[.3,.45,.25])
    else:
        age=rng.integers(30,60); plan=rng.choice(["Family Dinner","Weekend Special","Flexi Pack"],p=[.4,.3,.3])
        opm=rng.normal(9,3); aov=rng.normal(310,45); tenure=rng.integers(1,30); ch=rng.choice(["App","WhatsApp"],p=[.55,.45])
    days_since=int(abs(rng.normal(8 if a!="family" else 14, 7)))
    base=0.10+0.012*days_since-0.003*tenure+(0.05 if a=="hostel" else 0)
    churn=int(rng.random()<min(max(base,0.02),0.6))
    rows.append(dict(customer_id=f"NN{100000+i}",city=rng.choice(cities),age=int(age),plan=plan,
        orders_per_month=round(max(opm,1),1),avg_order_value=round(max(aov,40),0),tenure_months=int(tenure),
        days_since_last_order=days_since,channel=ch,diet_pref=rng.choice(["Veg","Non-veg","Jain","High-protein"],p=[.5,.3,.1,.1]),
        festive_spike_buyer=int(rng.random()<(.5 if a=="family" else .25)),churned=churn))
df=pd.DataFrame(rows); df.to_csv("02_build/marketing/synthetic_customers.csv",index=False); print(df.shape)
