import pandas as pd

# Load dataset
df = pd.read_csv("data/phishing_urls.csv")

# Show first 5 rows
print(df.head())

# Show column names
print("\nColumns:", df.columns)

# Show count of each label
print("\nLabel distribution:")
print(df['Label'].value_counts())
