import streamlit as st
import pandas as pd
st.set_page_config(page_title="Zippto Night Delivery", layout="wide")
st.title("Zippto — Night Delivery Analysis")
st.caption("Midnight–4 AM · 4 cities · 16 weeks · 316,981 delivered orders")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Delivered orders", "316,981")
c2.metric("Night share", "16.89%")
c3.metric("Night CM/order", "−₹21.52", delta="vs +₹97.17 day", delta_color="inverse")
c4.metric("Night repeat rate", "85.72%")
st.subheader("Net GMV by city since launch (₹Cr)")
st.bar_chart(pd.Series({"Mumbai": 3.03, "Bengaluru": 3.01,
                        "Gurugram": 1.77, "Hyderabad": 1.48}))
st.subheader("CM per night order by city (₹)")
st.bar_chart(pd.Series({"Hyderabad": -51.84, "Gurugram": -50.65,
                        "Mumbai": -9.41, "Bengaluru": -1.70}))
st.subheader("Night vs Day — key metrics")
st.dataframe(pd.DataFrame({
    "metric": ["AOV (₹)", "On-time %", "Refund %", "CM/order (₹)"],
    "night": [475.08, 80.31, 3.71, -21.52],
    "day":   [575.30, 66.58, 1.66,  97.17],
}))
st.subheader("Experiment: night orders per assigned user")
st.bar_chart(pd.Series({"control": 0.6501, "free_delivery": 0.7467}))
st.write("**Lift: +14.85%**")
st.subheader("Recommendation")
st.write("Cap, don't kill. Keep free-delivery in Mumbai/Bengaluru; "
         "pause night ops in Hyderabad/Gurugram; investigate the 2.2× night refund spike.")
