import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research papers")

# Load dataset
df = pd.read_csv("metadata_sample.csv")

# Convert dates
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year

# Show dataset sample
st.subheader("Dataset Preview")
st.dataframe(df.head())

# Filter by year
years = df['year'].dropna().unique()
if len(years) > 0:
    year_range = st.slider("Select Year Range", int(min(years)), int(max(years)), (int(min(years)), int(max(years))))
    filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]
else:
    filtered_df = df

# Publications by year
if filtered_df['year'].notna().sum() > 0:
    st.subheader("Publications by Year")
    year_counts = filtered_df['year'].value_counts().sort_index()
    fig, ax = plt.subplots()
    sns.barplot(x=year_counts.index, y=year_counts.values, ax=ax)
    st.pyplot(fig)

# Top journals
if 'journal' in filtered_df.columns:
    st.subheader("Top Journals")
    top_journals = filtered_df['journal'].value_counts().head(10)
    fig, ax = plt.subplots()
    sns.barplot(y=top_journals.index, x=top_journals.values, ax=ax)
    st.pyplot(fig)
