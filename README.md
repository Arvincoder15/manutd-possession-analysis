📊 Manchester United Possession Analysis (2019–2026)

This repository contains a full analysis of how Manchester United’s possession affects match outcomes across the 2019–2026 seasons.
It includes:

🔧 Features

CSV ingestion + cleaning pipeline

Automated merging of multi-season data

Possession band classification (<50% vs ≥50%)

Manager-era mapping

Points, xG, xGA, and xGDiff calculations

Visualizations (scatter plots + bar charts)

📁 Project Structure
manutd-possession-analysis/
│
├── data/
│   ├── raw/               # Original imported CSVs (not committed)
│   └── processed/         # Cleaned combined dataset
│
├── figures/               # Auto-generated plots (not committed)
│
├── src/
│   ├── build_from_csvs.py
│   ├── make_visuals.py
│   └── utils.py (optional)
│
├── env/                   # Virtual environment (ignored)
└── README.md

📈 Key Visuals

Possession vs Points (scatter plot)

Points per Game by Manager Era & Possession

Overall PPG by Possession Band

🚀 How to Run
source env/bin/activate
python src/build_from_csvs.py
python src/make_visuals.py
