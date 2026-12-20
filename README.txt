AIT201 APPLIED MACHINE LEARNING - GROUP PROJECT
COUNTRY HAPPINESS PREDICTION | AURA - WORLD HAPPINESS INTELLIGENCE
=================================================================

1. PROJECT OVERVIEW
-------------------
AURA is a Python/Streamlit application for exploring observed country-year
happiness data and estimating a happiness CATEGORY from socioeconomic
indicators. The application combines interactive data exploration with
inference from the team's previously trained AdaBoost classifier.

Predicted categories:
  Low       observed happiness index <= 5.0
  Moderate  observed happiness index > 5.0 and <= 6.0
  High      observed happiness index > 6.0

The model predicts the CATEGORY (Low, Moderate, or High), not a numeric
happiness index. The observed happiness index displayed for a historical
record is a reference from the dataset, not a prediction.

The application is an educational research prototype. Its predictions and
visualized associations do not prove causation or justify policy decisions.

2. SOFTWARE REQUIREMENTS
------------------------
- Python 3.11 or newer, with pip (Streamlit 1.67.0 does not install on
  Python 3.10 or older). The app was tested locally on Windows with
  Python 3.13.3 and on macOS with Python 3.13.
- Windows, macOS, or Linux; a modern web browser.
- Dependencies installed from the included requirements.txt file.
  It specifies Streamlit 1.67.0 and scikit-learn 1.7.2; the latter is pinned
  for compatibility with the saved model. It also includes pandas, Altair,
  NumPy, SciPy, joblib, and packages used by the modeling notebooks.
- No login, account, API key, or external inference service is needed for
  the local app. An internet connection may be required to install packages.

IMPORTANT: Do not upgrade scikit-learn independently of requirements.txt:
serialized model files can be incompatible with different library versions.

3. REQUIRED PROJECT FILES
-------------------------
Keep the project folder structure intact. In particular, the following
files are needed to launch the complete AURA interface and prediction flow:

project-root/
  requirements.txt
  app/
    app.py                    Streamlit application entry point
    aura_styles.py            AURA styling and visual components
    ui_utils.py               Dataset loading and indicator definitions
    model_service.py          Saved-model loading and feature preparation
    prediction_ui.py          Prediction and probability display
    .streamlit/config.toml    Streamlit configuration
  data/
    processed/
      dataset_v4.csv          Processed country-year data for the interface
  models/
    best_model.joblib         Fitted AdaBoost preprocessing/model pipeline
    model_info.json           Feature order, class labels, and metadata

Additional included research/project materials:
  notebooks/Data-scraping.ipynb
  notebooks/EDA.ipynb
  notebooks/baseline_models.ipynb
  notebooks/Performance_model.ipynb
  notebooks/insights.ipynb
  reports/figures/           Saved EDA and model-insight charts
  README.md
  DATA_DICTIONARY.md
  data/raw/SOURCES.md
  data/raw/                  Original data sources
  data/reference/            Country mappings and reference data
  docs/SUBMISSION_CHECKLIST.md

The training notebooks and raw-data files support the wider group project;
they are not executed when AURA makes a prediction. The app loads the fitted
model and prepared dataset already included in the project.

4. INSTALLATION AND LAUNCH
--------------------------
Extract the full project ZIP before running the application. Open a terminal
in the directory containing requirements.txt (the project root).

WINDOWS - PowerShell:
  python --version
  python -m venv .venv
  .\.venv\Scripts\Activate.ps1
  python -m pip install -r requirements.txt
  python -m streamlit run app/app.py

If Windows uses the Python launcher, replace "python" with "py".
If PowerShell blocks environment activation, for the current terminal only:
  Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
Then run the activation command again.

macOS / Linux:
  python3 --version
  python3 -m venv .venv
  source .venv/bin/activate
  python -m pip install -r requirements.txt
  python -m streamlit run app/app.py

Open the local address shown in the terminal, normally:
  http://localhost:8501

If port 8501 is occupied, start the app on another port:
  python -m streamlit run app/app.py --server.port 8502

To stop the application, press Ctrl+C in the terminal. To leave the virtual
environment afterward, enter "deactivate".

5. USING THE AURA INTERFACE
---------------------------
Choose a page using the left sidebar:

A. OVERVIEW
   - Displays the processed dataset's record and country counts.
   - Shows annual average observed happiness and the distribution of the
     three observed happiness categories.
   - These are descriptive charts, not classifier outputs.

B. SCENARIO STUDIO
   1. Choose "Start from scratch" or "Use an observed country-year".
   2. For a historical preset, select a reference country and available year.
      The app fills the indicator fields with observed values or editable
      defaults where a source value is missing.
   3. Keep or edit the scenario name and seven numeric inputs:
        Inflation rate                 (% per year)
        Unemployment rate              (% of labor force)
        GDP per capita, PPP            (current international dollars)
        Crude birth rate               (births per 1,000 people)
        Urban population               (% of total population)
        Life expectancy at birth       (years)
        Population growth              (% per year)
   4. Click "Predict happiness class".
   5. Read the submitted profile, predicted category, class probabilities,
      and the observed index (when a historical preset was selected).
   6. Expand "Inspect exact model inputs" to view the original user values,
      the engineered feature row passed to the classifier, and the
      "Export scenario (JSON)" option.
   7. Review the "Your scenario in perspective" percentile chart when
      the dataset is available.

   Input controls have explicit numeric bounds; GDP per capita must be
   positive, and the scenario name must not be empty. Input tooltips explain
   units. The interface may warn if submitted values lie outside ranges in
   the observed dataset. Presets are editable: changing one input changes
   the submitted scenario, not the original dataset or its observed score.

C. DATA EXPLORER
   1. Choose a region and year to filter the observed records.
   2. Review the selected record count, mean observed happiness index, and
      number of represented regions.
   3. Inspect the GDP-per-capita-versus-happiness scatter plot. GDP is
      displayed on a logarithmic horizontal axis.
   4. Use "Compare country trajectories" to select up to five countries
      and inspect their observed happiness scores over all available years.
      This historical comparison is separate from the year/region filter.
   5. Inspect the filtered table under "Inspect and export data".
   6. Click "Download selected rows (CSV)" to export the current
      region-and-year selection. The download contains data rows and a
      header; it does not contain model predictions.

D. METHODOLOGY
   - Explains dataset sources, class cut-offs, the model feature set,
     transformation principles, and interpretive limitations.

6. DATA AND MODEL DETAILS
-------------------------
The bundled data/processed/dataset_v4.csv contains 1,956 country-year
observations, 165 distinct country names, and 59 columns. Included years are
2011, 2012, and 2014-2024; 2013 is not present. Coverage varies by year.

Sources include World Happiness Report happiness scores and World Bank
socioeconomic indicators. Consult data/raw/SOURCES.md and DATA_DICTIONARY.md
for provenance, definitions, and processing notes.

The saved classifier is loaded from models/best_model.joblib; model_info.json
provides the required feature names, their order, and the Low/Moderate/High
class mapping. The seven model features are:
  gdp_pc_log, life_expectancy, birth_rate, urban_population,
  population_growth, inflation_log, unemployment_rate

Before calling the saved pipeline, app/model_service.py prepares:
  gdp_pc_log  = natural logarithm of raw GDP per capita (PPP)
  inflation_log = sign(inflation) * log(1 + abs(inflation))
  and the remaining five fields in the order specified by model_info.json.

This signed logarithmic inflation transformation allows negative inflation
(deflation) values. The fitted pipeline contains its own learned processing
and classifier; inference does not train a new model. The exchange rate is
not included among the seven prediction inputs.

The app displays the saved model metadata's cross-validated macro-F1
(approximately 0.721). This is not the prediction confidence and is not the
accuracy of an individual scenario. AdaBoost class probabilities may be
close together; interpret them as model estimates, not calibrated certainty.

7. QUICK FUNCTIONAL VERIFICATION
--------------------------------
After installation, the following checks can be repeated on the included
dataset and saved model:

  F01  Data Explorer filtering
       - All regions, 2024: 147 records; average index ~5.58; 10 regions.
       - All regions, 2022: 137 records; average index ~5.54; 10 regions.
       - Western Europe, 2022: 20 records; average index ~6.89; 1 region.
       - Confirm the scatter plot updates with the selection.

  F02  CSV export
       - With Western Europe and 2022 selected, download the CSV.
       - Confirm 20 data rows, with year 2022 and region Western Europe.
       - Excel may require importing CSV with a COMMA delimiter, depending
         on regional settings; this does not change the underlying file.

  F03  Country-year presets
       - In Scenario Studio, choose Finland 2024, then Malaysia 2024.
       - Confirm the scenario name and all seven inputs change to the
         selected record's values.

  F04  Editable scenario and prediction
       - Select Malaysia 2024; change unemployment from 2.00 to 5.00.
       - Submit and confirm the Scenario Profile displays 5.0%, and a model
         result is shown. The predicted class need not change.

These four checks were manually demonstrated during frontend verification;
they are not an automated test suite or an estimate of classifier accuracy.

8. TROUBLESHOOTING
------------------
Problem: "No module named streamlit" or another missing package.
  Fix: Activate the virtual environment and run:
       python -m pip install -r requirements.txt

Problem: The model is unavailable or cannot be deserialized.
  Fix: Confirm models/best_model.joblib and models/model_info.json exist.
       Reinstall dependencies from requirements.txt, especially the pinned
       scikit-learn version. Restart Streamlit after correcting the issue.

Problem: The dataset is missing or a required column is absent.
  Fix: Verify data/processed/dataset_v4.csv is intact. Start the app from
       the extracted project root, not from a disconnected single Python file.

Problem: Port 8501 is already in use.
  Fix: Run with --server.port 8502 as shown in Section 4.

Problem: CSV opens in one Excel column.
  Fix: Import the file as comma-delimited data (Excel: Data > From Text/CSV,
       select comma as delimiter). Do not edit the CSV merely to suit Excel.

9. LIMITATIONS AND REPRODUCIBILITY NOTES
---------------------------------------
- Historical observations and predicted classes serve different purposes.
  Predictions can disagree with observed categories.
- The model is an association-based classifier, not a causal estimator.
- Manually selected demo records do not replace held-out model evaluation.
- An empty or incomplete dataset/model bundle may allow limited UI viewing
  but prevents complete exploration and/or prediction functionality.
- Full model development, comparison, and evaluation belong to the group
  report and notebooks; this README describes how to use the bundled app.
- Keep data, model, app, and dependencies together so a marker can reproduce
  the demonstration without rerunning training notebooks.

10. SUBMISSION PACKAGE (GROUP LEADER)
-------------------------------------
Submit one group ZIP with:
  - The group report PDF, including its cover pages and marking rubric.
  - This file, named exactly README.txt.
  - The complete project folder, with all code, saved model, datasets,
    relevant source materials and supporting assets.

Use the official project-assignment document for the report filename, page
limit, Moodle upload limit, presentation rules and other submission details.

END OF README.txt
