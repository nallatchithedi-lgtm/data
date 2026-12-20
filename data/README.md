# Tamil Nadu Supreme Court Senior Counsels Panel Tracker

Structured Git archive of Government Orders (G.O.s) issued by the **Home (Courts-IV) Department, Government of Tamil Nadu**, approving Senior Counsels to represent the State before the Hon'ble Supreme Court of India.

## Repository Layout
- `data/supreme_court_panel/2021-08-04_GO_Ms_306.json` — 2021 Full Panel (30 entries)
- `data/supreme_court_panel/2024-09-19_GO_Ms_527.json` — 2024 Amendment adding Sl. No. 31
- `data/supreme_court_panel/2026-08-14_GO_Ms_276.json` — 2026 Full Panel (36 entries)
- `data/supreme_court_panel/active_panel.json` — Current active roster (`G.O.(Ms.) No. 276`)
- `export_csv.py` — Generates `exports/active_panel.csv` and `exports/panel_comparison.csv`

## Quick Usage
```bash
python export_csv.py
```
