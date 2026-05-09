# Python program to create a line chart
# for monthly sales data using Matplotlib

import matplotlib.pyplot as plt

# Monthly sales data
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

sales = [12000, 15000, 18000, 17000, 20000, 22000,
         21000, 25000, 24000, 26000, 28000, 30000]

# Create line chart
plt.plot(months, sales, marker='o', label="Monthly Sales")

# Add title and labels
plt.title("Company Monthly Sales Data")
plt.xlabel("Months")
plt.ylabel("Sales Amount")

# Add legend
plt.legend()

# Add grid
plt.grid(True)

# Display chart
plt.show()