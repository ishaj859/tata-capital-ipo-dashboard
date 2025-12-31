import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Tata Capital IPO – IB Dashboard",
    layout="wide"
)

st.title("📊 Tata Capital IPO – Investment Banking Decision Support Dashboard")
st.markdown(
    "**Source:** Bloomberg / Refinitiv / Annual Reports  \n"
    "*Academic use only – analyst judgment retained*"
)

# Load Excel (uploaded in same repo)
file_path = "Tata_Capital_IPO_Valuation_Model.xlsx"

financials = pd.read_excel(file_path, sheet_name="Financials")
assumptions = pd.read_excel(file_path, sheet_name="DCF_Assumptions")
comps = pd.read_excel(file_path, sheet_name="Comparable_Companies")
valuation = pd.read_excel(file_path, sheet_name="Valuation_Summary")

# -----------------------------
# SECTION 1: Company Snapshot
# -----------------------------
st.header("1️⃣ Company Snapshot")

col1, col2, col3 = st.columns(3)
col1.metric("FY24 Loan Book (₹ Cr)", "1,58,000")
col2.metric("FY24 Net Profit (₹ Cr)", "3,800")
col3.metric("FY24 ROE (%)", "15.0%")

st.dataframe(financials, use_container_width=True)

# -----------------------------
# SECTION 2: Financial Trends
# -----------------------------
st.header("2️⃣ Financial Performance Trends")

fig_loan = px.line(
    financials,
    x="Year",
    y="Loan Book (₹ Cr)",
    markers=True,
    title="Loan Book Growth Trend"
)

fig_pat = px.line(
    financials,
    x="Year",
    y="PAT (₹ Cr)",
    markers=True,
    title="Profit After Tax Trend"
)

st.plotly_chart(fig_loan, use_container_width=True)
st.plotly_chart(fig_pat, use_container_width=True)

# -----------------------------
# SECTION 3: Comparable Companies
# -----------------------------
st.header("3️⃣ Peer Benchmarking (Comparable Companies)")

fig_comps = px.bar(
    comps,
    x="Company",
    y="P/B",
    text="P/B",
    title="Price-to-Book Comparison"
)

st.plotly_chart(fig_comps, use_container_width=True)
st.dataframe(comps, use_container_width=True)

# -----------------------------
# SECTION 4: Valuation Triangulation
# -----------------------------
st.header("4️⃣ Valuation Triangulation")

fig_val = px.bar(
    valuation,
    x="Method",
    y="Equity Value (₹ Cr)",
    text="Equity Value (₹ Cr)",
    title="Equity Valuation Range (₹ Cr)"
)

st.plotly_chart(fig_val, use_container_width=True)
st.dataframe(valuation, use_container_width=True)

# -----------------------------
# SECTION 5: DCF Assumptions
# -----------------------------
st.header("5️⃣ DCF Assumptions")

st.dataframe(assumptions, use_container_width=True)

st.info(
    "📌 **Managerial Interpretation:**\n"
    "- DCF captures intrinsic value\n"
    "- Comparable companies reflect market sentiment\n"
    "- Precedent transactions validate execution feasibility\n"
    "\nThis dashboard supports, but does not replace, investment banking judgment."
)

# Footer
st.markdown("---")
st.caption("Prepared for academic submission | Live dashboard hosted via Streamlit Cloud")
