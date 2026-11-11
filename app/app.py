
import streamlit as st
from prediction_ui import show_prediction_result

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="World Happiness Predictor",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================
# SIDEBAR
# =====================================

with st.sidebar:
    st.title("🌍 Happiness AI")

    st.caption("AIT201 Applied Machine Learning")

    st.divider()

    st.subheader("Project Overview")

    st.write(
        "An interactive machine learning "
        "application for exploring country "
        "happiness indicators."
    )

    st.divider()

    st.subheader("Prediction Categories")

    st.write("🟢 High Happiness")
    st.write("🟡 Moderate Happiness")
    st.write("🔴 Low Happiness")

    st.caption(
        "Categories will be finalized "
        "by the machine learning team."
    )

    st.divider()

    st.info("Model integration: Pending")

# =====================================
# HEADER
# =====================================

st.title("🌍 World Happiness Predictor")

st.write(
    "Explore how economic and social indicators "
    "relate to the happiness of populations worldwide."
)

st.caption(
    "An AI-powered decision-support prototype "
    "for policymakers and researchers."
)

st.divider()

# =====================================
# NAVIGATION TABS
# =====================================

tab1, tab2 = st.tabs([
    "📊 Happiness Predictor",
    "ℹ️ About the Project"
])

# =====================================
# TAB 1: PREDICTOR
# =====================================

with tab1:

    st.header("Country Scenario Builder")

    st.write(
        "Create an imaginary country by entering "
        "its economic and social indicators."
    )

    st.info(
        "Prototype: These inputs are temporary "
        "until the final features are confirmed."
    )

    with st.expander("📖 Understanding the Indicators"):
        st.markdown("""
        **Inflation Rate (%)**  
        The percentage change in the general price level.
        Negative values indicate deflation.

        **Unemployment Rate (%)**  
        The percentage of the labor force that is unemployed.

        **Birth Rate**  
        A population indicator measuring births.
        The exact units will be confirmed from the dataset.

        **Important:** These are preliminary indicators.
        The final inputs will match the trained ML model.
        """)

    with st.form("country_form"):

        
        country = st.text_input(
            "Country / Scenario Name",
            value="Imaginary Country",
            max_chars=60,
            help="Enter a name for your imaginary country."
        )


        st.subheader("Economic & Social Indicators")

        col1, col2 = st.columns(2)

        with col1:

            inflation = st.number_input(
                 "Inflation Rate (%)",
                min_value=-99.99,
                value=5.0,
                step=0.5,
                format="%.2f",
                help=(
                    "Enter the annual inflation rate. "
                    "Negative values represent deflation."
                 ) )

            birth_rate = st.number_input(
                "Birth Rate (dataset units)",
                min_value=0.0,
                value=15.0,
                step=0.5
            )

        with col2:

            unemployment = st.number_input(
                "Unemployment Rate (%)",
                min_value=0.0,
                max_value=100.0,
                value=8.0,
                step=0.5
            )

        st.write("")

        submitted = st.form_submit_button(
            "🔍 Predict Happiness",
            type="primary",
            use_container_width=True
        )

    # =====================================
    # PREDICTION RESULTS
    # =====================================

    if submitted:

        if not country.strip():
            st.error("Please enter a country name.")

        else:
            st.divider()

            st.header("📈 Prediction Results")

            st.success(
                f"Inputs validated for {country}."
            )

            result1, result2, result3 = st.columns(3)

            with result1:
                st.metric(
                    "Inflation Rate",
                    f"{inflation:.2f}%"
                )

            with result2:
                st.metric(
                    "Unemployment Rate",
                    f"{unemployment:.2f}%"
                )

            with result3:
                st.metric(
                    "Birth Rate",
                    f"{birth_rate:.2f}"
                )

            # Prepare input values for model integration
            input_data = {
                "Inflation Rate": inflation,
                "Unemployment Rate": unemployment,
                "Birth Rate": birth_rate
            }

            # Show the values that will be sent to the model
            with st.expander("🔎 View Model Input Data"):
                st.json(input_data)

            show_prediction_result()

    st.divider()

    with st.expander("How to use this application"):

        st.write(
            "1. Enter a country or scenario name."
        )

        st.write(
            "2. Adjust the economic and social indicators."
        )

        st.write(
            "3. Click Predict Happiness."
        )

        st.write(
            "4. Review the results when model "
            "integration is complete."
        )

# =====================================
# TAB 2: ABOUT
# =====================================

with tab2:

    st.header("About the Project")

    st.write(
        "This project is developed for the "
        "AIT201 Applied Machine Learning course "
        "at Xiamen University Malaysia."
    )

    st.subheader("Project Objective")

    st.write(
        "The objective is to investigate how "
        "economic and social indicators relate "
        "to countries' happiness levels and "
        "develop a machine learning model that "
        "predicts happiness categories."
    )

    st.subheader("Potential Users")

    st.write(
        "Government agencies, policymakers, "
        "and researchers interested in "
        "understanding population well-being."
    )

    st.subheader("Data Sources")

    st.markdown(
        "[World Happiness Report]"
        "(https://www.worldhappiness.report/data-sharing/)"
    )

    st.caption(
        "Predictions are statistical estimates, "
        "not proof that an indicator causes happiness."
    )
