import streamlit as st
from heart_dashboard.data import load_uci_data, prepare_dataset, dataset_summary
from heart_dashboard.ui import apply_theme, page_header, metric_card

st.set_page_config(
    page_title="Heart Disease Risk Profiler",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded",
)
apply_theme()

st.sidebar.markdown("## CARDIOVASCULAR ANALYTICS")
st.sidebar.caption("HEART DISEASE RISK PROFILER")
st.sidebar.divider()
st.sidebar.markdown(
    "A data exploration and classification dashboard built around the "
    "UCI Heart Disease dataset."
)
st.sidebar.divider()
st.sidebar.markdown("**Dataset source**")
st.sidebar.markdown("[UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/45/heart+disease)")
st.sidebar.caption("Repository dataset ID: 45")
st.sidebar.divider()
st.sidebar.caption("For educational use. Not a clinical diagnostic tool.")

page_header("Heart Disease Risk Profiler", "Cardiovascular dataset analysis and classification")
st.markdown(
    """
    This dashboard examines patient measurements, explores patterns in the
    dataset, compares an entered profile with the observed population, and
    evaluates classification models for the presence of heart disease.
    """
)

with st.spinner("Loading the UCI Heart Disease dataset..."):
    try:
        raw = load_uci_data()
        df = prepare_dataset(raw)
    except Exception as exc:
        st.error(
            "The UCI dataset could not be loaded. Check your internet connection "
            "and confirm that the project dependencies are installed."
        )
        st.exception(exc)
        st.stop()

summary = dataset_summary(df)
c1, c2, c3, c4 = st.columns(4)
metric_card(c1, "PATIENT RECORDS", f"{summary['records']:,}", "Available observations")
metric_card(c2, "MODEL FEATURES", str(summary["features"]), "Predictor variables")
metric_card(c3, "DISEASE PRESENT", f"{summary['positive_rate']:.1f}%", "Share of usable records")
metric_card(c4, "MISSING CELLS", f"{summary['missing_cells']:,}", "Before model imputation")

st.markdown("### Start with a section")
a, b, c = st.columns(3)
with a:
    st.markdown("#### 01 / Explore")
    st.write("Review distributions, relationships and missing values.")
    st.page_link("pages/1_Exploratory_Analysis.py", label="Open exploratory analysis")
with b:
    st.markdown("#### 02 / Patient profile")
    st.write("Compare entered measurements with dataset statistics.")
    st.page_link("pages/2_Patient_Profile.py", label="Open patient comparison")
with c:
    st.markdown("#### 03 / Model")
    st.write("Compare classifiers and inspect model performance.")
    st.page_link("pages/3_Model_Evaluation.py", label="Open model evaluation")

st.markdown("### Dataset preview")
st.dataframe(df.head(8), use_container_width=True, hide_index=True)
st.caption(
    "The original UCI target is converted to a binary outcome: 0 means no "
    "heart disease recorded; values greater than 0 mean heart disease recorded. "
    "Dataset averages describe this dataset only and are not clinical reference ranges."
)
