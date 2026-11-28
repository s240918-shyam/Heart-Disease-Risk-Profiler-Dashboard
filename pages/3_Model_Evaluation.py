import streamlit as st
import plotly.express as px
import pandas as pd
from heart_dashboard.data import load_uci_data, prepare_dataset
from heart_dashboard.modeling import evaluate_models
from heart_dashboard.ui import apply_theme, page_header

st.set_page_config(page_title="Model Evaluation", layout="wide")
apply_theme()
page_header("Classification model evaluation", "A held-out test set is used to compare three baseline classifiers.", "03 / MODEL PERFORMANCE")
st.markdown('<div class="note">These models demonstrate classification on a small historical dataset. Performance on this dataset does not establish clinical usefulness or generalization to new populations.</div>', unsafe_allow_html=True)
try:
    df = prepare_dataset(load_uci_data())
except Exception as exc:
    st.error(f"Dataset loading failed: {exc}")
    st.stop()

with st.spinner("Training and evaluating models..."):
    try:
        metrics, fitted, predictions, X_train, X_test, y_train, y_test = evaluate_models(df)
    except Exception as exc:
        st.error(f"Model training failed: {exc}")
        st.stop()

st.markdown("### Test-set metrics")
st.dataframe(metrics.style.format({
    "Accuracy":"{:.3f}", "Precision":"{:.3f}", "Recall":"{:.3f}",
    "F1-score":"{:.3f}", "ROC-AUC":"{:.3f}"
}), use_container_width=True, hide_index=True)
metric_long = metrics.melt(id_vars="Model", var_name="Metric", value_name="Score")
chart = px.bar(metric_long, x="Metric", y="Score", color="Model", barmode="group",
               color_discrete_sequence=["#187C78","#91A9B5","#D3A35D"])
chart.update_layout(template="plotly_white", height=390, yaxis_range=[0,1],
                    margin=dict(l=10,r=10,t=15,b=10), font=dict(family="DM Sans"))
st.plotly_chart(chart, use_container_width=True)

st.markdown("### Confusion matrix")
chosen = st.selectbox("Model", metrics["Model"].tolist())
matrix = predictions[chosen]["confusion"]
matrix_df = pd.DataFrame(matrix, index=["Actual: no disease","Actual: disease"],
                         columns=["Predicted: no disease","Predicted: disease"])
heat = px.imshow(matrix_df, text_auto=True, aspect="auto",
                 color_continuous_scale=["#F3F6F7","#187C78"])
heat.update_layout(template="plotly_white", height=330, margin=dict(l=10,r=10,t=15,b=10))
st.plotly_chart(heat, use_container_width=True)
with st.expander("Classification report"):
    st.code(predictions[chosen]["report"])
st.caption("The split uses a fixed random seed and stratification. Imputation, scaling and encoding are fitted inside each training pipeline to reduce data leakage.")
