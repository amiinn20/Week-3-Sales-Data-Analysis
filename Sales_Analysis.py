# Week 3 - Day 5
# Final Sales Analysis Report

import pandas as pd


def main():

    print("\n WEEK 3 – FINAL SALES ANALYSIS REPORT \n")

    # Load cleaned dataset
    df = pd.read_csv("Sales_data.csv")

    # Calculations
    total_revenue = df["Total_Sales"].sum()

    product_sales = df.groupby("Product")["Total_Sales"].sum()
    best_product = product_sales.idxmax()

    region_sales = df.groupby("Region")["Total_Sales"].sum()
    top_region = region_sales.idxmax()

    print("=" * 50)
    print("SALES PERFORMANCE SUMMARY")
    print("=" * 50)

    print(f"\n Total Revenue Generated: ₹{total_revenue:,.2f}")
    print(f"\n Best Selling Product: {best_product}")
    print(f"\n Highest Performing Region: {top_region}")

    print("\n Sales by Region:")
    print(region_sales)

    print("\n KEY INSIGHTS:")
    print(f"• The product '{best_product}' contributes the highest revenue.")
    print(f"• The region '{top_region}' shows strongest sales performance.")
    print("• Overall sales performance indicates steady business activity.")

    print("\n Analysis Completed Successfully!\n")


if __name__ == "__main__":
    main()