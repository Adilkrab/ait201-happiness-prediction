
import streamlit as st


def show_prediction_result(predicted_class=None, probabilities=None):
    """Display the model's prediction and class probabilities."""

    with st.container(border=True):

        st.subheader("🧠 Happiness Prediction")

        # Model not yet connected
        if predicted_class is None:
            st.info(
                "The machine learning model is not connected yet. "
                "Your inputs have been collected successfully."
            )
            st.caption(
                "The predicted category and its probabilities "
                "will appear here once the model is integrated."
            )
            return

        # Display the actual prediction
        st.success(f"Predicted Happiness: {predicted_class}")

        # Display probabilities if available
        if probabilities is not None:

            st.markdown("#### Prediction Probabilities")

            for category, probability in probabilities.items():

                probability = float(probability)

                if 0.0 <= probability <= 1.0:
                    st.write(f"{category}: {probability:.1%}")
                    st.progress(probability)

        st.caption(
            "Predictions are statistical estimates, "
            "not evidence of causation."
        )
