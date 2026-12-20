import csv
import glob
import json
import os
import re

DATA_DIR = "data/supreme_court_panel"
OUT_ACTIVE = "exports/active_panel.csv"
OUT_COMPARISON = "exports/panel_comparison.csv"

HONORIFICS = re.compile(r"^(Mr\.|Mrs\.|Ms\.|Dr\.|Thiru\.|Tmt\.)\s*", re.IGNORECASE)

def normalize_name(name):
    cleaned = HONORIFICS.sub("", name.strip())
    return re.sub(r"\s+", " ", cleaned).lower()

def load_orders():
    orders = {}
    for path in sorted(glob.glob(os.path.join(DATA_DIR, "20*.json"))):
        with open(path, "r", encoding="utf-8") as f:
            orders[os.path.basename(path)] = json.load(f)
    return orders

def main():
    os.makedirs("exports", exist_ok=True)
    orders = load_orders()

    with open(os.path.join(DATA_DIR, "active_panel.json"), "r", encoding="utf-8") as f:
        active = json.load(f)

    with open(OUT_ACTIVE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["sl_no", "name", "designation", "go_number", "date"])
        for entry in active.get("panel", []):
            writer.writerow([entry["sl_no"], entry["name"], entry["designation"], active["go_number"], active["date"]])

    panels_by_go = {}
    all_advocates = {}

    for fname, data in orders.items():
        go_label = f"{data['go_number']} ({data['date']})"
        if data.get("order_type") == "full_panel":
            panels_by_go[go_label] = {}
            for entry in data.get("panel", []):
                key = normalize_name(entry["name"])
                panels_by_go[go_label][key] = entry["sl_no"]
                all_advocates[key] = entry["name"]
        elif data.get("order_type") == "amendment":
            base_go = data.get("amends_go")
            base_label = next((k for k in panels_by_go if k.startswith(base_go)), None)
            if base_label:
                panels_by_go[go_label] = dict(panels_by_go[base_label])
                for entry in data.get("additions", []):
                    key = normalize_name(entry["name"])
                    panels_by_go[go_label][key] = entry["sl_no"]
                    all_advocates[key] = entry["name"]

    go_headers = list(panels_by_go.keys())
    with open(OUT_COMPARISON, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["advocate_name"] + go_headers)
        for key, display_name in all_advocates.items():
            row = [display_name] + [panels_by_go[h].get(key, "") for h in go_headers]
            writer.writerow(row)

    print(f"Exported {OUT_ACTIVE} and {OUT_COMPARISON}")

if __name__ == "__main__":
    main()
