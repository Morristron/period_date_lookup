import pandas as pd
from datetime import datetime, timedelta

# Anchor date: June 20, 2025 is the day the data was pulled
anchor_date = datetime(2025, 6, 20)

# Number of periods you want to map
num_periods = 30

# Start building the table from Per-1 back to Per-30
records = []
for i in range(1, num_periods + 1):
    period_num = f"Per-{i}"
    end_date = anchor_date - timedelta(weeks=4 * (i - 1))
    start_date = end_date - timedelta(weeks=4)
    records.append({
        "Period": period_num,
        "Start Date": start_date.strftime("%Y-%m-%d"),
        "End Date": end_date.strftime("%Y-%m-%d")
    })

# Convert to DataFrame
lookup_df = pd.DataFrame(records)

# Save to Excel
output_path = r"C:\Users\morris\Desktop\HY Georgia Peach\Period_Date_Lookup.xlsx"
lookup_df.to_excel(output_path, index=False)

print(f"📆 Period-to-date lookup table saved to:\n{output_path}")
