import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("books_data_full.csv")

# ---------------- BASIC CHECKS ---------------- #

print("Shape of dataset:", df.shape)
print("\nDataset Info:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())

# ---------------- DATA CLEANING ---------------- #

# Clean availability text
df["Availability"] = df["Availability"].str.replace("\n", "").str.strip()

# Check unique availability values
print("\nAvailability Categories:")
print(df["Availability"].value_counts())

# ---------------- QUESTIONS FOR EDA ---------------- #
"""
1. What is the distribution of book prices?
2. Are most books affordable or expensive?
3. Which price range has maximum books?
4. How many books are in stock?
5. Are prices consistent across pages?
"""

# ---------------- VISUALIZATION ---------------- #

# 1️⃣ Price Distribution
plt.figure()
sns.histplot(df["Price_GBP"], bins=20)
plt.title("Distribution of Book Prices")
plt.xlabel("Price (GBP)")
plt.ylabel("Count")
plt.show()

# 2️⃣ Boxplot for Outliers
plt.figure()
sns.boxplot(x=df["Price_GBP"])
plt.title("Price Outliers Detection")
plt.xlabel("Price (GBP)")
plt.show()

# 3️⃣ Availability Count
plt.figure()
sns.countplot(y="Availability", data=df)
plt.title("Book Availability Status")
plt.xlabel("Count")
plt.ylabel("Availability")
plt.show()

# 4️⃣ Average Price per Page
page_price = df.groupby("Page")["Price_GBP"].mean().reset_index()

plt.figure()
sns.lineplot(x="Page", y="Price_GBP", data=page_price)
plt.title("Average Book Price per Page")
plt.xlabel("Page Number")
plt.ylabel("Average Price (GBP)")
plt.show()

# 5️⃣ Top 10 Most Expensive Books
top_expensive = df.sort_values(by="Price_GBP", ascending=False).head(10)

plt.figure()
sns.barplot(x="Price_GBP", y="Title", data=top_expensive)
plt.title("Top 10 Most Expensive Books")
plt.xlabel("Price (GBP)")
plt.ylabel("Book Title")
plt.show()
