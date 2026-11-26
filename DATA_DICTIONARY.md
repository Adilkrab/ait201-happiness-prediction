# Data Dictionary: dataset\_v4.csv

## Dataset Overview

* **Total Rows:** 1,956 country-years
* **Total Columns:** 59 (including target, features, IDs, and tracking flags)
* **Years Covered:** 2011 – 2024 (Note: Year 2013 is missing because the WHR does not include a 2013 survey)
* **Countries:** 167
* **Grouping Key:** `country\\\_id` (Use this for GroupKFold to prevent data leakage across train/test splits)

## Missing Value Policy

1. **Tracking:** For every feature, a boolean flag `<feature>\\\_imputed` indicates whether the original value was missing before any imputation.
2. **Imputation:** Missing values were interpolated **within the same country** using time-series linear interpolation (limit: max 2 years, inside only).
3. **Remaining NaNs:** Any values still missing (e.g., at the beginning of a country's time series) were left as `NaN`. These MUST be imputed inside the sklearn Pipeline (e.g., using `SimpleImputer`) fitted only on the training folds to prevent data leakage.
4. **Region:** Do NOT use Region means to fill missing values for inflation or any other feature.

\---

## 1\. Identifiers and Grouping Variables

These columns are **not model features**. They are used for tracking, grouping, and splitting.

|Column Name|Meaning|Unit / Type|Source / Note|
|-|-|-|-|
|`year`|The year of the survey|Integer|WHR (represents the last year of a 3-year window)|
|`country\\\_code`|ISO 3-letter country code|String|World Bank (e.g., FIN, USA)|
|`country`|Standardized country name|String|Mapped via `country\\\_name\\\_map.csv`|
|`country\\\_id`|Integer ID for each country|Integer|Stable, sorted alphabetically (used for GroupKFold)|
|`region`|Geographic region|Categorical|WHR classification (Categorical shortcut; compare models with/without it)|

## 2\. Target Variable

This is the variable the model is trying to predict.

|Column Name|Meaning|Unit / Type|Source / Note|
|-|-|-|-|
|`happiness\\\_index`|Life evaluation (3-year average)|Continuous (1-9 scale)|World Happiness Report (WHR) 2026|

## 3\. Raw Features

These are the 8 macro-economic indicators collected from the World Bank. All were extracted using only the "Total" rows (e.g., `SEX\\\_LABEL == 'Total'`).

|Column Name|Meaning|Unit / Type|Source / WB Code|
|-|-|-|-|
|`inflation\\\_rate`|Inflation, consumer prices|Percentage (%)|WB `WB\\\_WDI\\\_FP\\\_CPI\\\_TOTL\\\_ZG`|
|`birth\\\_rate`|Crude birth rate|Per 1,000 people|WB `WB\\\_WDI\\\_SP\\\_DYN\\\_CBRT\\\_IN`|
|`unemployment\\\_rate`|Total unemployment rate|Percentage (%)|WB `WB\\\_HCP\\\_UNE\\\_2EAP\\\_MF\\\_A`|
|`gdp\\\_per\\\_capita`|GDP per capita, PPP|Current International $|WB `WB\\\_WDI\\\_NY\\\_GDP\\\_PCAP\\\_PP\\\_CD`|
|`urban\\\_population`|Urban population|Percentage of total (%)|WB `WB\\\_WDI\\\_SP\\\_URB\\\_TOTL\\\_IN\\\_ZS`|
|`life\\\_expectancy`|Life expectancy at birth|Years|WB `WB\\\_WDI\\\_SP\\\_DYN\\\_LE00\\\_IN`|
|`population\\\_growth`|Population growth|Annual (%)|WB `WB\\\_WDI\\\_SP\\\_POP\\\_GROW`|
|`exchange\\\_rate`|Official exchange rate|LCU per US$|WB `WB\\\_WDI\\\_PA\\\_NUS\\\_FCRF`|

## 4\. Engineered Features

These are time-aware features created from the raw features to capture trends and volatility. They were computed on the full panel (2008-2024) before the final cut to 2011-2024.

|Column Name|Meaning|Formula / Computation|
|-|-|-|
|`inflation\\\_log`|Signed log transformation of inflation|`sign(x) \\\* log1p(abs(x))`|
|`gdp\\\_pc\\\_log`|Log transformation of GDP per capita|`log(gdp\\\_per\\\_capita)`|
|`inflation\\\_vol3`|3-year rolling standard deviation of inflation|3-year rolling std of `inflation\\\_rate`|
|`exchange\\\_rate\\\_vol3`|Exchange rate volatility|3-year rolling std of YoY log changes of `exchange\\\_rate`|
|`\\\*\\\_roll3`|3-year rolling average (for 7 features)|3-year rolling mean (min 2 periods) of the feature|
|`\\\*\\\_chg1`|1-year change/difference (for 7 features)|1-year `diff()` of the feature|

*(Note: `\\\*\\\_roll3` and `\\\*\\\_chg1` are applied to: inflation\_rate, birth\_rate, unemployment\_rate, gdp\_per\_capita, urban\_population, life\_expectancy, population\_growth)*

## 5\. Tracking Flags (Not Features)

These columns record the missing-value handling and should **NOT** be used as model inputs.

|Column Name|Meaning|Type|
|-|-|-|
|`\\\*\\\_imputed`|Boolean flag indicating if the value was originally missing and imputed|Boolean|
|`n\\\_imputed`|Count of original missing features in that row (ranges from 0 to 8)|Integer|

\---

## Final Feature Order

The exact column order is frozen for the UI and model training. The recommended baseline feature set (excluding target, IDs, and tracking flags) is:
`\[all 8 raw features]` + `\[inflation\_log, gdp\_pc\_log, inflation\_vol3, exchange\_rate\_vol3]` + `\[7 \*\_roll3 features]` + `\[7 \*\_chg1 features]`.

**Note for modeling:** The `region` column (categorical) is available in the dataset but is considered an optional feature. Models should be evaluated with and without `region` to ensure it is not acting as a shortcut.

