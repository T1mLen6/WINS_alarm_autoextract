import pandas as pd
from datetime import datetime, timedelta

# Load your spreadsheet (change filename as needed)
file_path = "alarm_log.xlsx"   # or .csv
df = pd.read_excel(file_path)

# Convert Alarm Time column to datetime
df["Alarm Time"] = pd.to_datetime(df["Alarm Time"], errors="coerce")

# Get current time and 1 hour ago
now = datetime.now()
one_hour_ago = now - timedelta(hours=1)

# Filter conditions:
# 1. Alarm Description contains "205" or "206"
# 2. Alarm Time within last hour
filtered_df = df[
    (
        df["Alarm Description"].str.contains(r"\b205\b|\b206\b", na=False)
    )
    &
    (
        (df["Alarm Time"] >= one_hour_ago) &
        (df["Alarm Time"] <= now)
    )
]

# Convert to list (each row as dict)
result_list = filtered_df.to_dict(orient="records")

# Print result
for row in result_list:
    print(row)

# Optional: save to new file
filtered_df.to_excel("filtered_alarms.xlsx", index=False)