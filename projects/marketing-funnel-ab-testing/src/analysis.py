from pathlib import Path
import pandas as pd
from scipy.stats import norm

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "marketing_funnel.csv")

def ratio(num, den):
    return num / den if den else float("nan")

def two_proportion_test(frame, metric):
    groups = frame.groupby("variant")[metric].agg(["sum", "count"])
    a, b = groups.loc["A"], groups.loc["B"]
    p_a, p_b = a["sum"] / a["count"], b["sum"] / b["count"]
    pooled = (a["sum"] + b["sum"]) / (a["count"] + b["count"])
    se_null = (pooled * (1-pooled) * (1/a["count"] + 1/b["count"])) ** 0.5
    z = (p_b-p_a)/se_null if se_null else 0
    p_value = 2 * (1-norm.cdf(abs(z)))
    se_diff = (p_a*(1-p_a)/a["count"] + p_b*(1-p_b)/b["count"]) ** 0.5
    return {"A_rate":p_a, "B_rate":p_b, "difference":p_b-p_a,
            "ci_low":p_b-p_a-1.96*se_diff, "ci_high":p_b-p_a+1.96*se_diff,
            "z_stat":z, "p_value":p_value}

assert df["visitor_id"].is_unique, "Duplicate visitor_id values"
assert df[["impressions","clicks","leads","purchases"]].notna().all().all()
assert (df["purchases"] <= df["leads"]).all()
assert (df["leads"] <= df["clicks"]).all()
assert (df["clicks"] <= df["impressions"]).all()

impressions, clicks, leads, purchases = [int(df[c].sum()) for c in ["impressions","clicks","leads","purchases"]]
print("OVERALL FUNNEL")
print({"impressions":impressions,"clicks":clicks,"leads":leads,"purchases":purchases,
       "CTR":ratio(clicks,impressions),"click_to_lead":ratio(leads,clicks),
       "lead_to_purchase":ratio(purchases,leads),"overall_conversion":ratio(purchases,impressions)})

channel = df.groupby("channel").agg(visitors=("visitor_id","count"), clicks=("clicks","sum"),
    leads=("leads","sum"), purchases=("purchases","sum"), spend=("ad_cost","sum"), revenue=("revenue","sum"))
channel["CTR"] = channel.clicks/channel.visitors
channel["ROAS"] = channel.revenue/channel.spend
channel["CPL"] = channel.spend/channel.leads.replace(0,pd.NA)
channel["CAC"] = channel.spend/channel.purchases.replace(0,pd.NA)
print("\nCHANNEL PERFORMANCE\n",channel.round(3).sort_values("ROAS",ascending=False))

print("\nA/B TEST RESULTS")
for metric in ["clicks","purchases"]:
    result=two_proportion_test(df,metric)
    print(metric,result)
