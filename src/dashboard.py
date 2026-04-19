import streamlit as st
import pandas as pd
import sys
import os

# Fix imports (important)
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from config import RAW_DATA_PATH, PROCESSED_DATA_PATH
from data_cleaning import clean_data
from analysis import get_summary

# Load data
df = clean_data(RAW_DATA_PATH, PROCESSED_DATA_PATH)

# App title
st.title("📊 Poll Results Visualizer")

# =======================
# 🔍 SUMMARY (KPI CARDS)
# =======================
summary = get_summary(df)

st.subheader("🔍 Key Insights")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Responses", summary["total_responses"])
col2.metric("Avg Study Hours", summary["avg_study_hours"])
col3.metric("Top Learning Mode", summary["most_common_learning"])
col4.metric("High Satisfaction (%)", summary["high_satisfaction_ratio"])

# =======================
# 📊 FILTERS
# =======================
st.markdown("---")
st.subheader("📊 Filters")

gender = st.selectbox("Select Gender", df["Gender"].unique())

filtered_df = df[df["Gender"] == gender]

# =======================
# 📋 DATA VIEW
# =======================
st.markdown("---")
st.subheader("📋 Filtered Data")

st.dataframe(filtered_df, use_container_width=True)

# =======================
# 📈 VISUALIZATIONS
# =======================
st.markdown("---")
st.subheader("📈 Analysis")

# Bar Chart
st.write("### Learning Preference Distribution")
st.bar_chart(filtered_df["Preferred_Learning"].value_counts())

# Boxplot
st.write("### Study Hours vs Satisfaction")

import seaborn as sns
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
sns.boxplot(x="Satisfaction", y="Study_Hours", data=filtered_df, ax=ax)
st.pyplot(fig)

# =======================
# 🧠 SMART INSIGHTS
# =======================
st.markdown("---")
st.subheader("🧠 Key Insights (Auto Generated)")

if summary["avg_study_hours"] > 5:
    st.write("Students are investing significant time in studying.")

if summary["most_common_learning"] == "Offline":
    st.write("Offline learning is the dominant mode among students.")

if summary["high_satisfaction_ratio"] < 40:
    st.write("⚠️ Satisfaction levels are relatively low.")