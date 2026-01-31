import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create output directory if not exists
os.makedirs("outputs/charts", exist_ok=True)

# Load dataset
df = pd.read_csv("books_data_full.csv")

# Clean availability
df["Availability"] = df["Availability"].str.replace("\n", "").str.strip()

# ---------------- 1. PRICE DISTRIBUTION ---------------- #
plt.figure(figsize=(8,5))
sns.histplot(df["Price_GBP"], bins=20)
plt.title("Distribution of Book Prices")
plt.xlabel("Price (GBP)")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("outputs/charts/price_distribution.png")
plt.close()

# ---------------- 2. PRICE BOXPLOT ---------------- #
plt.figure(figsize=(8,4))
sns.boxplot(x=df["Price_GBP"])
plt.title("Book Price Outliers")
plt.xlabel("Price (GBP)")
plt.tight_layout()
plt.savefig("outputs/charts/price_boxplot.png")
plt.close()

# ---------------- 3. AVAILABILITY COUNT ---------------- #
plt.figure(figsize=(6,4))
sns.countplot(y="Availability", data=df)
plt.title("Book Availability Status")
plt.xlabel("Count")
plt.ylabel("Availability")
plt.tight_layout()
plt.savefig("outputs/charts/availability_count.png")
plt.close()

# ---------------- 4. AVG PRICE PER PAGE ---------------- #
page_avg = df.groupby("Page")["Price_GBP"].mean().reset_index()

plt.figure(figsize=(8,5))
sns.lineplot(x="Page", y="Price_GBP", data=page_avg)
plt.title("Average Book Price per Page")
plt.xlabel("Page Number")
plt.ylabel("Average Price (GBP)")
plt.tight_layout()
plt.savefig("outputs/charts/avg_price_per_page.png")
plt.close()

# ---------------- 5. TOP 10 EXPENSIVE BOOKS ---------------- #
top_books = df.sort_values(by="Price_GBP", ascending=False).head(10)

plt.figure(figsize=(8,6))
sns.barplot(x="Price_GBP", y="Title", data=top_books)
plt.title("Top 10 Most Expensive Books")
plt.xlabel("Price (GBP)")
plt.ylabel("Book Title")
plt.tight_layout()
plt.savefig("outputs/charts/top_10_expensive_books.png")
plt.close()

print("✅ All visualizations saved successfully in outputs/charts/")
