# Import Required Library
import pandas as pd

# Load the Dataset
df = pd.read_csv("sales_data.csv")

# Display First Few Rows
print("\nFirst few rows of the dataset:")
print(df.head())

# Check Dataset Information
print("\nDataset Information:")
print(df.info())

print("\nDataset Shape:")
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

# Check for Missing Values
print("\nMissing values in each column:")
print(df.isnull().sum())

# Handle Missing Values in Total_Sales
# Fill missing Total_Sales using Quantity * Price
df['Total_Sales'] = df['Total_Sales'].fillna(df['Quantity'] * df['Price'])

# Calculate Statistics for Numerical Columns
print("\nStatistical Analysis:")

# Quantity Stats
print(f"Average Quantity      : {df['Quantity'].mean()}")
print(f"Highest Quantity      : {df['Quantity'].max()}")
print(f"Lowest Quantity       : {df['Quantity'].min()}")

# Price Stats
print(f"Average Price         : {df['Price'].mean()}")
print(f"Highest Price         : {df['Price'].max()}")
print(f"Lowest Price          : {df['Price'].min()}")

# Total_Sales Stats
print(f"Average Total Sales   : {df['Total_Sales'].mean()}")
print(f"Highest Total Sales   : {df['Total_Sales'].max()}")
print(f"Lowest Total Sales    : {df['Total_Sales'].min()}")


#Analysis
#Calculate Total Revenue
total_revenue = df['Total_Sales'].sum()
print(f"\nTotal Revenue: ₹{total_revenue:,.2f}")

#Find Best-Selling Product (based on total revenue)
best_product = df.groupby('Product')['Total_Sales'].sum().idxmax()
best_product_revenue = df.groupby('Product')['Total_Sales'].sum().max()
print(f"Best-Selling Product: {best_product} with Revenue: ₹{best_product_revenue:,.2f}")

#Product-wise revenue summary
product_summary = df.groupby('Product')['Total_Sales'].sum().sort_values(ascending=False)
print("\nProduct-wise Revenue Summary:")
print(product_summary)
