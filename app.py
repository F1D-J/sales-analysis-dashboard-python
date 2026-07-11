import os
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter
from matplotlib.gridspec import GridSpec

print("=" * 60)
print("SALES ANALYSIS PROJECT")
print("=" * 60)

df = pd.read_csv("Product-Sales-Region.csv")

print("\nDataset Loaded Successfully.")

df["OrderDate"] = pd.to_datetime(df["OrderDate"])
df["MonthYear"] = df["OrderDate"].dt.to_period("M")

print("\nDataset Summary")
print("-" * 30)

print(f"Rows    : {len(df)}")
print(f"Columns : {len(df.columns)}")

print("\nMissing Values")

print(df.isnull().sum())

#====SALES BY REGION CODE====

print("\n" + "=" * 60)
print("BUSINESS QUESTION 1 : SALES BY REGION")
print("=" * 60)

region_sales = (
    df.groupby("Region")["TotalPrice"]
      .sum()
      .sort_values(ascending=False)
)

print(region_sales)

print("\nBusiness Insight:")
print(f"{region_sales.index[0]} is the highest revenue-generating region.")

os.makedirs("charts", exist_ok=True)

fig, ax = plt.subplots(figsize=(9,6))

bars = ax.bar(
    region_sales.index,
    region_sales.values,
    color="royalblue",
    edgecolor="black"
)

ax.set_title("Revenue by Region", fontsize=16, fontweight="bold")
ax.set_xlabel("Region")
ax.set_ylabel("Revenue ($)")

ax.yaxis.set_major_formatter(
    StrMethodFormatter("${x:,.0f}")
)

ax.grid(axis="y", alpha=0.3)


for bar in bars:
    height = bar.get_height()

    ax.text(
        bar.get_x() + bar.get_width()/2,
        height,
        f"${height:,.0f}",
        ha="center",
        va="bottom",
        fontsize=9
    )

plt.tight_layout()

plt.savefig(
    "charts/region_sales.png",
    dpi=300,
    bbox_inches="tight"
)

print("Region chart finished.")
plt.show()

#===Product Chart code.====


print("\n" + "=" * 60)
print("BUSINESS QUESTION 2 : SALES BY PRODUCT")
print("=" * 60)

product_sales = (
    df.groupby("Product")["TotalPrice"]
      .sum()
      .sort_values(ascending=False)
)

print(product_sales)

print("\nBusiness Insight:")
print(f"{product_sales.index[0]} is the highest revenue-generating product.")

fig, ax = plt.subplots(figsize=(9,6))

bars = ax.bar(
    product_sales.index,
    product_sales.values,
    color="steelblue",
    edgecolor="black"
)

ax.set_title("Revenue by Product", fontsize=16, fontweight="bold")
ax.set_xlabel("Product")
ax.set_ylabel("Revenue ($)")

ax.yaxis.set_major_formatter(
    StrMethodFormatter("${x:,.0f}")
)

ax.grid(axis="y", alpha=0.3)

for bar in bars:
    height = bar.get_height()

    ax.text(
        bar.get_x() + bar.get_width()/2,
        height,
        f"${height:,.0f}",
        ha="center",
        va="bottom",
        fontsize=9
    )

plt.tight_layout()

plt.savefig(
    "charts/product_sales.png",
    dpi=300,
    bbox_inches="tight"
)

print("Product chart finished.")
plt.show()   

#===Monthly Sales Trend Code.====

print("\n" + "=" * 60)
print("BUSINESS QUESTION 3 : MONTHLY SALES TREND")
print("=" * 60)

monthly_sales = (
    df.groupby("MonthYear")["TotalPrice"]
      .sum()
)

print(monthly_sales)

print("\nBusiness Insight:")
print(
    f"Highest monthly revenue: "
    f"${monthly_sales.max():,.0f}"
)

fig, ax = plt.subplots(figsize=(10, 6))

ax.plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker="o",
    linewidth=3,
    color="royalblue"
)

ax.set_title(
    "Monthly Sales Trend",
    fontsize=16,
    fontweight="bold"
)

ax.set_xlabel("Month")
ax.set_ylabel("Revenue ($)")

ax.yaxis.set_major_formatter(
    StrMethodFormatter("${x:,.0f}")
)

ax.grid(alpha=0.3)

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    "charts/monthly_sales.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Monthly chart finished.")

#===Sales by Payment Method Code.====

print("\n" + "=" * 60)
print("BUSINESS QUESTION 4 : SALES BY PAYMENT METHOD")
print("=" * 60)

payment_sales = (
    df.groupby("PaymentMethod")["TotalPrice"]
      .sum()
      .sort_values(ascending=False)
)

print(payment_sales)

print("\nBusiness Insight:")
print(
    f"{payment_sales.index[0]} is the most preferred payment method."
)

fig, ax = plt.subplots(figsize=(9, 6))

bars = ax.bar(
    payment_sales.index,
    payment_sales.values,
    color="seagreen",
    edgecolor="black"
)

ax.set_title("Revenue by Payment Method", fontsize=16, fontweight="bold")
ax.set_xlabel("Payment Method")
ax.set_ylabel("Revenue ($)")

ax.yaxis.set_major_formatter(
    StrMethodFormatter("${x:,.0f}")
)

ax.grid(axis="y", alpha=0.3)

for bar in bars:
    height = bar.get_height()

    ax.text(
        bar.get_x() + bar.get_width()/2,
        height,
        f"${height:,.0f}",
        ha="center",
        va="bottom",
        fontsize=9
    )

plt.tight_layout()

plt.savefig(
    "charts/payment_sales.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Payment Method chart finished.")


#===Top 10 Salespersons Code.====

print("\n" + "=" * 60)
print("BUSINESS QUESTION 5 : TOP 10 SALESPERSONS")
print("=" * 60)

salesperson_sales = (
    df.groupby("Salesperson")["TotalPrice"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print(salesperson_sales)

print("\nBusiness Insight:")
print(
    f"{salesperson_sales.index[0]} generated the highest revenue."
)

fig, ax = plt.subplots(figsize=(10, 6))

bars = ax.barh(
    salesperson_sales.index,
    salesperson_sales.values,
    color="mediumpurple",
    edgecolor="black"
)

ax.set_title(
    "Top 10 Salespersons by Revenue",
    fontsize=16,
    fontweight="bold"
)

ax.set_xlabel("Revenue ($)")
ax.set_ylabel("Salesperson")

ax.xaxis.set_major_formatter(
    StrMethodFormatter("${x:,.0f}")
)

ax.grid(axis="x", alpha=0.3)

ax.invert_yaxis()

for bar in bars:
    width = bar.get_width()

    ax.text(
        width,
        bar.get_y() + bar.get_height()/2,
        f" ${width:,.0f}",
        va="center",
        fontsize=9
    )

plt.tight_layout()

plt.savefig(
    "charts/salesperson_sales.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Salesperson chart finished.")
  
#===Customer Type Analysis Code.====

print("\n" + "=" * 60)
print("BUSINESS QUESTION 6 : CUSTOMER TYPE ANALYSIS")
print("=" * 60)

customer_sales = (
    df.groupby("CustomerType")["TotalPrice"]
      .sum()
      .sort_values(ascending=False)
)

print(customer_sales)

print("\nBusiness Insight:")
print(
    f"{customer_sales.index[0]} customers generated the highest revenue."
)

fig, ax = plt.subplots(figsize=(8,6))

bars = ax.bar(
    customer_sales.index,
    customer_sales.values,
    color="darkorange",
    edgecolor="black"
)

ax.set_title(
    "Revenue by Customer Type",
    fontsize=16,
    fontweight="bold"
)

ax.set_xlabel("Customer Type")
ax.set_ylabel("Revenue ($)")

ax.yaxis.set_major_formatter(
    StrMethodFormatter("${x:,.0f}")
)

ax.grid(axis="y", alpha=0.3)

for bar in bars:
    height = bar.get_height()

    ax.text(
        bar.get_x() + bar.get_width()/2,
        height,
        f"${height:,.0f}",
        ha="center",
        va="bottom",
        fontsize=9
    )

plt.tight_layout()

plt.savefig(
    "charts/customer_type_sales.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Customer Type chart finished.")

#===Return Analysis Code.====

print("\n" + "=" * 60)
print("BUSINESS QUESTION 7 : RETURN ANALYSIS")
print("=" * 60)

return_sales = (
    df.groupby("Returned")["TotalPrice"]
      .sum()
)

print(return_sales)

print("\nBusiness Insight:")

returned_percent = df["Returned"].mean() * 100

print(f"{returned_percent:.2f}% of all orders were returned.")

fig, ax = plt.subplots(figsize=(8,6))

colors = ["seagreen", "crimson"]

wedges, texts, autotexts = ax.pie(
    return_sales,
    labels=return_sales.index,
    autopct="%1.1f%%",
    startangle=90,
    colors=colors,
    textprops={"fontsize":12}
)

ax.set_title(
    "Revenue Distribution by Returned Orders",
    fontsize=16,
    fontweight="bold"
)

plt.tight_layout()

plt.savefig(
    "charts/return_analysis.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Return Analysis chart finished.")

##===End of Analysis===##

