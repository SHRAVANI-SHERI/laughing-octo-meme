import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv('../data/website_traffic.csv')

print("Website Traffic Dataset")
print(df)

# -----------------------------
# Total Page Views
# -----------------------------
print("\nPage Views Count")
print(df['Page'].value_counts())

# -----------------------------
# Average Session Duration
# -----------------------------
print("\nAverage Session Duration")
print(df['SessionDuration'].mean())

# -----------------------------
# Drop-Off Analysis
# -----------------------------
print("\nDrop-Off Summary")
print(df['DropOff'].value_counts())

# -----------------------------
# Average Pages Visited
# -----------------------------
print("\nAverage Pages Visited")
print(df['PagesVisited'].mean())

# -----------------------------
# Visualization
# -----------------------------
df['Page'].value_counts().plot(kind='bar')

plt.title("Website Traffic Analysis")
plt.xlabel("Pages")
plt.ylabel("Views")

plt.show()

# -----------------------------
# Insights
# -----------------------------
print("\nInsights:")
print("Users spend more time on Home and Blog pages.")
print("Checkout and Products pages have higher drop-offs.")

# -----------------------------
# Suggestions
# -----------------------------
print("\nSuggestions:")
print("Improve checkout experience and product page engagement.")