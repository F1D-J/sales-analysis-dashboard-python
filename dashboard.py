import os
import pandas as pd
import matplotlib.pyplot as plt

from matplotlib.gridspec import GridSpec
from matplotlib.ticker import StrMethodFormatter

plt.style.use("default")

os.makedirs("charts", exist_ok=True)

df = pd.read_csv("Product-Sales-Region.csv")

df["OrderDate"] = pd.to_datetime(df["OrderDate"])
df["MonthYear"] = df["OrderDate"].dt.to_period("M")

region_sales = (
    df.groupby("Region")["TotalPrice"]
      .sum()
      .sort_values(ascending=False)
)

product_sales = (
    df.groupby("Product")["TotalPrice"]
      .sum()
      .sort_values(ascending=False)
)

monthly_sales = (
    df.groupby("MonthYear")["TotalPrice"]
      .sum()
)

payment_sales = (
    df.groupby("PaymentMethod")["TotalPrice"]
      .sum()
      .sort_values(ascending=False)
)

salesperson_sales = (
    df.groupby("Salesperson")["TotalPrice"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

customer_sales = (
    df.groupby("CustomerType")["TotalPrice"]
      .sum()
      .sort_values(ascending=False)
)

return_sales = (
    df.groupby("Returned")["TotalPrice"]
      .sum()
)

total_revenue = df["TotalPrice"].sum()
total_orders = len(df)
average_order = df["TotalPrice"].mean()
best_region = region_sales.idxmax()
return_rate = df["Returned"].mean() * 100

fig = plt.figure(figsize=(20, 13), facecolor="#F8FAFC")

gs = GridSpec(
    4,
    2,
    figure=fig,
    height_ratios=[0.8, 3.2, 3.4, 3.2],
    hspace=0.65,
    wspace=0.25
)

fig.suptitle(
    "Sales Analysis Dashboard",
    fontsize=26,
    fontweight="bold",
    color="#1F2937"
)


ax_kpi = fig.add_subplot(gs[0, :])
ax_kpi.axis("off")

cards = [
    ("Revenue", f"${total_revenue:,.0f}", "#DBEAFE"),
    ("Orders", f"{total_orders}", "#DCFCE7"),
    ("Avg Order", f"${average_order:,.0f}", "#FEF3C7"),
    ("Best Region", best_region, "#FCE7F3"),
    ("Return %", f"{return_rate:.1f}%", "#EDE9FE")
]

positions = [0.05, 0.26, 0.47, 0.68, 0.89]

for (title, value, color), x in zip(cards, positions):

    ax_kpi.text(
        x,
        0.5,
        f"{title}\n{value}",
        ha="center",
        va="center",
        fontsize=13,
        fontweight="bold",
        bbox=dict(
            boxstyle="round,pad=0.7",
            facecolor=color,
            edgecolor="none"
        )
    )


ax1 = fig.add_subplot(gs[1, 0])

bars = ax1.bar(
    region_sales.index,
    region_sales.values,
    color="#60A5FA",
    edgecolor="white",
    linewidth=2
)

ax1.set_title("Revenue by Region", fontsize=14, fontweight="bold")
ax1.set_ylabel("Revenue ($)")
ax1.yaxis.set_major_formatter(StrMethodFormatter("${x:,.0f}"))
ax1.grid(axis="y", alpha=0.2)
ax1.set_facecolor("white")

for bar in bars:
    h = bar.get_height()
    ax1.text(
        bar.get_x() + bar.get_width()/2,
        h,
        f"{h/1000:.0f}K",
        ha="center",
        va="bottom",
        fontsize=9
    )

#  Product chart 

ax2 = fig.add_subplot(gs[1, 1])

bars = ax2.bar(
    product_sales.index,
    product_sales.values,
    color="#34D399",
    edgecolor="white",
    linewidth=2
)

ax2.set_title(
    "Revenue by Product",
    fontsize=14,
    fontweight="bold"
)

ax2.set_ylabel("Revenue")

ax2.yaxis.set_major_formatter(
    StrMethodFormatter("${x:,.0f}")
)

ax2.grid(axis="y", alpha=0.2)

ax2.set_facecolor("white")



for bar in bars:

    height = bar.get_height()

    ax2.text(
        bar.get_x() + bar.get_width()/2,
        height,
        f"{height/1000:.0f}K",
        ha="center",
        va="bottom",
        fontsize=9
    )


# Monthly Sales Trend


ax3 = fig.add_subplot(gs[2, 0])

ax3.plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    color="#3B82F6",
    linewidth=3,
    marker="o",
    markersize=6
)

ax3.set_title(
    "Monthly Sales Trend",
    fontsize=14,
    fontweight="bold"
)

ax3.set_ylabel("Revenue")

ax3.yaxis.set_major_formatter(
    StrMethodFormatter("${x:,.0f}")
)

ax3.grid(alpha=0.25)

plt.setp(
    ax3.get_xticklabels(),
    rotation=45
)

ax3.set_facecolor("white")

ticks = range(0, len(monthly_sales), 3)

ax3.set_xticks(ticks)

ax3.set_xticklabels(
    monthly_sales.index.astype(str)[::3],
    rotation=30
)



# Payment Method


ax4 = fig.add_subplot(gs[2, 1])

bars = ax4.bar(
    payment_sales.index,
    payment_sales.values,
    color="#F59E0B",
    edgecolor="white",
    linewidth=2
)

ax4.set_title(
    "Revenue by Payment Method",
    fontsize=14,
    fontweight="bold"
)

ax4.set_ylabel("Revenue")

ax4.yaxis.set_major_formatter(
    StrMethodFormatter("${x:,.0f}")
)

ax4.grid(axis="y", alpha=0.25)

ax4.set_facecolor("white")

for bar in bars:

    h = bar.get_height()

    ax4.text(
        bar.get_x() + bar.get_width()/2,
        h,
        f"{h/1000:.0f}K",
        ha="center",
        va="bottom",
        fontsize=8
    )


# Top Salespersons


ax5 = fig.add_subplot(gs[3, 0])

bars = ax5.barh(
    salesperson_sales.index,
    salesperson_sales.values,
    color="#A78BFA",
    edgecolor="white",
    linewidth=2
)

ax5.set_title(
    "Top 10 Salespersons",
    fontsize=14,
    fontweight="bold"
)

ax5.xaxis.set_major_formatter(
    StrMethodFormatter("${x:,.0f}")
)

ax5.grid(axis="x", alpha=0.25)

ax5.set_facecolor("white")

ax5.invert_yaxis()



# Customer Type


ax6 = fig.add_subplot(gs[3, 1])

bars = ax6.bar(
    customer_sales.index,
    customer_sales.values,
    color="#FB7185",
    edgecolor="white",
    linewidth=2
)

ax6.set_title(
    "Revenue by Customer Type",
    fontsize=14,
    fontweight="bold"
)

ax6.yaxis.set_major_formatter(
    StrMethodFormatter("${x:,.0f}")
)

ax6.grid(axis="y", alpha=0.25)

ax6.set_facecolor("white")



# Dashboard Layout


fig.subplots_adjust(
    top=0.92,
    bottom=0.05,
    left=0.05,
    right=0.98,
    hspace=0.60,
    wspace=0.25
)

plt.savefig(
    "charts/dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()