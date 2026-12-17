from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Marketing Funnel Analytics",page_icon="📊",layout="wide")
st.title("Marketing Funnel & A/B Testing Analytics")
st.caption("Portfolio project | Synthetic data for analytical demonstration")
df=pd.read_csv(Path(__file__).parent/"data"/"marketing_funnel.csv")
df["event_date"]=pd.to_datetime(df["event_date"])
with st.sidebar:
    st.header("Dashboard filters")
    channels=st.multiselect("Acquisition channel",sorted(df.channel.unique()),default=sorted(df.channel.unique()))
    devices=st.multiselect("Device",sorted(df.device.unique()),default=sorted(df.device.unique()))
    variants=st.multiselect("Experiment variant",["A","B"],default=["A","B"])
    min_d,max_d=df.event_date.min().date(),df.event_date.max().date()
    dates=st.date_input("Date range",(min_d,max_d),min_value=min_d,max_value=max_d)
f=df[df.channel.isin(channels)&df.device.isin(devices)&df.variant.isin(variants)]
if len(dates)==2: f=f[f.event_date.between(pd.Timestamp(dates[0]),pd.Timestamp(dates[1]))]
vis=len(f); clicks=int(f.clicks.sum()); leads=int(f.leads.sum()); purchases=int(f.purchases.sum())
spend=f.ad_cost.sum(); revenue=f.revenue.sum()
k=st.columns(5)
for col,label,value in zip(k,["Visitors","Clicks","Leads","Purchases","ROAS"],[f"{vis:,}",f"{clicks:,}",f"{leads:,}",f"{purchases:,}",f"{revenue/spend:.2f}x" if spend else "—"]): col.metric(label,value)
left,right=st.columns(2)
with left:
    st.subheader("Conversion funnel")
    funnel=pd.DataFrame({"Stage":["Impressions","Clicks","Leads","Purchases"],"Volume":[vis,clicks,leads,purchases]})
    st.plotly_chart(px.funnel(funnel,x="Volume",y="Stage"),use_container_width=True)
with right:
    st.subheader("Daily visitor trend")
    daily=f.groupby("event_date").agg(Visitors=("visitor_id","count"),Purchases=("purchases","sum")).reset_index()
    st.plotly_chart(px.line(daily,x="event_date",y=["Visitors","Purchases"]),use_container_width=True)
st.subheader("Channel performance")
ch=f.groupby("channel").agg(Visitors=("visitor_id","count"),Clicks=("clicks","sum"),Leads=("leads","sum"),Purchases=("purchases","sum"),Spend=("ad_cost","sum"),Revenue=("revenue","sum")).reset_index()
ch["ROAS"]=ch.Revenue/ch.Spend
st.plotly_chart(px.bar(ch,x="channel",y="ROAS",title="Return on ad spend by channel"),use_container_width=True)
st.dataframe(ch.round(2),use_container_width=True,hide_index=True)
left,right=st.columns(2)
with left:
    st.subheader("Campaign performance")
    cp=f.groupby("campaign").agg(Spend=("ad_cost","sum"),Revenue=("revenue","sum"),Purchases=("purchases","sum")).reset_index()
    cp["ROAS"]=cp.Revenue/cp.Spend
    st.plotly_chart(px.bar(cp,x="campaign",y="ROAS"),use_container_width=True)
with right:
    st.subheader("A/B variant conversion")
    ab=f.groupby("variant").agg(Visitors=("visitor_id","count"),Clicks=("clicks","sum"),Purchases=("purchases","sum")).reset_index()
    ab["Click rate"]=ab.Clicks/ab.Visitors
    ab["Purchase rate"]=ab.Purchases/ab.Visitors
    st.plotly_chart(px.bar(ab,x="variant",y=["Click rate","Purchase rate"],barmode="group"),use_container_width=True)
st.info("Statistical tests are provided in src/analysis.py. Check sample size, randomization, confidence intervals and guardrail metrics before interpreting an experiment.")
