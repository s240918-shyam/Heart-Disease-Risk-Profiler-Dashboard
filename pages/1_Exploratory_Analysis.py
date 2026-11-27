import streamlit as st
import plotly.express as px
from heart_dashboard.data import load_uci_data, prepare_dataset, feature_columns, display_label, TARGET
from heart_dashboard.ui import apply_theme, page_header

st.set_page_config(page_title="Exploratory Analysis", layout="wide")
apply_theme()
try:
    df = prepare_dataset(load_uci_data())
except Exception as exc:
    st.error(f"Dataset loading failed: {exc}")
    st.stop()

page_header("Exploratory analysis", "Distributions and relationships across the UCI patient records.", "01 / DATA EXPLORATION")
st.markdown('<div class="note">The charts describe patterns in this dataset. Associations do not establish cause and effect.</div>', unsafe_allow_html=True)
st.write("")
features = feature_columns(df)
numeric = [c for c in features if df[c].notna().any()]
left, right = st.columns([1, 1])
with left:
    selected = st.selectbox("Select a variable", numeric, index=numeric.index("age") if "age" in numeric else 0,
                            format_func=display_label)
with right:
    group = st.selectbox("Group records by", ["All records", "Heart disease outcome"])
if group == "All records":
    fig = px.histogram(df, x=selected, nbins=28, color_discrete_sequence=["#187C78"])
else:
    plot_df = df.copy()
    plot_df["Outcome"] = plot_df[TARGET].map({0: "No disease recorded", 1: "Disease recorded"})
    fig = px.histogram(plot_df, x=selected, color="Outcome", barmode="overlay", opacity=.78,
                       nbins=28, color_discrete_map={"No disease recorded":"#91A9B5","Disease recorded":"#187C78"})
fig.update_layout(template="plotly_white", height=390, margin=dict(l=10,r=10,t=20,b=10),
                  legend_title_text="", font=dict(family="DM Sans"))
fig.update_xaxes(title=display_label(selected))
st.plotly_chart(fig, use_container_width=True)

st.markdown("### Outcome comparison")
available = [c for c in numeric if df[c].nunique(dropna=True) > 1]
selected_box = st.selectbox("Measurement for comparison", available,
                            index=available.index("chol") if "chol" in available else 0,
                            format_func=display_label, key="box_feature")
box_df = df.copy()
box_df["Outcome"] = box_df[TARGET].map({0:"No disease recorded",1:"Disease recorded"})
box = px.box(box_df, x="Outcome", y=selected_box, color="Outcome",
             color_discrete_map={"No disease recorded":"#91A9B5","Disease recorded":"#187C78"},
             points="outliers")
box.update_layout(template="plotly_white", height=360, showlegend=False,
                  margin=dict(l=10,r=10,t=15,b=10), font=dict(family="DM Sans"))
box.update_yaxes(title=display_label(selected_box))
st.plotly_chart(box, use_container_width=True)

st.markdown("### Missing data")
missing = df[features].isna().sum().sort_values(ascending=False)
missing = missing[missing > 0]
if missing.empty:
    st.success("No missing predictor values were found in the loaded data.")
else:
    missing_df = missing.rename("Missing records").reset_index().rename(columns={"index":"Feature"})
    missing_fig = px.bar(missing_df, x="Feature", y="Missing records",
                         color_discrete_sequence=["#187C78"])
    missing_fig.update_layout(template="plotly_white", height=300, margin=dict(l=10,r=10,t=10,b=10))
    st.plotly_chart(missing_fig, use_container_width=True)
