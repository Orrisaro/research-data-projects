import pandas as pd

df = pd.read_csv("data/messy_study_data.csv")

df["name"] = df["name"].str.strip().str.title()
df["response"] = df["response"].str.strip().str.lower()

df["response"] = df["response"].replace({
    "yes": "Yes",
    "no": "No"
})

df["age"] = df["age"].fillna("Unknown")

df = df.drop_duplicates()

df.to_csv("data/cleaned_study_data.csv", index=False)

print("\n--- Cleaned Data ---")
print(df)