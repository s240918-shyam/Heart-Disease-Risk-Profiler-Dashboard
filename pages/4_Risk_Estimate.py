import streamlit as st
import pandas as pd
from heart_dashboard.data import load_uci_data, prepare_dataset, feature_columns, categorical_columns, display_label
from heart_dashboard.modeling import fit_selected_model, model_definitions
from heart_dashboard.ui import apply_theme, page_header

st.set_page_config(page_title="Risk Estimate", layout="wide")
apply_theme()
page_header("Classification estimate", "Submit a feature profile to the selected model.", "04 / INDIVIDUAL ESTIMATE")
st.markdown('<div class="note">This is an educational model demonstration, not a personal medical risk calculator. Do not use its output to make health decisions.</div>', unsafe_allow_html=True)
try:
    df = prepare_dataset(load_uci_data())
except Exception as exc:
    st.error(f"Dataset loading failed: {exc}")
    st.stop()

features = feature_columns(df)
cats = categorical_columns(df)
model_name = st.selectbox("Classification model", list(model_definitions().keys()))
st.markdown("### Patient measurements")
st.caption("Values are constrained to the observed ranges in the dataset. Category codes follow the UCI data coding.")
patient = {}
left, right = st.columns(2)
for i, col in enumerate(features):
    series = pd.to_numeric(df[col], errors="coerce").dropna()
    if series.empty:
        continue
    lo, hi = float(series.min()), float(series.max())
    median = float(series.median())
    target_col = left if i % 2 == 0 else right
    # Render the feature name as a separate visible heading above each input.
    # This keeps labels clear even if a Streamlit theme hides widget labels.
    with target_col:
        st.markdown(f"**{display_label(col)}**")
        if col in cats:
            options = sorted(series.unique().tolist())
            default = min(options, key=lambda x: abs(x - median))
            value = st.selectbox(
                display_label(col), options, index=options.index(default),
                format_func=lambda x: str(int(x)) if float(x).is_integer() else str(x),
                key=f"estimate_{col}", label_visibility="collapsed"
            )
        else:
            if lo == hi:
                hi = lo + 1
            value = st.number_input(
                display_label(col), min_value=lo, max_value=hi, value=min(max(median, lo), hi),
                key=f"estimate_{col}", label_visibility="collapsed"
            )
    patient[col] = value

if st.button("Run classification estimate", type="primary"):
    with st.spinner("Fitting the selected model and generating the estimate..."):
        try:
            model = fit_selected_model(df, model_name)
            patient_frame = pd.DataFrame([patient], columns=features)
            probability = float(model.predict_proba(patient_frame)[0, 1])
            prediction = int(probability >= 0.5)
        except Exception as exc:
            st.error(f"Could not generate an estimate: {exc}")
            st.stop()
    st.markdown("### Model output")
    a, b = st.columns(2)
    a.metric("Estimated model probability", f"{probability:.1%}")
    b.metric("Classification at 0.50 threshold", "Disease recorded" if prediction else "No disease recorded")
    st.progress(probability)
    st.caption(
        "The probability is the selected model's output for this input. It is not a calibrated "
        "clinical probability and the classification threshold is a demonstration setting."
    )
