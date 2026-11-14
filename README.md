# AIT201 Group Project: Country Happiness Prediction

Group ID: _TODO_
Course: AIT201 Applied Machine Learning (2026/09), Xiamen University Malaysia
Deadline: Thursday, 17 December 2026, 11:00 PM

## Overview
The objective of this project is to predict the World Happiness Index across different countries. We leverage macroeconomic indicators (e.g., inflation, GDP per capita, life expectancy) from the World Bank to train machine learning models. The final deliverable includes a reproducible data pipeline, a robust model, and an interactive UI demo.

## Team and roles
| Member | Role |
|---|---|
| TODO | Data collection / preprocessing |
| TODO | EDA / feature selection / presentation |
| TODO | Main model |
| TODO | Interpretation / insights |
| TODO | Baseline models |
| TODO | UI |
| TODO | UI |

## Folder structure
- `data/raw/` original downloaded data (never edit). See `data/raw/SOURCES.md` for links.
- `data/reference/` helper mappings (`country_name_map.csv`) and full WHR components (`whr_components.csv`).
- `data/processed/` final cleaned dataset (`dataset_v2.csv`).
- `notebooks/Data-scraping.ipynb` complete data preprocessing and feature engineering pipeline.
- `DATA_DICTIONARY.md` detailed explanation of all 59 columns in the dataset.
- `src/` reusable .py code
- `models/` saved models and feature list
- `reports/figures/` saved plots
- `app/` UI / demo
- `docs/` report drafts, rubric, meeting notes

## How to run
_TODO: requirements and step-by-step instructions (this becomes the submission README.txt)._
To reproduce the final dataset (`dataset_v2.csv`):
1. Ensure you have `pandas`, `numpy`, and `scikit-learn` installed in your Python environment.
2. Open Jupyter Notebook.
3. Navigate to `notebooks/` and open `Data-scraping.ipynb`.
4. Click **Kernel > Restart & Run All**.
5. The notebook will read from `../data/raw/` and output the processed dataset to `../data/processed/dataset_v2.csv`.

## Data sources
All data sources are detailed in `data/raw/SOURCES.md`. 
- World Happiness Report 2026 (Target: Happiness Index).
- World Bank Data360 (8 Macroeconomic indicators).

## Note for the Modeling Team
- **Leakage Prevention:** All 10 target-derived columns (e.g., `Explained by: ...`) were removed.
- **Grouping:** Use `country_id` for `GroupKFold` to prevent data leakage.
- **Missing Values:** Leftover NaNs must be imputed within the sklearn Pipeline (fitted on training folds only).

## Team workflow
- Work on a branch, open a pull request, and have one teammate review before merging to `main`.
- Do not commit large files (Moodle limit is 20MB).
