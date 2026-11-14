# Data Sources \& Acknowledgements

This document lists all external data sources used to build `dataset\_v2.csv`, along with download dates and descriptions of how the data was modified during preprocessing.

## 1\. World Happiness Report (WHR)

* **Source Name:** World Happiness Report 2026
* **Indicator used:** Life evaluation (3-year average) -> `happiness\_index`
* **Original File:** `WHR26\_Data\_Figure\_2.1.xlsx`
* **URL:** [https://www.worldhappiness.report/ed/2026/#appendices-and-data](https://www.worldhappiness.report/ed/2026/#appendices-and-data)
* **Download Date:** \[Nov 14, 2026]
* **Modifications:**

  * Extracted only `Year`, `Country name`, and `Life evaluation (3-year average)`.
  * Mapped country names to standard ISO3 codes using `data/reference/country\_name\_map.csv`.
  * Filtered years to 2011-2024.
  * **Note:** The "Year" column represents the last year of each 3-year survey window (e.g., values published in the 2026 report under 2025 reflect the 2023-2025 survey).

## 2\. World Bank (WB) / Data360 Indicators

All macro-economic features were downloaded from the World Bank Data360 portal. Each dataset was filtered to keep only national "Total" rows (e.g., `SEX\_LABEL == 'Total'` and `AGE\_LABEL == 'Total'`) to avoid averaging sub-groups. All files were downloaded on **\[Nov 14, 2026]**.

|Feature Name in Dataset|Indicator Name|WB Code|Original File Name|URL|
|-|-|-|-|-|
|`inflation\_rate`|Inflation, consumer prices (annual %)|`WB\_WDI\_FP\_CPI\_TOTL\_ZG`|`WB\_WDI\_FP\_CPI\_TOTL\_ZG.csv`|[Link](https://data360.worldbank.org/en/indicator/WB_WDI_FP_CPI_TOTL_ZG)|
|`birth\_rate`|Birth rate, crude (per 1,000 people)|`WB\_WDI\_SP\_DYN\_CBRT\_IN`|`WB\_WDI\_SP\_DYN\_CBRT\_IN.csv`|[Link](https://data360.worldbank.org/en/indicator/WB_WDI_SP_DYN_CBRT_IN)|
|`unemployment\_rate`|Unemployment rate (Total)|`WB\_HCP\_UNE\_2EAP\_MF\_A`|`WB\_HCP\_UNE\_2EAP\_MF\_A.csv`|[Link](https://data360.worldbank.org/en/indicator/WB_HCP_UNE_2EAP_MF_A)|
|`gdp\_per\_capita`|GDP per capita, PPP (current international $)|`WB\_WDI\_NY\_GDP\_PCAP\_PP\_CD`|`WB\_WDI\_NY\_GDP\_PCAP\_PP\_CD.csv`|[Link](https://data360.worldbank.org/en/indicator/WB_WDI_NY_GDP_PCAP_PP_CD)|
|`urban\_population`|Urban population (% of total population)|`WB\_WDI\_SP\_URB\_TOTL\_IN\_ZS`|`WB\_WDI\_SP\_URB\_TOTL\_IN\_ZS.csv`|[Link](https://data360.worldbank.org/en/indicator/WB_WDI_SP_URB_TOTL_IN_ZS)|
|`life\_expectancy`|Life expectancy at birth, total (years)|`WB\_WDI\_SP\_DYN\_LE00\_IN`|`WB\_WDI\_SP\_DYN\_LE00\_IN.csv`|[Link](https://data360.worldbank.org/en/indicator/WB_WDI_SP_DYN_LE00_IN)|
|`population\_growth`|Population growth (annual %)|`WB\_WDI\_SP\_POP\_GROW`|`WB\_WDI\_SP\_POP\_GROW.csv`|[Link](https://data360.worldbank.org/en/indicator/WB_WDI_SP_POP_GROW)|
|`exchange\_rate`|Official exchange rate (LCU per US$, period average)|`WB\_WDI\_PA\_NUS\_FCRF`|`WB\_WDI\_PA\_NUS\_FCRF.csv`|[Link](https://data360.worldbank.org/en/indicator/WB_WDI_PA_NUS_FCRF)|

## 3\. Summary of Modifications to Original Data

To create the final `dataset\_v2.csv`, we performed the following modifications relative to the original raw files:

1. **Merging:** All 8 World Bank features were merged into the WHR dataset using ISO3 country codes and Year as the primary keys.
2. **Time Frame:** Filtered the final dataset to cover **2011–2024** only. No interpolation was performed for the missing 2013 target.
3. **Feature Engineering:**

   * Computed 3-year rolling means (`\*\_roll3`) and 1-year differences (`\*\_chg1`) for macro features.
   * Computed log transformations for Inflation (`inflation\_log`) and GDP per capita (`gdp\_pc\_log`).
   * Computed exchange-rate volatility (`exchange\_rate\_vol3`) as the 3-year rolling standard deviation of year-on-year log changes.
4. **Missing Values:**

   * Created boolean flags (`\*\_imputed`) and a row-level count (`n\_imputed`) to track missingness.
   * Applied time-series interpolation **within the same country** (up to 2 years forward/backward).
   * Remaining missing values were left as `NaN` to be imputed within the modeling pipeline (fitted on training folds only) to prevent data leakage.
5. **Leaky Columns Removed:** Removed all 10 WHR columns that mathematically derive the Happiness Index (e.g., `Explained by: ...`, `Rank`, `Dystopia + residual`) to ensure honest model evaluation.

## 4\. Acknowledgements

We acknowledge the World Happiness Report team and the World Bank for providing open access to their datasets.

