import pandas as pd
from datetime import datetime

df = pd.read_csv("inventory.csv")
df["Expiry_Date"] = pd.to_datetime(df["Expiry_Date"])
today = pd.to_datetime("2025-12-05")

print("=== INVENTORY REPORT - Zawadi Mini Mart ===")
print(f"Date: {today.date()}")
print("")

df["Stock_Value_Buying"] = df["Quantity"] * df["Buying_Price"]
df["Stock_Value_Selling"] = df["Quantity"] * df["Selling_Price"]
df["Profit_If_Sold"] = df["Stock_Value_Selling"] - df["Stock_Value_Buying"]

print("--- 1. TOTAL STOCK VALUE ---")
print(f"Buying Value: KSh {df['Stock_Value_Buying'].sum():,}")
print(f"Selling Value: KSh {df['Stock_Value_Selling'].sum():,}")
print(f"Expected Profit: KSh {df['Profit_If_Sold'].sum():,}")
print("")

print("--- 2. LOW STOCK ALERT (Less than 10) ---")
low_stock = df[df["Quantity"] < 10]
if len(low_stock) == 0:
    print("No low stock. Good!")
else:
    for _, row in low_stock.iterrows():
        print(f"ORDER NOW: {row['Product']} - Only {row['Quantity']} left - Supplier: {row['Supplier']}")
print("")

print("--- 3. EXPIRY ALERT (Next 30 days) ---")
df["Days_To_Expiry"] = (df["Expiry_Date"] - today).dt.days
expiring = df[df["Days_To_Expiry"] <= 30].sort_values("Days_To_Expiry")
if len(expiring) == 0:
    print("No products expiring soon.")
else:
    for _, row in expiring.iterrows():
        print(f"URGENT: {row['Product']} expires in {row['Days_To_Expiry']} days ({row['Expiry_Date'].date()}) - Sell first!")
print("")

print("--- 4. STOCK BY CATEGORY ---")
by_cat = df.groupby("Category")["Stock_Value_Selling"].sum().sort_values(ascending=False)
print(by_cat)
print("")

df.to_excel("inventory-report.xlsx", index=False)
print("Saved: inventory-report.xlsx")
print("Done! Give this report to the shop owner every Monday.")
