import pandas as pd

# Load the local metadata.csv file
df = pd.read_csv("metadata.csv")

print("Full dataset shape:", df.shape)

# Take a sample of 200 rows
sample_df = df.sample(n=200, random_state=42)
print("Sample dataset shape:", sample_df.shape)

# Save to new CSV
sample_df.to_csv("metadata_sample_200.csv", index=False)
print("Saved metadata_sample_200.csv")
