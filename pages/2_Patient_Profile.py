import streamlit as st
import pandas as pd
import plotly.express as px
from heart_dashboard.data import load_uci_data, prepare_dataset, feature_columns, display_label
from heart_dashboard.ui import apply_theme, page_header

st.set_page_config(page_title="Patient Profile", layout="wide")
apply_theme()
try:
    df = prepare_dataset(load_uci_data())
except Exception as exc:
    st.error(f"Dataset loading failed: {exc}")
    st.stop()

page_header("Patient profile comparison", "Compare entered measurements with the distribution observed in the dataset.", "02 / PROFILE")
st.markdown('<div class="note">The comparison group is the UCI dataset, not a representative current population or a set of clinical reference ranges.</div>', unsafe_allow_html=True)
features = feature_columns(df)
numeric = [c for c in features if df[c].notna().any()]
defaults = [c for c in ["age", "trestbps", "chol", "thalach"] if c in numeric]
chosen = st.multiselect("Measurements to compare", numeric, default=defaults, format_func=display_label)
if not chosen:
    st.info("Select one or more measurements to begin.")
    st.stop()

entered = {}
cols = st.columns(2)
for i, col in enumerate(chosen):
    series = pd.to_numeric(df[col], errors="coerce").dropna()
    low, high = float(series.min()), float(series.max())
    median = float(series.median())
    if low == high:
        high = low + 1
    entered[col] = cols[i % 2].number_input(
        display_label(col), min_value=low, max_value=high, value=min(max(median, low), high),
        step=1.0 if float(series.dropna().mod(1).abs().max()) == 0 else 0.1,
        key=f"profile_{col}"
    )

rows = []
for col, value in entered.items():
    series = pd.to_numeric(df[col], errors="coerce").dropna()
    mean, median = float(series.mean()), float(series.median())
    sd = float(series.std()) if len(series) > 1 else 0.0
    rows.append({
        "Measurement": display_label(col),
        "Entered value": value,
        "Dataset mean": mean,
        "Dataset median": median,
        "Difference from mean": value - mean,
        "Standard deviations from mean": (value - mean) / sd if sd > 0 else 0.0,
    })
result = pd.DataFrame(rows)
st.markdown("### Comparison summary")
st.dataframe(result.round(2), use_container_width=True, hide_index=True)
chart_data = result.melt(id_vars="Measurement",
                         value_vars=["Entered value","Dataset mean","Dataset median"],
                         var_name="Reference", value_name="Value")
fig = px.bar(chart_data, x="Measurement", y="Value", color="Reference", barmode="group",
             color_discrete_map={"Entered value":"#187C78","Dataset mean":"#9AAEB7","Dataset median":"#D3A35D"})
fig.update_layout(template="plotly_white", height=390, margin=dict(l=10,r=10,t=15,b=10),
                  font=dict(family="DM Sans"), legend_title_text="")
st.plotly_chart(fig, use_container_width=True)
st.caption("Standard-deviation differences are descriptive comparisons only and should not be interpreted as a diagnosis.")
