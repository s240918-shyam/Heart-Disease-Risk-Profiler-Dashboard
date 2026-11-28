import streamlit as st

def apply_theme():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
        :root { --ink:#172B3A; --muted:#667987; --teal:#187C78; --line:#E2E9EC; --paper:#F5F8F8; }
        html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
        .stApp { background:var(--paper); color:var(--ink); }
        h1,h2,h3,h4 { font-family:'Manrope',sans-serif !important; color:var(--ink); letter-spacing:-.025em; }
        h1 { font-size:2.1rem !important; font-weight:800 !important; }
        h2 { font-size:1.45rem !important; font-weight:700 !important; }
        h3 { font-size:1.05rem !important; font-weight:700 !important; }
        [data-testid="stSidebar"] { background:#132B3A; }
        [data-testid="stSidebar"] * { color:#F2F7F7 !important; }
        [data-testid="stSidebar"] a { color:#A9DAD4 !important; }
        [data-testid="stMetric"] { background:#FFFFFF; border:1px solid var(--line); padding:16px 18px; border-radius:10px; }
        [data-testid="stMetricLabel"] { color:var(--muted); font-size:.72rem; font-weight:700; letter-spacing:.08em; }
        [data-testid="stMetricValue"] { color:var(--ink); font-family:'Manrope',sans-serif; }
        div[data-testid="stVerticalBlockBorderWrapper"] { border-color:var(--line); border-radius:10px; }
        .eyebrow { color:var(--teal); font-size:.72rem; font-weight:800; letter-spacing:.14em; text-transform:uppercase; margin-bottom:.35rem; }
        .subtle { color:var(--muted); font-size:.92rem; }
        .rule { border-top:1px solid var(--line); margin:1rem 0 1.2rem 0; }
        .note { background:#EAF3F2; border-left:3px solid var(--teal); padding:12px 15px; border-radius:4px; color:#294B50; font-size:.9rem; }
        .stButton>button[kind="primary"] { background:#187C78; border-color:#187C78; }
        </style>
        """,
        unsafe_allow_html=True,
    )

def page_header(title, subtitle, section=""):
    if section:
        st.markdown(f'<div class="eyebrow">{section}</div>', unsafe_allow_html=True)
    st.title(title)
    st.markdown(f'<div class="subtle">{subtitle}</div>', unsafe_allow_html=True)
    st.markdown('<div class="rule"></div>', unsafe_allow_html=True)

def metric_card(column, label, value, help_text=""):
    with column:
        st.metric(label, value, help=help_text or None)
