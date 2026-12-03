"""KMeans (k=3) on behaviour features; writes segment profile. Reproducible (seed=42)."""
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
df=pd.read_csv("02_build/marketing/synthetic_customers.csv")
feat=["age","orders_per_month","avg_order_value","tenure_months","days_since_last_order"]
X=StandardScaler().fit_transform(df[feat]); df["cluster"]=KMeans(3,n_init=10,random_state=42).fit_predict(X)
prof=df.groupby("cluster").agg(n=("customer_id","count"),age=("age","mean"),orders_pm=("orders_per_month","mean"),
    aov=("avg_order_value","mean"),tenure=("tenure_months","mean"),recency=("days_since_last_order","mean"),
    churn_rate=("churned","mean"),festive=("festive_spike_buyer","mean")).round(2)
prof["share_pct"]=(prof.n/len(df)*100).round(1)
top_plan=df.groupby("cluster")["plan"].agg(lambda s:s.value_counts().index[0]); prof["top_plan"]=top_plan
top_ch=df.groupby("cluster")["channel"].agg(lambda s:s.value_counts().index[0]); prof["top_channel"]=top_ch
prof.to_csv("02_build/marketing/segment_profile.csv"); df.to_csv("02_build/marketing/synthetic_customers_segmented.csv",index=False)
print(prof.to_string())
