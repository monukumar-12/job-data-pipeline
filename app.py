import pandas as pd
import streamlit as st
from sqlalchemy import create_engine

# DB connection
engine = create_engine("mysql+pymysql://root:paasword@localhost:3306/jobs_db")

# Load data
df = pd.read_sql("SELECT * FROM jobs_big", con=engine)

st.title("📊 Job Data Dashboard")

# Show data
st.subheader("Raw Data")
st.dataframe(df.head(50))

# Top jobs
st.subheader("Top Paying Jobs")
top_jobs = df.groupby("job_title")["salary"].mean().sort_values(ascending=False)
st.bar_chart(top_jobs)

# Skills demand
st.subheader("Skills Demand")
skills = df["skills"].value_counts()
st.bar_chart(skills)

# Location jobs
st.subheader("Jobs by Location")
loc = df["location"].value_counts()
st.bar_chart(loc)