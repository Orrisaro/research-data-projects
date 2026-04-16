import pandas as pd

df = pd.read_csv("data/participant_survey.csv")

cleaned_df = df.dropna(subset=["age"]).copy()
cleaned_df["age"] = pd.to_numeric(cleaned_df["age"], errors="coerce")
cleaned_df = cleaned_df.dropna(subset=["age"])

print("\n--- Survey Analysis ---")
print(f"Total participants: {len(cleaned_df)}")
print(f"Average age: {cleaned_df['age'].mean():.2f}")
print(cleaned_df["response"].value_counts())