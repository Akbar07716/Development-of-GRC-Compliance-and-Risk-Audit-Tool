import pandas as pd

# Simulated company controls
data = {
    "Control": [
        "Password Policy",
        "Multi-Factor Authentication",
        "Firewall Enabled",
        "Data Encryption",
        "Access Control",
        "Security Awareness Training"
    ],
    "Implemented": [1, 0, 1, 0, 1, 0],  # 1 = Yes, 0 = No
    "Risk Weight": [5, 5, 4, 5, 4, 3]
}

df = pd.DataFrame(data)

# Calculate risk exposure
df["Risk Score"] = df["Risk Weight"] * (1 - df["Implemented"])

# Categorize risk
def categorize(score):
    if score >= 4:
        return "High"
    elif score >= 2:
        return "Medium"
    else:
        return "Low"

df["Risk Level"] = df["Risk Score"].apply(categorize)

# Recommendations
def recommendation(row):
    if row["Implemented"] == 0:
        return f"Implement {row['Control']}"
    return "Compliant"

df["Recommendation"] = df.apply(recommendation, axis=1)

# Summary metrics
total_risk = df["Risk Score"].sum()
high_risks = len(df[df["Risk Level"] == "High"])

print("\n=== GRC Compliance Audit Report ===\n")
print(df)

print("\n--- Summary ---")
print(f"Total Risk Exposure: {total_risk}")
print(f"High Risk Controls: {high_risks}")
import matplotlib.pyplot as plt

plt.figure(figsize=(8,5))
plt.bar(df["Control"], df["Risk Score"])
plt.xticks(rotation=45)
plt.title("Risk Exposure by Control")
plt.xlabel("Controls")
plt.ylabel("Risk Score")
plt.tight_layout()
plt.show()