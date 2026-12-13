"""AURA — World Happiness Intelligence.

Streamlit interface: real charts, editable scenarios and live predictions from
the saved classifier (models/best_model.joblib, trained in
notebooks/Performance_model.ipynb). Feature building lives in model_service.py.
"""

from __future__ import annotations

from html import escape
import json
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

from aura_styles import apply_theme, BRAND_SVG, ORBIT_SVG
from model_service import build_model_row, load_model, predict
from prediction_ui import show_prediction_result
from ui_utils import (
    CLASS_LABELS, DATA_PATH, FEATURE_COLUMNS, INDICATORS, MODEL_FORM_COLUMNS,
    feature_defaults, outside_training_range, read_data,
)

# ---------------------------------------------------------------------------
# App basics and shared design tokens
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="AURA | World Happiness Intelligence",
    layout="wide",
    initial_sidebar_state="expanded",
)
apply_theme()

CHART_COLORS = {
    "Low": "#F1A69B", "Moderate": "#D4AFE8", "High": "#A6C8BE",
}
SERIES = ["#C9B0F1", "#F0AFB1", "#A8C6BA", "#9E90E8", "#ECCDA8"]
PAGES = ["Overview", "Scenario Studio", "Data Explorer", "Methodology"]


@st.cache_data(show_spinner=False)
def load_dataset(path: str) -> pd.DataFrame:
    return read_data(Path(path))


@st.cache_resource(show_spinner=False)
def get_model():
    """Load the saved pipeline once per app session."""
    return load_model()


def model_label(info: dict) -> str:
    return (f'{info["model"]} classifier · {len(info["features"])} indicators · '
            f'cross-validated macro-F1 {info["cv_macro_f1"]:.3f}')


def hero(eyebrow: str, title_html: str, copy: str, tag: str) -> None:
    # title_html is authored in this source, never constructed from user input.
    st.markdown(
        f'''<section class="aura-hero">
           <div class="aura-hero-copy">
             <div class="aura-eyebrow">{escape(eyebrow)}</div>
             <h1>{title_html}</h1>
             <p>{escape(copy)}</p>
             <span class="aura-hero-tag">{escape(tag)}</span>
           </div>
           <div class="aura-hero-art">{ORBIT_SVG}</div>
         </section>''',
        unsafe_allow_html=True,
    )


def section(kicker: str, title: str, explanation: str = "") -> None:
    st.markdown(
        f'''<div class="aura-section">
              <div class="aura-kicker">{escape(kicker)}</div>
              <div class="aura-section-title">{escape(title)}</div>
              <div class="aura-section-desc">{escape(explanation)}</div>
            </div>''',
        unsafe_allow_html=True,
    )


def stat_card(name: str, value: str, detail: str) -> None:
    st.markdown(
        f'''<div class="aura-stat"><div class="aura-stat-accent"></div>
               <div class="aura-stat-label">{escape(name)}</div>
               <div class="aura-stat-value">{escape(str(value))}</div>
               <div class="aura-stat-detail">{escape(detail)}</div>
             </div>''',
        unsafe_allow_html=True,
    )


def feature_card(index: str, title: str, description: str) -> None:
    st.markdown(
        f'''<div class="aura-feature">
          <div class="aura-feature-index">{escape(index)}</div>
          <div class="aura-feature-title">{escape(title)}</div>
          <div class="aura-feature-copy">{escape(description)}</div>
        </div>''',
        unsafe_allow_html=True,
    )


def note(lead: str, body: str) -> None:
    st.markdown(
        f'<div class="aura-note"><strong>{escape(lead)}</strong> {escape(body)}</div>',
        unsafe_allow_html=True,
    )


def chart_style(chart: alt.Chart) -> alt.Chart:
    """Consistent, accessible chart treatment on dark surfaces."""
    return (
        chart.configure_view(strokeOpacity=0)
        .configure_axis(
            labelColor="#C5B6D1", titleColor="#D6C6DF", gridColor="#433449",
            domainColor="#65536D", tickColor="#65536D", labelFontSize=11,
            titleFontSize=12,
        )
        .configure_legend(
            labelColor="#D5C5DF", titleColor="#E9D7F1", orient="bottom",
            labelFontSize=11,
        )
        .properties(background="transparent")
    )


def chart_line(frame: pd.DataFrame) -> alt.Chart:
    average = frame.groupby("year", as_index=False)["happiness_index"].mean()
    chart = (
        alt.Chart(average)
        .mark_line(stroke="#E5B0DE", strokeWidth=3, point=alt.OverlayMarkDef(
            color="#F6C2BA", size=68, filled=True
        ))
        .encode(
            x=alt.X("year:O", title="Year", axis=alt.Axis(labelAngle=0)),
            y=alt.Y("happiness_index:Q", title="Average observed index", scale=alt.Scale(zero=False)),
            tooltip=[alt.Tooltip("year:O", title="Year"),
                     alt.Tooltip("happiness_index:Q", title="Average", format=".2f")],
        )
        .properties(height=280)
    )
    return chart_style(chart)


def show_overview(frame: pd.DataFrame | None) -> None:
    hero(
        "World Happiness Intelligence  /  AIT201",
        "Happiness is more<br><em>than a number.</em>",
        "Discover global patterns of well-being through thoughtful data exploration and machine learning.",
        "WORLD HAPPINESS REPORT + WORLD BANK",
    )
    st.write("")
    if frame is None:
        st.error("The merged dataset is unavailable. Please update your branch from main so data/processed/dataset_v4.csv is present.")
        return

    cols = st.columns(3, gap="medium")
    with cols[0]: stat_card("COUNTRY-YEAR OBSERVATIONS", f"{len(frame):,}", "Cleaned research panel")
    with cols[1]: stat_card("COUNTRIES REPRESENTED", str(frame["country"].nunique()), "Unique country names in CSV")
    with cols[2]: stat_card("CORE INDICATORS", str(len(FEATURE_COLUMNS)), "World Bank raw indicators")

    section("01 / THE BIGGER PICTURE", "Mapping a changing world", "Observed happiness scores across years and categories. These are descriptive data, not model predictions.")
    left, right = st.columns([1.55, 1], gap="large")
    with left:
        with st.container(border=True):
            st.markdown("**Average reported happiness over time**")
            st.caption("Annual mean of country-year records in the merged dataset")
            st.altair_chart(chart_line(frame), use_container_width=True)
    with right:
        with st.container(border=True):
            st.markdown("**Happiness category mix**")
            st.caption("Categories calculated from the observed index")
            freq = frame["happiness_band"].value_counts().reindex(CLASS_LABELS, fill_value=0)
            counts = pd.DataFrame({"Category": list(CLASS_LABELS), "Records": freq.tolist()})
            bars = (
                alt.Chart(counts).mark_bar(size=25, cornerRadiusEnd=6)
                .encode(
                    y=alt.Y("Category:N", sort=list(CLASS_LABELS), title=None),
                    x=alt.X("Records:Q", title="Observations"),
                    color=alt.Color("Category:N", scale=alt.Scale(
                        domain=list(CLASS_LABELS),
                        range=[CHART_COLORS[x] for x in CLASS_LABELS],
                    ), legend=None),
                    tooltip=["Category:N", "Records:Q"],
                )
                .properties(height=280)
            )
            st.altair_chart(chart_style(bars), use_container_width=True)
    st.caption("Class boundaries used by the model: Low ≤ 5, Moderate > 5 and ≤ 6, High > 6.")

    section("02 / YOUR WORKSPACE", "Explore. Imagine. Understand.", "Move between the scenario studio, observed data and transparent research notes using the left navigation.")
    a, b, c = st.columns(3, gap="medium")
    with a: feature_card("01 / IMAGINE", "Scenario Studio", "Create an imaginary country or edit the profile of a real country-year record.")
    with b: feature_card("02 / DISCOVER", "Data Explorer", "Compare countries and years, investigate relationships and inspect observed records.")
    with c: feature_card("03 / PREDICT", "Model Results", "Get a Low, Moderate or High prediction, with probabilities, from the team's trained classifier.")


def starting_profile(frame: pd.DataFrame | None):
    """Select a country-year starting profile, not a prediction target."""
    modes = ["Start from scratch", "Use an observed country-year"]
    mode = st.radio("Scenario starting point", modes, horizontal=True,
                    help="Observed values provide editable defaults; they are not model predictions.")
    if mode == modes[0] or frame is None:
        if frame is None:
            st.caption("Country-year presets become available when the dataset is present.")
        return None, "custom", "Imaginary Country"
    left, right = st.columns(2, gap="medium")
    countries = sorted(frame["country"].dropna().unique().tolist())
    with left:
        selected_country = st.selectbox("Reference country", countries,
            index=countries.index("Malaysia") if "Malaysia" in countries else 0)
    years = sorted(frame.loc[frame["country"] == selected_country, "year"].dropna().astype(int).unique(), reverse=True)
    with right:
        selected_year = st.selectbox("Reference year", years)
    subset = frame.loc[(frame["country"] == selected_country) & (frame["year"] == selected_year)]
    row = subset.iloc[0] if not subset.empty else None
    if row is not None:
        n_missing = sum(pd.isna(row[key]) for key in MODEL_FORM_COLUMNS)
        if n_missing:
            st.warning(f"{n_missing} missing original inputs in this record. Dataset medians will supply editable defaults only.")
        else:
            st.caption("All starting values come from the selected real country-year record.")
    return row, f"ref_{selected_country}_{selected_year}", f"{selected_country} · {selected_year}"


def draw_field(key: str, preset_key: str, observed_row, defaults: dict):
    settings = INDICATORS[key]
    value = (float(observed_row[key]) if observed_row is not None and pd.notna(observed_row[key])
             else defaults[key])
    value = min(max(value, settings["min"]), settings["max"])
    return st.number_input(
        f'{settings["label"]} ({settings["unit"]})',
        value=float(value),
        min_value=float(settings["min"]),
        max_value=float(settings["max"]),
        step=float(settings["step"]),
        format=settings["format"],
        help=settings["help"],
        key=f"input_{key}_{preset_key}",
    )


def show_scenario(frame: pd.DataFrame | None) -> None:
    hero(
        "Scenario Studio  /  Interactive workspace",
        "Imagine a world.<br><em>Explore its potential.</em>",
        "Design a country profile, experiment with its economic and demographic conditions, and prepare it for your team's classifier.",
        "7 MODEL INDICATORS · LIVE PREDICTION",
    )
    if MODEL is not None:
        note("Prediction engine:", model_label(MODEL_INFO) + ". Trained in notebooks/Performance_model.ipynb.")
    else:
        note("Prediction engine unavailable:", MODEL_ERROR or "The saved model could not be loaded.")
    section("01 / STARTING POINT", "Set the context", "Start with an imaginary country or choose editable starting values from the real dataset.")
    row, preset_key, name_default = starting_profile(frame)

    if st.session_state.get("last_preset") != preset_key:
        st.session_state["last_preset"] = preset_key
        st.session_state.pop("last_scenario", None)

    section("02 / CREATE", "Build your country profile", "Enter raw World Bank values; GDP per capita and inflation are log-transformed automatically, as in training. Use field tooltips for units and definitions.")
    defaults = feature_defaults(frame)
    with st.form("aura_scenario_form", border=True):
        name = st.text_input("Scenario name", value=name_default, max_chars=72,
                             key=f"scenario_name_{preset_key}")
        st.markdown("#### Economic conditions")
        a, b = st.columns(2, gap="large")
        values = {}
        with a: values["inflation_rate"] = draw_field("inflation_rate", preset_key, row, defaults)
        with b: values["unemployment_rate"] = draw_field("unemployment_rate", preset_key, row, defaults)
        a, b = st.columns(2, gap="large")
        with a: values["gdp_per_capita"] = draw_field("gdp_per_capita", preset_key, row, defaults)
        st.markdown("#### People and population")
        a, b = st.columns(2, gap="large")
        with a: values["birth_rate"] = draw_field("birth_rate", preset_key, row, defaults)
        with b: values["urban_population"] = draw_field("urban_population", preset_key, row, defaults)
        a, b = st.columns(2, gap="large")
        with a: values["life_expectancy"] = draw_field("life_expectancy", preset_key, row, defaults)
        with b: values["population_growth"] = draw_field("population_growth", preset_key, row, defaults)
        st.write("")
        submitted = st.form_submit_button("Predict happiness class", type="primary", use_container_width=True)

    if submitted:
        if not name.strip():
            st.error("Please enter a scenario name before submitting.")
            st.session_state.pop("last_scenario", None)
        else:
            input_data = {column: float(values[column]) for column in MODEL_FORM_COLUMNS}
            try:
                if MODEL_INFO is not None:
                    build_model_row(input_data, MODEL_INFO["features"])  # validates the inputs
                st.session_state["last_scenario"] = {
                    "name": name.strip(), "input_data": input_data, "preset": preset_key,
                }
            except (ValueError, TypeError) as err:
                st.error(f"Invalid scenario: {err}")
                st.session_state.pop("last_scenario", None)

    if st.toggle("Show what each input means", key="show_model_inputs"):
        for indicator in MODEL_FORM_COLUMNS:
            meta = INDICATORS[indicator]
            st.markdown(f'**{meta["label"]}** · {meta["unit"]}  \n{meta["help"]}')
        st.caption("Exchange rate is not used by the model: its scale depends on each country's currency, so it cannot be compared across countries.")

    submitted_result = st.session_state.get("last_scenario")
    if not submitted_result or submitted_result["preset"] != preset_key:
        st.caption("Complete the form and press the button to get a prediction.")
        return

    input_data = submitted_result["input_data"]
    section("03 / SCENARIO PROFILE", f'{submitted_result["name"]}',
            "The values you submitted.")
    cols = st.columns(4, gap="medium")
    with cols[0]: st.metric("GDP per capita · PPP", f'${input_data["gdp_per_capita"]:,.0f}')
    with cols[1]: st.metric("Life expectancy", f'{input_data["life_expectancy"]:.1f} years')
    with cols[2]: st.metric("Inflation", f'{input_data["inflation_rate"]:.1f}%')
    with cols[3]: st.metric("Unemployment", f'{input_data["unemployment_rate"]:.1f}%')

    predicted, probabilities, feature_row = None, None, None
    if MODEL is not None:
        try:
            predicted, probabilities, feature_row = predict(MODEL, MODEL_INFO, input_data)
        except Exception as err:  # keep the demo running if one input breaks the model
            st.error(f"The model could not score this scenario: {err}")

    with st.expander("Inspect exact model inputs"):
        st.markdown("**Values you entered**")
        st.json(input_data)
        if feature_row is not None:
            st.markdown("**Row sent to the model** (training feature order, with log transforms)")
            st.dataframe(feature_row, hide_index=True, use_container_width=True)
        st.download_button("Export scenario (JSON)",
            data=json.dumps({"scenario_name": submitted_result["name"], "raw_features": input_data,
                             "predicted_class": predicted, "probabilities": probabilities}, indent=2),
            file_name="aura_country_scenario.json", mime="application/json")
    if frame is not None:
        unusual = outside_training_range(input_data, frame)
        if unusual:
            st.warning("Outside the observed dataset range: " + ", ".join(unusual) + ". Model predictions may be unreliable for these inputs.")

    show_prediction_result(predicted, probabilities, model_label(MODEL_INFO) if MODEL_INFO else None)
    if predicted is not None and MODEL_INFO["model"] == "AdaBoost":
        st.caption("AdaBoost spreads its probabilities out by design, so they rarely go far above 50%. "
                   "The highest one is the prediction; read the bars as a ranking, not as confidence.")
    if row is not None and pd.notna(row["happiness_index"]):
        st.caption(f'Observed in the data for this country-year: happiness index {row["happiness_index"]:.2f} '
                   f'({row["happiness_band"]}). If you edited any values, the prediction reflects your edits.')

    if frame is not None:
        section("04 / DATA CONTEXT", "Your scenario in perspective", "Percentile position among observed records; higher percentiles do not automatically imply better well-being.")
        ranking = []
        for key in MODEL_FORM_COLUMNS:
            values_in_data = frame[key].dropna()
            if not values_in_data.empty:
                rank = float((values_in_data <= input_data[key]).mean()) * 100
                ranking.append({"Indicator": INDICATORS[key]["label"], "Percentile": round(rank, 1)})
        if ranking:
            percentile_data = pd.DataFrame(ranking)
            bars = (alt.Chart(percentile_data).mark_bar(color="#C4A4E4", cornerRadiusEnd=6, size=18)
                .encode(
                    x=alt.X("Percentile:Q", title="Percentile among observed records", scale=alt.Scale(domain=[0, 100])),
                    y=alt.Y("Indicator:N", title=None, sort="-x"),
                    tooltip=["Indicator:N", alt.Tooltip("Percentile:Q", format=".1f")],
                ).properties(height=245))
            st.altair_chart(chart_style(bars), use_container_width=True)
            st.caption("Exchange rate omitted from this cross-country chart because its units depend on the national currency.")


def show_explorer(frame: pd.DataFrame | None) -> None:
    hero(
        "Data Explorer  /  Global research panel",
        "See the world<br><em>through a new lens.</em>",
        "Investigate country-level happiness records, compare trajectories and explore patterns across economic and demographic indicators.",
        "HISTORICAL OBSERVATIONS · NO FABRICATED VALUES",
    )
    if frame is None:
        st.error("The merged dataset is unavailable. Update from main to enable the Data Explorer.")
        return

    section("01 / FILTER", "Choose your perspective", "Filter by region and year before comparing the observed records.")
    a, b = st.columns([1.2, 1], gap="large")
    with a:
        regions = ["All regions"] + sorted(frame["region"].dropna().astype(str).unique().tolist())
        region = st.selectbox("Region", regions, index=0)
    with b:
        years = sorted(frame["year"].astype(int).unique())
        year = st.select_slider("Year", options=years, value=years[-1])
    subset = frame[frame["year"] == year].copy()
    if region != "All regions":
        subset = subset[subset["region"] == region].copy()

    a, b, c = st.columns(3)
    with a: stat_card("COUNTRY RECORDS", str(len(subset)), f"Selected year: {year}")
    with b:
        mean = subset["happiness_index"].mean()
        stat_card("AVERAGE OBSERVED INDEX", f"{mean:.2f}" if pd.notna(mean) else "—", "Regional selection")
    with c: stat_card("REGIONS REPRESENTED", str(subset["region"].nunique()), "Within current selection")

    section("02 / RELATIONSHIPS", "Prosperity and well-being", "Hover over each point to see the country. A relationship does not establish causation.")
    scatter_data = subset[["country", "region", "gdp_per_capita", "happiness_index"]].dropna()
    scatter_data = scatter_data[scatter_data["gdp_per_capita"] > 0]
    if scatter_data.empty:
        st.info("No complete records are available for this region and year.")
    else:
        scatter = (
            alt.Chart(scatter_data).mark_circle(opacity=.78, size=85)
            .encode(
                x=alt.X("gdp_per_capita:Q", title="GDP per capita, PPP (log scale)", scale=alt.Scale(type="log")),
                y=alt.Y("happiness_index:Q", title="Observed happiness index"),
                color=alt.Color("region:N", title="Region", legend=alt.Legend(orient="bottom")),
                tooltip=["country:N", "region:N",
                         alt.Tooltip("gdp_per_capita:Q", title="GDP per capita", format=",.0f"),
                         alt.Tooltip("happiness_index:Q", title="Happiness", format=".2f")],
            ).properties(height=340)
        )
        st.altair_chart(chart_style(scatter), use_container_width=True)

    section("03 / EVOLUTION", "Compare country trajectories", "Select up to five countries to explore their observed happiness index over time.")
    options = sorted(frame["country"].dropna().unique().tolist())
    defaults = [name for name in ("Malaysia", "Finland", "Tunisia") if name in options]
    selected = st.multiselect("Countries", options, default=defaults, max_selections=5)
    if selected:
        trend = frame[frame["country"].isin(selected)][["country", "year", "happiness_index"]].dropna()
        trend_chart = (
            alt.Chart(trend).mark_line(point=True, strokeWidth=2.8)
            .encode(
                x=alt.X("year:O", title="Year", axis=alt.Axis(labelAngle=0)),
                y=alt.Y("happiness_index:Q", title="Observed happiness index", scale=alt.Scale(zero=False)),
                color=alt.Color("country:N", title="Country", scale=alt.Scale(range=SERIES)),
                tooltip=["country:N", "year:O", alt.Tooltip("happiness_index:Q", format=".2f")],
            ).properties(height=290)
        )
        st.altair_chart(chart_style(trend_chart), use_container_width=True)
    else:
        st.info("Select at least one country to draw the comparison chart.")

    section("04 / THE RECORDS", "Inspect and export data", "Download only the records in your current region-and-year selection.")
    columns = ["country", "year", "region", "happiness_index", "happiness_band",
               "inflation_rate", "unemployment_rate", "gdp_per_capita", "life_expectancy"]
    visible = subset[columns].sort_values("happiness_index", ascending=False)
    st.dataframe(visible, hide_index=True, use_container_width=True)
    st.download_button("Download selected rows (CSV)", data=visible.to_csv(index=False),
                       file_name=f"aura_happiness_{year}.csv", mime="text/csv")


def show_methodology(frame: pd.DataFrame | None) -> None:
    hero(
        "Behind the project  /  Transparency",
        "Good questions.<br><em>Better understanding.</em>",
        "Understand the dataset, the working classification rules, and the limits of machine-learning estimates.",
        "AIT201 · APPLIED MACHINE LEARNING",
    )
    section("01 / SOURCES", "Built on real global data")
    st.markdown(
        "The project combines **World Happiness Report life-evaluation scores** with eight "
        "**World Bank economic and demographic indicators** into country-year records. "
        "The versioned data file is `data/processed/dataset_v4.csv`."
    )
    st.markdown("[World Happiness Report data sharing](https://www.worldhappiness.report/data-sharing/) · [World Bank data](https://data.worldbank.org/)")
    if frame is not None:
        st.caption(f"Loaded {len(frame):,} rows and {frame['country'].nunique()} distinct country names, for years {frame['year'].min()}–{frame['year'].max()}. Year 2013 is absent.")
    section("02 / CATEGORIES", "What do Low, Moderate and High mean?")
    labels = [
        ("LOW", "≤ 5", "Observed happiness index of 5 or below", CHART_COLORS["Low"]),
        ("MODERATE", "> 5 to ≤ 6", "Observed happiness index above 5 and up to 6", CHART_COLORS["Moderate"]),
        ("HIGH", "> 6", "Observed happiness index above 6", CHART_COLORS["High"]),
    ]
    cols = st.columns(3)
    for col, (label, interval, explanation, color) in zip(cols, labels):
        with col:
            st.markdown(
                f'<div class="aura-panel" style="min-height:148px;border-top:3px solid {color}">'
                f'<div class="aura-kicker" style="color:{color}">{label}</div>'
                f'<div class="aura-section-title">{escape(interval)}</div>'
                f'<div class="aura-panel-sub">{escape(explanation)}</div></div>',
                unsafe_allow_html=True,
            )
    st.caption("These are the cut-offs the final model was trained on.")

    section("03 / THE MODEL", "Seven indicators, one snapshot")
    st.markdown(
        "The final classifier uses **seven indicators** chosen in the EDA: GDP per capita and inflation "
        "(both log-transformed), life expectancy, birth rate, urban population, population growth and "
        "unemployment. Exchange rate is left out because its scale depends on each currency. "
        "None of the rolling or trend features are used, so a single made-up country-year is enough for a prediction. "
        "Missing values are filled with training medians inside the saved pipeline."
    )
    if MODEL_INFO is not None:
        st.markdown(f"**Model:** {model_label(MODEL_INFO)}. It was chosen by cross-validation grouped by country, "
                    "so it was always tested on countries it had not seen during training.")
        if st.toggle("Show the model's input columns", key="method_features"):
            st.code("\n".join(MODEL_INFO["features"]), language="text")
    section("04 / INTERPRETATION", "Built for insight, not causality")
    st.markdown(
        "Charts describe observed relationships, and predictions come from a saved, fitted preprocessing "
        "pipeline and classifier. Correlation or a model's association with an "
        "indicator does **not prove** that changing that indicator will cause happiness to increase or decrease."
    )


# ---------------------------------------------------------------------------
# Sidebar and routing
# ---------------------------------------------------------------------------
try:
    data = load_dataset(str(DATA_PATH)) if DATA_PATH.exists() else None
except (OSError, ValueError, pd.errors.ParserError) as exc:
    data = None
    st.error(f"Could not load the processed dataset: {exc}")

try:
    MODEL, MODEL_INFO = get_model()
    MODEL_ERROR = None
except Exception as exc:  # missing files or an incompatible scikit-learn version
    MODEL, MODEL_INFO = None, None
    MODEL_ERROR = f"Could not load the saved model: {exc}"

with st.sidebar:
    st.markdown(
        '<div class="aura-brand">' + BRAND_SVG +
        '<div class="aura-brand-word">aura<span>.</span></div></div>'
        '<div class="aura-brand-caption">WORLD HAPPINESS INTELLIGENCE</div>',
        unsafe_allow_html=True,
    )
    st.markdown('<div class="aura-navlabel">WORKSPACE</div>', unsafe_allow_html=True)
    page = st.radio("Navigation", PAGES, key="aura_nav", label_visibility="collapsed")
    st.markdown(
        '<div class="aura-status"><div class="aura-status-title">PROJECT STATUS</div>'
        f'<div class="aura-status-line">{"Dataset available" if data is not None else "Dataset unavailable"}</div>'
        + (f'<div class="aura-status-line">{escape(MODEL_INFO["model"])} model connected</div>'
           if MODEL_INFO is not None else
           '<div class="aura-status-line pending">Prediction model unavailable</div>') +
        '</div>', unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="aura-footer-side">AIT201 Applied Machine Learning<br>'
        'Research prototype · Educational use<br>'
        'Model outputs are not policy guarantees</div>', unsafe_allow_html=True,
    )

if page == "Overview":
    show_overview(data)
elif page == "Scenario Studio":
    show_scenario(data)
elif page == "Data Explorer":
    show_explorer(data)
else:
    show_methodology(data)

st.markdown(
    '<div class="aura-footnote">AURA / WORLD HAPPINESS INTELLIGENCE &nbsp;·&nbsp; '
    'AIT201 TEAM PROJECT &nbsp;·&nbsp; WORLD HAPPINESS REPORT + WORLD BANK &nbsp;·&nbsp; '
    'EDUCATIONAL RESEARCH PROTOTYPE</div>',
    unsafe_allow_html=True,
)
