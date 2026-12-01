"""Model-agnostic AURA prediction panel for Person G's real predictions.

Pass outputs from a compatible trained pipeline only. The app itself makes no
artificial class or probability predictions.
"""

from html import escape
import math
import streamlit as st

CLASS_TONES = {
    "Low": "#F1A69B",
    "Moderate": "#D4AFE8",
    "High": "#A6C8BE",
}


def show_prediction_result(predicted_class=None, probabilities=None, model_name=None):
    """Render a ready-to-connect status or the real classifier's output.

    predicted_class: label returned by the fitted model, or None when unavailable
    probabilities: optional mapping class -> numeric probability in [0, 1]
    model_name: optional fitted pipeline identifier
    """
    st.markdown(
        '<div class="aura-section"><div class="aura-kicker">MODEL OUTPUT</div>'
        '<div class="aura-section-title">Happiness prediction</div>'
        '<div class="aura-section-desc">Predictions appear only after a compatible model is connected.</div></div>',
        unsafe_allow_html=True,
    )

    if predicted_class is None:
        st.markdown(
            '<div class="aura-result-pending">'
            '<span class="aura-result-orbit"></span>'
            '<div class="aura-result-title">Your scenario is ready.</div>'
            '<div class="aura-result-copy">The final classifier is not connected yet. '
            'Your eight indicator values have been validated and prepared. '
            'When the model and fitted preprocessing pipeline are available, '
            'its predicted category and probabilities will appear here.</div>'
            '<div style="margin-top:16px"><span class="aura-tag">AWAITING MODEL CONNECTION</span></div>'
            '</div>',
            unsafe_allow_html=True,
        )
        st.caption("No demo or fabricated prediction has been generated.")
        return

    category = str(predicted_class)
    safe_category = escape(category)
    color = CLASS_TONES.get(category, "#D4AFE8")
    st.markdown(
        f'<div class="aura-result-pending"><div class="aura-kicker">PREDICTED HAPPINESS CLASS</div>'
        f'<div class="aura-predicted" style="color:{color}">{safe_category}</div>'
        f'<div class="aura-result-copy">{escape(str(model_name or "Trained machine-learning model"))}</div></div>',
        unsafe_allow_html=True,
    )

    if probabilities is not None:
        if not isinstance(probabilities, dict):
            st.warning("Expected class probabilities as a dictionary of labels to values between 0 and 1.")
        else:
            parsed = {}
            for label, number in probabilities.items():
                try:
                    score = float(number)
                except (ValueError, TypeError):
                    continue
                if math.isfinite(score) and 0 <= score <= 1:
                    parsed[str(label)] = score
            if parsed:
                st.markdown("#### Class probabilities")
                ordered = [x for x in ("Low", "Moderate", "High") if x in parsed]
                ordered += [x for x in parsed if x not in ordered]
                for label in ordered:
                    a, b = st.columns([4, 1])
                    with a: st.write(label)
                    with b: st.write(f"{parsed[label]:.1%}")
                    st.progress(parsed[label])
                if abs(sum(parsed.values()) - 1.0) > .02:
                    st.caption("Supplied probabilities do not sum to approximately 100%; check the class mapping.")
            else:
                st.info("The model did not provide valid probabilities.")
    st.caption("Statistical predictions are estimates; they do not establish causality.")
