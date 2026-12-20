# AIT201 Group Project: Country Happiness Prediction
### AURA – World Happiness Intelligence

AIT201 Applied Machine Learning (2026/09), Xiamen University Malaysia

## 1. Project overview

AURA is a Python/Streamlit application for exploring observed country-year happiness data and estimating a happiness **category** from socioeconomic indicators. It combines interactive data exploration with inference from the team's trained AdaBoost classifier.

| Category | Observed happiness index |
|---|---|
| Low | ≤ 5.0 |
| Moderate | > 5.0 and ≤ 6.0 |
| High | > 6.0 |

The model predicts the **category** (Low, Moderate or High), not a numeric happiness index. The observed happiness index shown for a historical record is a reference from the dataset, not a prediction.

The application is an educational research prototype. Its predictions and visualised associations do not prove causation or justify policy decisions.

## 2. Software requirements

- **Python 3.11 or newer**, with pip. Streamlit 1.67.0 does not install on Python 3.10 or older. Tested on Windows with Python 3.13.3 and on macOS with Python 3.13.
- Windows, macOS or Linux, and a modern web browser.
- Dependencies from `requirements.txt`: Streamlit 1.67.0 and scikit-learn 1.7.2 (pinned so the saved model loads), plus pandas, Altair, NumPy, SciPy, joblib and the packages used by the modelling notebooks.
- No login, account, API key or external inference service is needed. An internet connection may be needed to install packages.

> **Important:** do not upgrade scikit-learn separately from `requirements.txt`. Saved model files can be incompatible with other library versions.

## 3. Project structure

Keep the folder structure intact. These files are needed to run the full AURA interface and prediction flow:

```
project-root/
  requirements.txt
  app/
    app.py                    Streamlit application entry point
    aura_styles.py            AURA styling and visual components
    ui_utils.py               Dataset loading and indicator definitions
    model_service.py          Saved-model loading and feature preparation
    prediction_ui.py          Prediction and probability display
    .streamlit/config.toml    Streamlit configuration
  data/processed/
    dataset_v4.csv            Processed country-year data for the interface
  models/
    best_model.joblib         Fitted AdaBoost preprocessing/model pipeline
    model_info.json           Feature order, class labels and metadata
```

Other project materials:

| Path | Contents |
|---|---|
| `notebooks/Data-scraping.ipynb` | Data collection, cleaning and feature engineering; builds `dataset_v4.csv` |
| `notebooks/EDA.ipynb` | Exploratory data analysis and feature selection |
| `notebooks/baseline_models.ipynb` | Baseline models |
| `notebooks/Performance_model.ipynb` | Tuned models, model comparison and the saved final model |
| `notebooks/insights.ipynb` | Model interpretation and insights |
| `reports/figures/` | Saved EDA and model-insight charts |
| `data/raw/` | Original downloaded data; sources listed in `data/raw/SOURCES.md` |
| `data/reference/` | Country name mapping and full WHR components |
| `DATA_DICTIONARY.md` | Explanation of all 59 dataset columns |
| `docs/SUBMISSION_CHECKLIST.md` | Submission checklist |

The notebooks and raw data are not run when AURA makes a prediction. The app loads the fitted model and prepared dataset already included in the project.

## 4. Installation and launch

Extract the full project ZIP, then open a terminal in the project root (the folder containing `requirements.txt`).

**Windows (PowerShell)**

```powershell
python --version
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app/app.py
```

If Windows uses the Python launcher, replace `python` with `py`. If PowerShell blocks activation, run this for the current terminal only, then activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

**macOS / Linux**

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app/app.py
```

Open the address shown in the terminal, normally <http://localhost:8501>. If port 8501 is in use:

```bash
python -m streamlit run app/app.py --server.port 8502
```

Press `Ctrl+C` to stop the app, and type `deactivate` to leave the virtual environment.

## 5. Using the AURA interface

Choose a page from the left sidebar.

### A. Overview
- Shows the dataset's record and country counts.
- Shows annual average observed happiness and the distribution of the three observed categories.
- These are descriptive charts, not classifier outputs.

### B. Scenario Studio
1. Choose **Start from scratch** or **Use an observed country-year**.
2. For a historical preset, select a reference country and year. The fields are filled with observed values, or editable defaults where a value is missing.
3. Keep or edit the scenario name and the seven inputs:

   | Input | Unit |
   |---|---|
   | Inflation rate | % per year |
   | Unemployment rate | % of labour force |
   | GDP per capita, PPP | current international dollars |
   | Crude birth rate | births per 1,000 people |
   | Urban population | % of total population |
   | Life expectancy at birth | years |
   | Population growth | % per year |

4. Click **Predict happiness class**.
5. Read the submitted profile, predicted category, class probabilities and, for a historical preset, the observed index.
6. Expand **Inspect exact model inputs** to see your values, the feature row passed to the classifier, and **Export scenario (JSON)**.
7. Review the **Your scenario in perspective** percentile chart.

Inputs have numeric bounds; GDP per capita must be positive and the scenario name must not be empty. Tooltips explain units. The app warns when values lie outside the ranges seen in the dataset. Editing a preset changes only your scenario, not the dataset or its observed score.

### C. Data Explorer
1. Choose a region and year to filter the observed records.
2. Review the record count, mean observed happiness index and number of regions.
3. Inspect the GDP-per-capita vs happiness scatter plot (GDP on a log axis).
4. Use **Compare country trajectories** to compare up to five countries over all years. This is separate from the region/year filter.
5. Inspect the filtered table under **Inspect and export data**.
6. Click **Download selected rows (CSV)** to export the current selection. The file contains data rows only, no predictions.

### D. Methodology
Explains the data sources, class cut-offs, the model's features, the transformations and the limitations of interpretation.

## 6. Data and model details

`data/processed/dataset_v4.csv` contains 1,956 country-year observations, 165 countries and 59 columns. Years are 2011, 2012 and 2014–2024 (2013 is not present); coverage varies by year. Sources are World Happiness Report scores and World Bank indicators; see `data/raw/SOURCES.md` and `DATA_DICTIONARY.md`.

The classifier is loaded from `models/best_model.joblib`; `model_info.json` gives the feature names, their order and the class mapping. The seven model features are:

`gdp_pc_log`, `life_expectancy`, `birth_rate`, `urban_population`, `population_growth`, `inflation_log`, `unemployment_rate`

Before calling the model, `app/model_service.py` prepares:

- `gdp_pc_log` = natural log of GDP per capita (PPP)
- `inflation_log` = sign(inflation) × log(1 + |inflation|), which allows negative inflation (deflation)
- the other five fields, in the order given by `model_info.json`

The saved pipeline contains its own fitted preprocessing and classifier; no model is trained at prediction time. Exchange rate is not one of the inputs.

The app shows the model's cross-validated macro-F1 (about 0.721). This is not the confidence of a single prediction. AdaBoost's class probabilities are often close together; read them as model estimates, not calibrated certainty.

### Rebuilding the dataset (optional)
The app does not need this. To reproduce `dataset_v4.csv`, open `notebooks/Data-scraping.ipynb` in Jupyter and run all cells. It reads from `data/raw/` and writes `data/processed/dataset_v4.csv`.

Notes for anyone re-running the models:
- **Leakage prevention:** the 10 target-derived WHR columns (e.g. `Explained by: ...`) were removed.
- **Grouping:** splits and cross-validation are grouped by `country_id`, so no country appears in both training and test data.
- **Missing values:** remaining NaNs are imputed inside the sklearn pipeline, fitted on training data only.

## 7. Quick functional checks

These can be repeated with the included data and model:

| Check | Steps | Expected |
|---|---|---|
| F01 Data Explorer filtering | All regions, 2024 | 147 records, average ~5.58, 10 regions |
| | All regions, 2022 | 137 records, average ~5.54, 10 regions |
| | Western Europe, 2022 | 20 records, average ~6.89, 1 region; scatter plot updates |
| F02 CSV export | Western Europe, 2022 → download CSV | 20 rows, all 2022 and Western Europe |
| F03 Presets | Scenario Studio: Finland 2024, then Malaysia 2024 | Name and all seven inputs change to that record |
| F04 Editable prediction | Malaysia 2024, unemployment 2.00 → 5.00, submit | Profile shows 5.0% and a result appears (class need not change) |

Excel may need the CSV imported with a comma delimiter, depending on regional settings. These checks were done by hand; they are not an automated test suite or a measure of model accuracy.

## 8. Troubleshooting

| Problem | Fix |
|---|---|
| `No module named streamlit` or another missing package | Activate the virtual environment and run `python -m pip install -r requirements.txt` |
| Model unavailable or cannot be loaded | Check `models/best_model.joblib` and `models/model_info.json` exist; reinstall from `requirements.txt` (especially scikit-learn); restart Streamlit |
| Dataset missing or a column absent | Check `data/processed/dataset_v4.csv` is intact; run from the extracted project root |
| Port 8501 in use | Add `--server.port 8502` |
| CSV opens in one Excel column | Import it as comma-delimited (Data > From Text/CSV) |

## 9. Limitations

- Observed records and predicted classes serve different purposes; predictions can disagree with observed categories.
- The model is association-based, not a causal estimator.
- Hand-picked demo records do not replace held-out model evaluation.
- Without the full dataset and model bundle, parts of the app will not work.
- Full model development and evaluation are in the report and notebooks; this README covers using the app.

## 10. Team workflow

Work on a branch, open a pull request, and have a teammate review it before merging into `main`.
