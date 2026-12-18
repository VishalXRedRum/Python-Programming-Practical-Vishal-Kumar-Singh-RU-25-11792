# Name: Vishal Kumar Singh  Roll No: RU-25-11792  Unit: 5  Question: 5.3
# Executive business analytics dashboard

import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "Revenue": [100, 120, 110, 140, 150, 160, 170, 180, 190, 200, 210, 220],
    "Expenses": [70, 80, 75, 90, 95, 100, 110, 115, 120, 130, 135, 140],
    "Ad_Spend": [10, 15, 12, 18, 20, 22, 25, 28, 30, 32, 35, 40],
    "Category_A": [30, 35, 32, 40, 42, 45, 48, 50, 53, 55, 58, 60],
    "Category_B": [20, 25, 23, 30, 33, 35, 37, 40, 42, 45, 48, 50],
    "Order_Value": [40, 45, 42, 50, 55, 58, 60, 62, 65, 70, 72, 75]
})
df["Profit"] = df["Revenue"] - df["Expenses"]
df["Category_Total"] = df["Category_A"] + df["Category_B"]

fig, axes = plt.subplots(2, 2, figsize=(11, 8))

axes[0, 0].plot(df["Month"], df["Revenue"], marker="o", label="Revenue")
axes[0, 0].plot(df["Month"], df["Expenses"], marker="o", label="Expenses")
axes[0, 0].set_title("Monthly Revenue vs Expenses")
axes[0, 0].legend()
axes[0, 0].tick_params(axis="x", rotation=45)

axes[0, 1].scatter(df["Ad_Spend"], df["Profit"], label="Monthly data")
axes[0, 1].set_title("Advertising Spend vs Profit")
axes[0, 1].set_xlabel("Ad spend")
axes[0, 1].set_ylabel("Profit")
axes[0, 1].legend()

axes[1, 0].bar(["Category A", "Category B"], [df["Category_A"].sum(), df["Category_B"].sum()],
               label="Sales")
axes[1, 0].set_title("Category-wise Sales")
axes[1, 0].legend()

axes[1, 1].hist(df["Order_Value"], bins=5, edgecolor="black", label="Orders")
axes[1, 1].set_title("Order Value Distribution")
axes[1, 1].legend()

fig.suptitle("Executive Business Analytics Dashboard")
fig.tight_layout()
fig.savefig("dashboard.png", dpi=300)
plt.show()
