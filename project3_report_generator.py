import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/participant_survey.csv")

df["age"] = pd.to_numeric(df["age"], errors="coerce")
df = df.dropna(subset=["age"]).copy()

print("\n--- Report ---")
print(f"Participants: {len(df)}")
print(f"Average age: {df['age'].mean():.2f}")

df["response"].value_counts().plot(kind="bar")
plt.title("Response Distribution")
plt.xlabel("Response")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("data/response_chart.png")
plt.close()

df["age"].plot(kind="hist", bins=5)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("data/age_chart.png")
plt.close()

print("Charts saved in /data folder")