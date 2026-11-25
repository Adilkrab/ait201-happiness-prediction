# Baseline Models for Country Happiness Classification

This guide accompanies [baseline_models.ipynb](../notebooks/baseline_models.ipynb). The notebook compares three classifiers using the same dataset and validation folds.

## 1. Run in VS Code

1. Open the project folder containing `data/` and `notebooks/`.
2. Open `notebooks/baseline_models.ipynb` and select a Python kernel. If needed, run `%pip install pandas numpy scikit-learn matplotlib` in that kernel.
3. Select **Run All**. The notebook reads the existing `data/processed/dataset_v2.csv`.

## 2. Inputs, labels, and validation

- **Predictors.** The model input `X` contains the eight original indicators used in the data-preparation notebook's quick check: inflation, birth rate, unemployment, GDP per capita, urban population, life expectancy, population growth, and exchange rate.
- **Target.** Following the behavior of `make_class` in `Data-scraping.ipynb`, `pd.cut(..., right=True)` turns `happiness_index` into three classes: Low (score ≤ 5), Moderate (5 < score ≤ 6), and High (score > 6). The label is generated in memory.
- **Validation.** Five-fold `GroupKFold` uses `country_id` to keep all records for a given country together. A country in a validation fold is absent from that fold's training data. The notebook creates the folds once and reuses them for all three models. Both the country ID and the original happiness score are excluded from the predictors.

## 3. What each model does

| Model | How it predicts | Preprocessing and fixed settings |
| --- | --- | --- |
| Majority Guess | Predicts the most frequent class in the current training fold for every validation record. It ignores the predictors. | `DummyClassifier(strategy="most_frequent")` |
| Decision Tree | Learns threshold rules on the predictors. Limiting depth and requiring a minimum leaf size restricts how specific a rule can become. | Median imputation, maximum depth 5, at least 5 training records per leaf, random seed 42 |
| K-Nearest Neighbors | Finds the seven closest training records and predicts by majority vote. Scaling keeps indicators with large numeric units from dominating the distance. | Median imputation, standardization, 7 neighbors |

The evaluation loop clones a fresh estimator for every fold. Median imputation and scaling are inside the relevant pipelines, so they learn their values from the training rows for that fold. The CSV already contains interpolation within countries. This evaluation measures performance on unseen countries. A future-year experiment would require a time-based split and a review of whether interpolation uses data from later years.

## 4. Read and share the results

- **Accuracy** is the proportion of correct predictions. **Macro-F1** gives Low, Moderate, and High equal weight by averaging their individual F1 scores. The summary shows the mean and standard deviation across the five folds.
- **Confusion matrices** pool the validation predictions across the folds. Rows are actual classes and columns are predicted classes. Look for the largest off-diagonal count to identify the most frequent class mix-up.
- **Comparison with the main model.** Before combining results in the report, verify that both notebooks use the same dataset, class boundaries, validation records, and metrics. Record any difference in the predictor set when interpreting the scores.

After running the notebook, copy the three rows of the summary table into the report and describe one observed pattern from the confusion matrices.

### Decision Regions (notebook Section 4.3)

The three panels compare how Majority Guess, Decision Tree, and KNN predict happiness classes as GDP per capita and life expectancy vary. Each model is fitted on the Fold 1 training data. The other six indicators are held at their Fold 1 training medians.

Background colors show predictions on this two-feature slice. The dots show the actual classes of Fold 1 validation records. A dot on a different-colored background does not establish a classification error because its other six values may differ from the fixed medians. Use the five-fold scores and confusion matrices in notebook Section 4.2 to compare model performance.
