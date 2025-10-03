import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Sample data (from the image)
data = {
    "Month": ["07/2019", "08/2019", "09/2019", "10/2019", "11/2019"],
    "Searches": [50, 53, 59, 56, 62],
    "Direct": [39, 47, 42, 51, 51],
    "Social Media": [70, 80, 90, 87, 92]
}

# Create a DataFrame
df = pd.DataFrame(data)

# Set up bar positions
bar_width = 0.25
r1 = np.arange(len(df))
r2 = [x + bar_width for x in r1]
r3 = [x + bar_width for x in r2]

# Plot the bars
plt.figure(figsize=(10,6))
plt.bar(r1, df['Searches'], color='#3498db', width=bar_width, label='Searches')
plt.bar(r2, df['Direct'], color='#e74c3c', width=bar_width, label='Direct')
plt.bar(r3, df['Social Media'], color='#f1c40f', width=bar_width, label='Social Media')

# Add labels and title
plt.xlabel('Months', fontsize=12)
plt.ylabel('Visitors (in thousands)', fontsize=12)
plt.title('Visitors by Web Traffic Sources', fontsize=14)
plt.xticks([r + bar_width for r in range(len(df))], df['Month'])
plt.legend()

# Add grid and layout
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()
