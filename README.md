# 📊 Manchester United Possession Analysis (2019–2026)

This repository contains a data-driven analysis of how Manchester United’s possession relates to match outcomes from the 2019–2026 Premier League seasons.

The project includes a complete CSV processing pipeline, data cleaning, merging logic, derived metrics, and visualizations.

---

## 🔧 Features

- CSV ingestion & cleaning pipeline  
- Automated merging of multi-season match logs  
- Possession band classification (`<50%` vs `≥50%`)  
- Manager-era mapping (Solskjaer → Rangnick → Ten Hag → Amorim)  
- Calculation of:
  - Points per match
  - GF / GA
  - xG / xGA
  - xGDiff  
- Visualization scripts for:
  - Scatter plots  
  - Bar charts  
  - Summary comparisons  

---

## 📁 Project Structure

```text
manutd-possession-analysis/
│
├── data/
│   ├── raw/                 # Original imported CSVs (not committed)
│   └── processed/           # Cleaned combined dataset (output)
│
├── figures/                 # Auto-generated plots (ignored)
│
├── src/
│   ├── build_from_csvs.py   # Loads + merges all seasons
│   ├── make_visuals.py      # Creates visualizations
│   └── utils.py             # Helper functions (optional)
│
├── env/                     # Virtual environment (ignored)
│
└── README.md
```
---

## 📈 Key Visuals Included

- **Possession vs Points (Match-by-Match Scatter Plot)**  
- **Points per Game by Manager Era & Possession Band**  
- **Overall PPG for <50% vs ≥50% Possession (2019–2026)**  

All visual outputs are saved to `figures/` when running the scripts.

---

## 🚀 How to Run

Activate your virtual environment:

```bash
source env/bin/activate

Run the CSV processing pipeline:

python src/build_from_csvs.py


Generate plots:

python src/make_visuals.py


The cleaned dataset will appear in:

data/processed/manutd_possession_2019_2026.csv


and figures will appear in:

figures/

📝 License

This project is for educational and analytical purposes only.
All match data originates from FBref/StatsBomb.
