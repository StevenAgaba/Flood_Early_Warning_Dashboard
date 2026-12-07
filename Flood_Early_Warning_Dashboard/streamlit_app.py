"""
Flood Early Warning and Anticipatory Action Dashboard

This Streamlit application provides an interactive interface
for flood monitoring, risk prediction, visualisation, and
preparedness planning for Ntoroko District, Uganda.

Author: Steven Agaba
Programme: MSc Data Science and Analytics
Course Exam: CSC8101 - Object Oriented Programming with Python
"""
import os
import sys
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================================
# PROJECT CONFIGURATION
# ==========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.join(BASE_DIR, "src")

sys.path.append(SRC_DIR)

from dashboard_manager import DashboardManager

# ==========================================================
# PAGE SETTINGS
# ==========================================================

st.set_page_config(
    page_title="Flood Early Warning Dashboard",
    page_icon="🌊",
    layout="wide"
)

# ==========================================================
# CUSTOM STYLING
# ==========================================================

st.markdown("""
<style>
.main {
    background-color: #f5f9fc;
}

.dashboard-title {
    text-align:center;
    color:#005792;
    font-size:64px;
    font-weight:800;
}

.dashboard-subtitle {
    text-align:center;
    color:#4d4d4d;
    font-size:72px;
}

.footer {
    text-align:center;
    color:gray;
    font-size:14px;
}
</style>
""", unsafe_allow_html=True)

# ==========================================================
# HEADER
# ==========================================================

st.markdown(
    """
    <h1 style='text-align:center;
               color:#005792;
               font-size:50px;
               font-weight:800;'>
        🌊 Flood Early Warning and Anticipatory Action Dashboard
    </h1>
    """,
    unsafe_allow_html=True
)
st.markdown(
    """
    <h3 style='text-align:center;
               color:#555555;'>
        Ntoroko District, Uganda
    </h3>
    """,
    unsafe_allow_html=True
)
st.markdown("---")

# ==========================================================
# SIDEBAR
# ==========================================================

st.sidebar.image(
    "https://img.icons8.com/color/96/floods.png",
    width=100
)

st.sidebar.title("Flood Monitoring")

st.sidebar.markdown(
    "Adjust indicator values to simulate flood conditions."
)

rainfall = st.sidebar.slider(
    "Rainfall (mm)",
    min_value=0,
    max_value=300,
    value=120
)

river_level = st.sidebar.slider(
    "River Level (m)",
    min_value=0,
    max_value=10,
    value=5
)

# ==========================================================
# CURRENT RISK ASSESSMENT
# ==========================================================

manager = DashboardManager()

score, risk, alert = manager.run_assessment(
    rainfall,
    river_level
)

st.subheader("Current Flood Risk Assessment")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="Risk Score",
        value=round(score, 2)
    )

with col2:
    st.metric(
        label="Risk Level",
        value=risk
    )

with col3:
    st.metric(
        label="River Level",
        value=f"{river_level} m"
    )

# ==========================================================
# ALERT SECTION
# ==========================================================

st.subheader("Preparedness Recommendation")

if risk == "Low":
    st.success(f"✅ {alert}")

elif risk == "Moderate":
    st.warning(f"⚠️ {alert}")

elif risk == "High":
    st.error(f"🚨 {alert}")

else:
    st.error(f"🆘 {alert}")

# ==========================================================
# DATA UPLOAD
# ==========================================================

st.markdown("---")
st.subheader("Flood Dataset")

default_file = os.path.join(
    BASE_DIR,
    "data",
    "flood_data.csv"
)

uploaded_file = st.file_uploader(
    "Upload Flood Dataset",
    type=["csv"]
)

try:

    if uploaded_file is not None:
        data = pd.read_csv(uploaded_file)

        st.success(
            "Custom dataset loaded successfully."
        )

    else:
        data = pd.read_csv(default_file)

except Exception as e:

    st.error(
        f"Error loading dataset: {e}"
    )

    st.stop()

    st.success(
        "Custom dataset loaded successfully."
    )

else:
    data = pd.read_csv(default_file)

st.dataframe(
    data,
    use_container_width=True
)

# ==========================================================
# PROCESS DATASET
# ==========================================================

results = []

for index, row in data.iterrows():

    score_value, risk_value, alert_value = (
        manager.run_assessment(
            row["Rainfall"],
            row["RiverLevel"]
        )
    )

    results.append({

        "Date": row["Date"],

        "Rainfall": row["Rainfall"],

        "RiverLevel": row["RiverLevel"],

        "RiskScore": score_value,

        "RiskLevel": risk_value,

        "Alert": alert_value
    })

results_df = pd.DataFrame(results)

# ==========================================================
# RESULTS TABLE
# ==========================================================

st.markdown("---")
st.subheader("Risk Assessment Results")

st.dataframe(
    results_df,
    use_container_width=True
)

# ==========================================================
# DOWNLOAD RESULTS
# ==========================================================

csv_data = results_df.to_csv(index=False)

st.download_button(
    label="📥 Download Risk Assessment Results",
    data=csv_data,
    file_name="flood_risk_results.csv",
    mime="text/csv"
)

# ==========================================================
# SUMMARY KPIs
# ==========================================================

st.markdown("---")
st.subheader("Summary Statistics")

k1, k2, k3 = st.columns(3)

with k1:
    st.metric(
        "Average Rainfall",
        round(results_df["Rainfall"].mean(), 2)
    )

with k2:
    st.metric(
        "Average River Level",
        round(results_df["RiverLevel"].mean(), 2)
    )

with k3:
    st.metric(
        "Maximum Risk Score",
        round(results_df["RiskScore"].max(), 2)
    )

# ==========================================================
# VISUALISATIONS
# ==========================================================

st.markdown("---")
st.subheader("Flood Analytics")

left_col, right_col = st.columns(2)

# ----------------------------------------------------------
# Rainfall Trend
# ----------------------------------------------------------

with left_col:

    fig1, ax1 = plt.subplots(figsize=(6, 4))

    ax1.plot(
        data["Date"],
        data["Rainfall"],
        marker="o",
        linewidth=2
    )

    ax1.set_title("Rainfall Trend")
    ax1.set_xlabel("Date")
    ax1.set_ylabel("Rainfall (mm)")

    plt.xticks(rotation=45)

    st.pyplot(fig1)

# ----------------------------------------------------------
# River Level Trend
# ----------------------------------------------------------

with right_col:

    fig2, ax2 = plt.subplots(figsize=(6, 4))

    ax2.plot(
        data["Date"],
        data["RiverLevel"],
        marker="o",
        color="green",
        linewidth=2
    )

    ax2.set_title("River Level Trend")
    ax2.set_xlabel("Date")
    ax2.set_ylabel("River Level (m)")

    plt.xticks(rotation=45)

    st.pyplot(fig2)

# ==========================================================
# RISK DISTRIBUTION
# ==========================================================

st.markdown("---")
st.subheader("Risk Distribution")

risk_counts = results_df["RiskLevel"].value_counts()

fig3, ax3 = plt.subplots(figsize=(7, 5))

risk_counts.plot(
    kind="pie",
    autopct="%1.1f%%",
    ax=ax3
)

ax3.set_ylabel("")

st.pyplot(fig3)

# ==========================================================
# DESCRIPTIVE STATISTICS
# ==========================================================

st.subheader("Descriptive Statistics")

st.dataframe(

    results_df[
        [
            "Rainfall",
            "RiverLevel",
            "RiskScore"
        ]
    ].describe(),

    use_container_width=True
)

# ==========================================================
# FOOTER
# ==========================================================

st.markdown("---")

st.markdown(
    """
    <div class='footer'>
    Agaba Steven RegNo.S26M19/002<br>
    MSc Data Science and Analytics Exam Project<br>
    Flood Early Warning and Anticipatory Action Decision Support System<br>
    Developed using Python, Streamlit and Object-Oriented Programming
    </div>
    """,
    unsafe_allow_html=True
)