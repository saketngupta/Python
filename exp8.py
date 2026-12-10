import pandas as pd
import matplotlib.pyplot as plt

sales_data = {
    "Product": ["Laptop", "Mobile", "Keyboard", "Mouse", "Monitor"],
    "Quantity": [10, 20, 15, 25, 8],
    "Price": [50000, 20000, 1000, 500, 12000]
}

df = pd.DataFrame(sales_data)
df["Total Sales"] = df["Quantity"] * df["Price"]

print("\nSales Data")
print(df)

overall_sales = df["Total Sales"].sum()
print("\nOverall Sales = ₹", overall_sales)

top_product = df.loc[df["Total Sales"].idxmax()]
print("\nTop Selling Product")
print("Product :", top_product["Product"])
print("Sales   : ₹", top_product["Total Sales"])

plt.figure(figsize=(8, 5))
plt.bar(df["Product"], df["Total Sales"])
plt.title("Product Wise Sales")
plt.xlabel("Products")
plt.ylabel("Total Sales (₹)")
plt.grid(axis="y")
plt.show()