import csv
import random
from datetime import datetime, timedelta

OUTPUT_FILE = "analytics_large.csv"
TOTAL_USERS = 500

events = ["app_open", "signup_start", "signup_complete"]

rows = []
start_time = datetime.now() - timedelta(days=7)

for user_id in range(1, TOTAL_USERS + 1):
    current_time = start_time + timedelta(minutes=random.randint(0, 10000))

    # App open (everyone)
    rows.append([user_id, "app_open", current_time.isoformat()])

    # Signup start (~70%)
    if random.random() < 0.7:
        current_time += timedelta(minutes=random.randint(1, 5))
        rows.append([user_id, "signup_start", current_time.isoformat()])

        # Signup complete (~60% of those)
        if random.random() < 0.6:
            current_time += timedelta(minutes=random.randint(1, 5))
            rows.append([user_id, "signup_complete", current_time.isoformat()])

with open(OUTPUT_FILE, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["user_id", "event", "timestamp"])
    writer.writerows(rows)

print(f"Generated {OUTPUT_FILE} with {len(rows)} events")
