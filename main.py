import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from decimal import Decimal

n = int(input())
records = []

for i in range(n):
    product, category, quantity, price = input().split()
    records.append([
        product, category, int(quantity), Decimal(price)
    ])

df = pd.DataFrame(records, columns=[
    "Product", "Category", "Quantity", "Price"
])

df["Revenue"] = df["Quantity"] * df["Price"]

total = df["Revenue"].sum()

products = df.groupby("Product")["Revenue"].sum()
top_product = products[products == products.max()].index[0]

categories = df.groupby("Category")["Revenue"].sum()

print(f"Total Revenue: {total:.2f}")
print(f"Top Product: {top_product} {products[top_product]:.2f}")

print("Category-wise Revenue:")

for category, revenue in categories.items():
    print(f"{category}: {revenue:.2f}")

report = categories.reset_index()
report["Revenue"] = report["Revenue"].map(lambda x: f"{x:.2f}")
report.to_csv("category_report.csv", index=False)

plt.figure(figsize=(8, 5))
sns.barplot(
    x=categories.index.tolist(),
    y=categories.astype(float).tolist(),
    saturation=1
)

plt.title("Category-wise Sales Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("category_sales.png")
plt.close()
