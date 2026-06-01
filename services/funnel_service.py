import pandas as pd
from pathlib import Path

ANALYTICS_DIR = Path("data/analytics")

FUNNEL_STEPS = [
    "app_open",
    "signup_start",
    "signup_complete"
]

print("🔥 funnel_service.py LOADED FROM:", __file__)

def compute_funnel():

    print("🔥 compute_funnel() CALLED")
    ...

    files = list(ANALYTICS_DIR.glob("*.csv"))

    if not files:
        return {"error": "No analytics file found"}

    latest_file = max(files, key=lambda f: f.stat().st_mtime)
    df = pd.read_csv(latest_file)
    print("🔥 CSV columns:", df.columns.tolist())

    # ✅ Column validation (VERY IMPORTANT)
    required_columns = {"user_id", "event"}
    missing = required_columns - set(df.columns)

    if missing:
        return {
            "error": "Invalid analytics file",
            "missing_columns": list(missing),
            "found_columns": list(df.columns)
        }

    result = {}

    total_users = df["user_id"].nunique()
    result["total_users"] = int(total_users)

    funnel_counts = {}
    for step in FUNNEL_STEPS:
        users_at_step = df[df["event"] == step]["user_id"].nunique()
        funnel_counts[step] = int(users_at_step)

    result["funnel"] = funnel_counts

    conversion = {}
    for i in range(len(FUNNEL_STEPS) - 1):
        from_step = FUNNEL_STEPS[i]
        to_step = FUNNEL_STEPS[i + 1]

        from_count = funnel_counts[from_step]
        to_count = funnel_counts[to_step]

        rate = (to_count / from_count * 100) if from_count > 0 else 0
        conversion[f"{from_step}_to_{to_step}"] = round(rate, 2)

    result["conversion_rates"] = conversion
    result["source_file"] = latest_file.name

    return result
