import pandas as pd
from datetime import datetime, timedelta

# Load your spreadsheet (change filename as needed)
file_path = r"C:\Users\Letian.Leng\Downloads\Alarm Status (15).xlsx"   # or .csv
df = pd.read_excel(file_path)

# Convert Alarm Time column to datetime
df["Alarm Time"] = pd.to_datetime(df["Alarm Time"], errors="coerce")

# Get current time and 1 hour ago
now = datetime.now()

# Example: now = 11:35 -> current_hour = 11:00
current_hour = now.replace(minute=0, second=0, microsecond=0)

# End = previous hour mark, Start = two hours ago mark
window_end = current_hour    
window_start = current_hour - timedelta(hours=1)  

print("current_hour:", current_hour)
print("window_start:", window_start)
print("window_end:", window_end)

# Filter conditions:
# 1. Alarm Description contains "205" or "206"
# 2. Alarm Time within last hour
filtered_df = df[
    (
        df["Alarm Description"].str.contains(r"\b205\b|\b206\b", na=False)
    )
    &
    (
        (df["Alarm Time"] >= window_start) &
        (df["Alarm Time"] <= window_end)
    )
]

filtered_df["Alarm Time"] = filtered_df["Alarm Time"].dt.strftime("%Y-%m-%d %H:%M:%S")

# Convert to list (each row as dict)
result_list = filtered_df.to_dict(orient="records")

# Print result
for row in result_list:
    print(row)

# Optional: save to new file
filtered_df.to_excel("filtered_alarms.xlsx", index=False)

import matplotlib.pyplot as plt

# Count alarms by EQP ID
counts = filtered_df["EQP ID"].value_counts().sort_index()

# Create plot
plt.figure(figsize=(10, 6))
bars = plt.bar(counts.index, counts.values)

# Add value labels on top of each bar
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"{int(height)}",
        ha='center',
        va='bottom',
        fontsize=10,
        fontweight='bold'
    )

plt.xlabel("EQP ID")
plt.ylabel("Alarm Count")
title = f"Alarm Count by EQP ID (Wafer Crush - {window_start.strftime('%Y-%m-%d %H:00')} to {window_end.strftime('%H:00')})"
plt.title(title)

# Rotate x labels for readability
plt.xticks(rotation=30)

# Add grid for better readability
plt.grid(axis='y', linestyle='--', alpha=0.7)

# Tight layout
plt.tight_layout()

# Save high-quality image
filename = f"alarm_count_by_eqp_{window_start.strftime('%Y-%m-%d_%H%M')}-{window_end.strftime('%H%M')}.png"
plt.savefig(filename, dpi=300)

plt.show()