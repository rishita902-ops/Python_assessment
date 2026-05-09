# Import required libraries
import pandas as pd
import matplotlib.pyplot as plt

# Read sales data from CSV file
# Example CSV file: sales.csv
# Product,Sales
# Laptop,50000
# Mobile,30000
# Tablet,20000
# Printer,15000

df = pd.read_csv("sales.csv")

# Display the data
print("Sales Data:")
print(df)

# Plot bar chart
plt.bar(df['Product'], df['Sales'])

# Add chart title and labels
plt.title("Product-wise Sales")
plt.xlabel("Products")
plt.ylabel("Sales Amount")

# Display the chart
plt.show()