import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load sample dataset
df = pd.read_csv("metadata_sample.csv")

print("Dataset shape:", df.shape)
print(df.info())
print(df.head())

# Convert publish_time to datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year

# Publications by year
if df['year'].notna().sum() > 0:
    year_counts = df['year'].value_counts().sort_index()
    plt.figure(figsize=(8, 5))
    sns.barplot(x=year_counts.index, y=year_counts.values)
    plt.title("Publications by Year")
    plt.xlabel("Year")
    plt.ylabel("Number of Papers")
    plt.show()

# Top journals
if 'journal' in df.columns:
    top_journals = df['journal'].value_counts().head(10)
    plt.figure(figsize=(10, 6))
    sns.barplot(y=top_journals.index, x=top_journals.values)
    plt.title("Top 10 Journals")
    plt.xlabel("Number of Papers")
    plt.ylabel("Journal")
    plt.show()
