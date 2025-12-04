import pandas as pd
import matplotlib.pyplot as plt
import os

# Define the data
data = {
    'Quarter': ['Q1', 'Q2', 'Q3', 'Q4'],
    'Turnover Ratio': [-1, 5.46, 2.37, 5.75]
}

# Create a DataFrame
df = pd.DataFrame(data)

# Calculate the average
average_turnover = df['Turnover Ratio'].mean()
print(f"Average Turnover Ratio: {average_turnover:.2f}")

# Industry Target
target = 8

# Create the plot
plt.figure(figsize=(10, 6))
plt.plot(df['Quarter'], df['Turnover Ratio'], marker='o', linestyle='-', color='b', label='Turnover Ratio')
plt.axhline(y=target, color='r', linestyle='--', label=f'Industry Target ({target})')
plt.axhline(y=average_turnover, color='g', linestyle='-.', label=f'Average ({average_turnover:.2f})')

# Add titles and labels
plt.title('Inventory Turnover Ratio - 2024 Quarterly Data')
plt.xlabel('Quarter')
plt.ylabel('Turnover Ratio')
plt.legend()
plt.grid(True)

# Save the plot
output_path = 'inventory_analysis/turnover_trend.png'
plt.savefig(output_path)
print(f"Plot saved to {output_path}")
