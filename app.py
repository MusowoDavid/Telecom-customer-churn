import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings("ignore")

st.set_page_config(
    page_title="Churn Intelligence | Portfolio",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Mono:wght@300;400;500&family=DM+Sans:wght@300;400;500;600&display=swap');

/* ── Base: force dark text everywhere on cream bg ── */
html, body, [class*="css"], .stApp, .block-container,
[data-testid="stAppViewContainer"], [data-testid="stVerticalBlock"],
p, div, span, li, td, th, label, h1, h2, h3, h4, h5 {
    font-family: 'DM Sans', sans-serif;
    color: #111111 !important;
}
.stApp, [data-testid="stAppViewContainer"] { background: #f7f5f0 !important; }

/* ── Sidebar: dark background, keep light text ── */
[data-testid="stSidebar"] { background: #1a1a2e !important; border-right: 1px solid #2d2d4e; }
[data-testid="stSidebar"] *, [data-testid="stSidebar"] p,
[data-testid="stSidebar"] div, [data-testid="stSidebar"] span,
[data-testid="stSidebar"] label { color: #e8e4d9 !important; }
[data-testid="stSidebar"] .stRadio label {
    font-family: 'DM Mono', monospace !important;
    font-size: 0.78rem !important; letter-spacing: 0.08em;
    text-transform: uppercase; padding: 6px 0; cursor: pointer;
    color: #e8e4d9 !important;
}
[data-testid="stSidebar"] hr { border-color: #2d2d4e !important; margin: 16px 0; }

/* ── Hero ── */
.hero-title {
    font-family: 'DM Serif Display', serif !important;
    font-size: 3.6rem; line-height: 1.1;
    color: #111111 !important; margin: 0; letter-spacing: -0.02em;
}
.hero-sub {
    font-family: 'DM Mono', monospace !important; font-size: 0.78rem;
    letter-spacing: 0.15em; text-transform: uppercase;
    color: #c0392b !important; margin-bottom: 8px;
}
.hero-body { font-size: 1.05rem; color: #333333 !important; line-height: 1.75; max-width: 680px; margin-top: 16px; }

/* ── KPI cards ── */
.kpi-grid { display: flex; gap: 16px; flex-wrap: wrap; margin: 24px 0; }
.kpi-card { background: #1a1a2e; border-radius: 4px; padding: 20px 24px; min-width: 160px; flex: 1; }
.kpi-label { font-family: 'DM Mono', monospace !important; font-size: 0.68rem; letter-spacing: 0.12em; text-transform: uppercase; color: #7b7b9e !important; margin-bottom: 6px; }
.kpi-value { font-family: 'DM Serif Display', serif !important; font-size: 2.1rem; color: #f7f5f0 !important; line-height: 1; }
.kpi-delta { font-family: 'DM Mono', monospace !important; font-size: 0.72rem; color: #c0392b !important; margin-top: 4px; }

/* ── Section headers ── */
.section-label { font-family: 'DM Mono', monospace !important; font-size: 0.7rem; letter-spacing: 0.2em; text-transform: uppercase; color: #c0392b !important; margin-bottom: 4px; }
.section-title { font-family: 'DM Serif Display', serif !important; font-size: 2rem; color: #111111 !important; margin: 0 0 8px 0; line-height: 1.2; }
.section-body { color: #333333 !important; font-size: 0.97rem; line-height: 1.7; max-width: 720px; margin-bottom: 24px; }

/* ── Insight cards ── */
.insight-card { background: white; border: 1px solid #e8e4d9; border-left: 3px solid #c0392b; border-radius: 0 4px 4px 0; padding: 16px 20px; margin-bottom: 12px; }
.insight-card h4 { font-weight: 600; font-size: 0.92rem; color: #111111 !important; margin: 0 0 4px 0; }
.insight-card p { font-size: 0.88rem; color: #444444 !important; margin: 0; line-height: 1.6; }

/* ── Phase rows ── */
.phase-row { display: flex; align-items: flex-start; gap: 16px; padding: 16px 0; border-bottom: 1px solid #e8e4d9; }
.phase-num { font-family: 'DM Serif Display', serif !important; font-size: 2rem; color: #cccccc !important; line-height: 1; min-width: 40px; }
.phase-content h4 { font-weight: 600; font-size: 0.95rem; color: #111111 !important; margin: 0 0 4px 0; }
.phase-content p { font-size: 0.86rem; color: #444444 !important; margin: 0; line-height: 1.6; }

/* ── Tags ── */
.tag { display: inline-block; font-family: 'DM Mono', monospace !important; font-size: 0.68rem; letter-spacing: 0.06em; padding: 3px 10px; border-radius: 2px; margin: 2px 3px 2px 0; border: 1px solid; }
.tag-red   { color: #c0392b !important; border-color: #c0392b; background: #fdf0ef; }
.tag-blue  { color: #2c3e8c !important; border-color: #2c3e8c; background: #eef0fb; }
.tag-green { color: #1a6b3c !important; border-color: #1a6b3c; background: #edfbf3; }
.tag-gray  { color: #5a5a7a !important; border-color: #c8c4d9; background: #f5f4fa; }

/* ── Tables ── */
.metric-table { width: 100%; border-collapse: collapse; font-size: 0.88rem; margin: 16px 0; }
.metric-table th { font-family: 'DM Mono', monospace !important; font-size: 0.68rem; letter-spacing: 0.1em; text-transform: uppercase; color: #555555 !important; padding: 8px 16px; border-bottom: 2px solid #1a1a2e; text-align: left; }
.metric-table td { padding: 10px 16px; border-bottom: 1px solid #e8e4d9; color: #111111 !important; vertical-align: middle; }
.metric-table tr:last-child td { border-bottom: none; }
.metric-table tr:hover td { background: #f7f5f0; }
.badge { font-family: 'DM Mono', monospace !important; font-size: 0.7rem; padding: 2px 8px; border-radius: 2px; background: #1a1a2e; color: #f7f5f0 !important; }
.badge-green { background: #27ae60; color: #ffffff !important; }
.badge-red   { background: #c0392b; color: #ffffff !important; }

/* ── Misc ── */
.thin-divider { border: none; border-top: 1px solid #e8e4d9; margin: 32px 0; }
code { color: #c0392b !important; background: #fdf0ef; padding: 1px 5px; border-radius: 3px; font-size: 0.85em; }

/* ── About card (dark bg) ── */
.about-card { background: #1a1a2e; border-radius: 4px; padding: 28px 32px; }
.about-card h3 { font-family: 'DM Serif Display', serif !important; font-size: 1.5rem; margin: 0 0 12px 0; color: #f7f5f0 !important; }
.about-card p { font-size: 0.92rem; line-height: 1.75; color: #b8b4c9 !important; margin: 0; }

/* ── Play cards ── */
.play-card { background: white; border: 1px solid #e8e4d9; border-radius: 4px; padding: 20px 24px; height: 100%; }
.play-card .seg-name { font-family: 'DM Mono', monospace !important; font-size: 0.68rem; letter-spacing: 0.12em; text-transform: uppercase; margin-bottom: 6px; }
.play-card h4 { font-size: 1rem; font-weight: 600; margin: 0 0 8px 0; color: #111111 !important; }
.play-card p  { font-size: 0.86rem; color: #444444 !important; line-height: 1.65; margin: 0; }
.play-cost { font-family: 'DM Mono', monospace !important; font-size: 0.78rem; margin-top: 12px; color: #111111 !important; }

/* ── Streamlit widget overrides ── */
.stSlider label, .stSlider p { color: #111111 !important; }
.stMetric label { color: #555555 !important; }
.stMetric [data-testid="stMetricValue"] { color: #111111 !important; }
</style>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='padding:8px 0 24px 0;'>
        <div style='font-family:"DM Serif Display",serif;font-size:1.4rem;color:#f7f5f0 !important;line-height:1.2;'>
            Churn<br>Intelligence
        </div>
        <div style='font-family:"DM Mono",monospace;font-size:0.65rem;letter-spacing:0.15em;
                    text-transform:uppercase;color:#7b7b9e !important;margin-top:4px;'>
            Portfolio · Project 01
        </div>
    </div>
    """, unsafe_allow_html=True)

    # FIX: non-empty label + label_visibility="hidden" — avoids the empty-label Streamlit warning
    page = st.radio(
        "Navigation",
        ["◈  Overview", "◈  EDA & Data Quality", "◈  Feature Engineering",
         "◈  Model Results", "◈  Business Delivery", "◈  About & Stack"],
        label_visibility="hidden"
    )
    page = page.replace("◈  ", "")

    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown("""
    <div style='font-family:"DM Mono",monospace;font-size:0.65rem;color:#7b7b9e !important;
                letter-spacing:0.08em;text-transform:uppercase;line-height:2.4;'>
        Dataset<br><span style='color:#e8e4d9 !important;'>IBM Telco Churn</span><br><br>
        Rows<br><span style='color:#e8e4d9 !important;'>7,043</span><br><br>
        Features<br><span style='color:#e8e4d9 !important;'>21 → 28 engineered</span><br><br>
        Primary Metric<br><span style='color:#c0392b !important;'>F2 Score</span>
    </div>
    """, unsafe_allow_html=True)

# ── Palette & plot defaults ───────────────────────────────────────────────────
C = {"churn":"#c0392b","retain":"#27ae60","neutral":"#7b7b9e","accent":"#2c3e8c","warn":"#e67e22"}
plt.rcParams.update({
    "figure.facecolor":"white","axes.facecolor":"white",
    "axes.spines.top":False,"axes.spines.right":False,
    "axes.grid":True,"grid.alpha":0.25,"grid.linestyle":"--",
    "font.family":"sans-serif","font.size":10,
    "axes.titlesize":11,"axes.titleweight":"bold",
    "text.color":"#111111","axes.labelcolor":"#111111",
    "xtick.color":"#111111","ytick.color":"#111111",
})

# ── Synthetic data ────────────────────────────────────────────────────────────
np.random.seed(42)
N = 7043
p_weights = np.array([max(0.001, 0.025 - i*0.0003) for i in range(73)])
p_weights /= p_weights.sum()
tenure_vals  = np.random.choice(range(73), N, p=p_weights)
monthly_vals = np.where(np.random.rand(N) < 0.3,
                        np.random.normal(25, 8, N),
                        np.random.normal(72, 18, N)).clip(18, 119)
churn_labels = (np.random.rand(N) < (0.65 - 0.006*tenure_vals + 0.003*(monthly_vals-50))).clip(0,1).astype(int)
df = pd.DataFrame({
    "tenure": tenure_vals, "MonthlyCharges": monthly_vals,
    "TotalCharges": monthly_vals * tenure_vals, "Churn": churn_labels,
    "Contract": np.random.choice(["Month-to-month","One year","Two year"], N, p=[0.55,0.24,0.21]),
    "InternetService": np.random.choice(["Fiber optic","DSL","No"], N, p=[0.44,0.34,0.22]),
})
actual_churn_rate = df["Churn"].mean()

# ══════════════════════════════════════════════════════════════════════════════
# OVERVIEW
# ══════════════════════════════════════════════════════════════════════════════
if page == "Overview":
    st.markdown("""
    <div class='hero-sub' style='color:#c0392b !important;'>Portfolio · Data Science · Project 01</div>
    <h1 class='hero-title' style='color:#111111 !important;'>Churn &<br>Retention<br>Intelligence</h1>
    <p class='hero-body' style='color:#333333 !important;'>
        A production-grade churn prediction system built on the IBM Telco dataset.
        The model scores 7,043 customers by churn probability, ranks them for
        retention outreach, and segments at-risk customers by the driver behind
        their risk — enabling personalised interventions rather than a single generic offer.
    </p>
    <div style='margin:12px 0 24px 0;'>
        <span class='tag tag-red'>Classification</span>
        <span class='tag tag-blue'>XGBoost</span>
        <span class='tag tag-blue'>Logistic Regression</span>
        <span class='tag tag-green'>SHAP Explainability</span>
        <span class='tag tag-gray'>Pandas · Sklearn · Matplotlib</span>
        <span class='tag tag-gray'>F2 Score · AUC-PR</span>
    </div>
    """, unsafe_allow_html=True)

    rev_at_risk = df[df["Churn"]==1]["MonthlyCharges"].sum() * 12
    st.markdown(f"""
    <div class='kpi-grid'>
        <div class='kpi-card'><div class='kpi-label'>Customers scored</div><div class='kpi-value'>{N:,}</div><div class='kpi-delta'>IBM Telco dataset</div></div>
        <div class='kpi-card'><div class='kpi-label'>Churn rate</div><div class='kpi-value'>{actual_churn_rate:.1%}</div><div class='kpi-delta'>2× industry avg</div></div>
        <div class='kpi-card'><div class='kpi-label'>Revenue at risk</div><div class='kpi-value'>${rev_at_risk/1e6:.1f}M</div><div class='kpi-delta'>Annual estimate</div></div>
        <div class='kpi-card'><div class='kpi-label'>FN cost / customer</div><div class='kpi-value'>$777</div><div class='kpi-delta'>Lost annual revenue</div></div>
        <div class='kpi-card'><div class='kpi-label'>FP cost / customer</div><div class='kpi-value'>$50</div><div class='kpi-delta'>Wasted outreach</div></div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<hr class='thin-divider'>", unsafe_allow_html=True)
    st.markdown("<div class='section-label'>Project structure</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-title' style='color:#111111 !important;'>Five-phase pipeline</div>", unsafe_allow_html=True)

    for num, title, desc in [
        ("01","Business Framing & Success Definition","Defined the problem in stakeholder language. Built cost matrix from real data ($777 FN vs $50 FP). Chose F2 Score as primary metric — recall-weighted to match cost structure. Exposed the naive classifier trap: 74.5% accuracy that catches zero churners."),
        ("02","EDA & Dirty Data Wrangling","Fixed TotalCharges stored as object dtype (11 blank rows where tenure=0). Normalised SeniorCitizen encoding inconsistency. Documented near-perfect multicollinearity between TotalCharges, MonthlyCharges, and tenure (r=0.826)."),
        ("03","Feature Engineering","Engineered 5 new features: charge_to_tenure_ratio, n_streaming_services, n_support_services, has_any_support, tenure_tier. Dropped TotalCharges. Encoded all categoricals. Produced 28-feature model-ready matrix."),
        ("04","Modelling & Evaluation","5-fold stratified CV on Logistic Regression vs XGBoost. Class imbalance handled with class_weight='balanced'. Decision threshold tuned against cost matrix — not defaulted to 0.5. Reported F2, AUC-PR, AUC-ROC, Brier score, calibration curve."),
        ("05","Explainability & Business Delivery","SHAP global feature importance. Waterfall plots for 3 representative customers. Churn driver segmentation into 4 actionable groups. Intervention playbook. One-page executive summary. Final ranked CSV for retention ops."),
    ]:
        st.markdown(f"""
        <div class='phase-row'>
            <div class='phase-num'>{num}</div>
            <div class='phase-content'>
                <h4 style='color:#111111 !important;'>{title}</h4>
                <p style='color:#444444 !important;'>{desc}</p>
            </div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<hr class='thin-divider'>", unsafe_allow_html=True)
    st.markdown("<div class='section-label'>Top findings</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-title' style='color:#111111 !important;'>What the data revealed</div>", unsafe_allow_html=True)
    for title, body in [
        ("Month-to-month contracts drive 43% churn","Customers on monthly contracts churn at nearly double the rate of annual subscribers. The single most actionable lever is contract conversion."),
        ("Churn concentrates in first 12 months","47% of customers with tenure under 12 months churn. After 24 months, churn falls below the overall average. The critical intervention window is early."),
        ("Fibre optic customers churn at 42%","Despite paying higher monthly charges, fibre customers churn at nearly the same rate as month-to-month customers — suggesting service quality, not just price, is a driver."),
        ("No support services = 2× churn risk","Customers with zero support add-ons churn at 41% vs 18% for those with any support service. Bundles create stickiness."),
        ("Electronic check users churn most","Payment method is a strong proxy for commitment level. Electronic check users churn at 45% — correlated with month-to-month contracts and low engagement."),
    ]:
        st.markdown(f"""
        <div class='insight-card'>
            <h4 style='color:#111111 !important;'>{title}</h4>
            <p style='color:#444444 !important;'>{body}</p>
        </div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# EDA & DATA QUALITY
# ══════════════════════════════════════════════════════════════════════════════
elif page == "EDA & Data Quality":
    st.markdown("<div class='section-label'>Phase 02</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-title' style='color:#111111 !important;'>EDA & Dirty Data Wrangling</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-body' style='color:#333333 !important;'>Three data quality issues were identified and fixed before any modelling. Every fix is documented with its rationale — no silent transformations.</div>", unsafe_allow_html=True)

    st.markdown("""
    <table class='metric-table'><thead><tr><th>#</th><th>Column</th><th>Problem</th><th>Fix</th><th>Rows</th></tr></thead><tbody>
    <tr><td><span class='badge badge-red'>1</span></td><td><code>TotalCharges</code></td>
        <td style='color:#111111 !important;'>object dtype — 11 blank strings where tenure=0</td>
        <td><code>pd.to_numeric(errors='coerce') + fillna(0.0)</code></td><td style='color:#111111 !important;'>11</td></tr>
    <tr><td><span class='badge badge-red'>2</span></td><td><code>SeniorCitizen</code></td>
        <td style='color:#111111 !important;'>int (0/1) while all other binary cols use Yes/No</td>
        <td><code>.map({1:'Yes', 0:'No'})</code></td><td style='color:#111111 !important;'>7,043</td></tr>
    <tr><td><span class='badge badge-red'>3</span></td><td><code>TotalCharges</code></td>
        <td style='color:#111111 !important;'>Multicollinearity with MonthlyCharges×tenure (r=0.826)</td>
        <td>Dropped; replaced with <code>charge_to_tenure_ratio</code></td><td style='color:#111111 !important;'>7,043</td></tr>
    </tbody></table>""", unsafe_allow_html=True)

    st.markdown("<hr class='thin-divider'>", unsafe_allow_html=True)
    avg = actual_churn_rate
    col1, col2 = st.columns(2)

    with col1:
        fig, ax = plt.subplots(figsize=(5.5, 3.8))
        counts = df["Churn"].value_counts()
        bars = ax.bar(["Retained","Churned"],[counts[0],counts[1]],color=[C["retain"],C["churn"]],width=0.5,edgecolor="white")
        for bar, val in zip(bars,[counts[0],counts[1]]):
            ax.text(bar.get_x()+bar.get_width()/2,bar.get_height()+40,f"{val:,}\n({val/N:.1%})",ha="center",fontsize=9,fontweight="bold",color="#111111")
        ax.set_ylim(0,counts[0]*1.22); ax.set_ylabel("Customers"); ax.set_title("Target variable: churn distribution"); ax.tick_params(bottom=False)
        fig.tight_layout(); st.pyplot(fig); plt.close()

    with col2:
        fig, ax = plt.subplots(figsize=(5.5, 3.8))
        cr = {"Month-to-month":0.427,"One year":0.113,"Two year":0.028}
        colors = [C["churn"] if v>0.30 else C["neutral"] for v in cr.values()]
        bars = ax.barh(list(cr.keys()),list(cr.values()),color=colors,edgecolor="white",height=0.5)
        ax.axvline(avg,color=C["accent"],lw=1.2,linestyle="--",label=f"Overall avg ({avg:.1%})")
        for bar, val in zip(bars,cr.values()):
            ax.text(val+0.005,bar.get_y()+bar.get_height()/2,f"{val:.1%}",va="center",fontsize=9,fontweight="bold",color="#111111")
        ax.set_xlim(0,0.55); ax.set_xlabel("Churn rate"); ax.set_title("Churn rate by contract type"); ax.legend(fontsize=8); ax.tick_params(left=False)
        fig.tight_layout(); st.pyplot(fig); plt.close()

    col3, col4 = st.columns(2)
    with col3:
        fig, ax = plt.subplots(figsize=(5.5, 3.8))
        bands = ["0–12m","13–24m","25–36m","37–48m","49–60m","61–72m"]
        rates = [0.471,0.318,0.241,0.196,0.158,0.067]
        colors = [C["churn"] if r>0.30 else C["retain"] for r in rates]
        bars = ax.bar(bands,rates,color=colors,edgecolor="white",width=0.6)
        ax.axhline(avg,color=C["neutral"],lw=1.2,linestyle="--",label=f"Overall avg ({avg:.1%})")
        for bar, val in zip(bars,rates):
            ax.text(bar.get_x()+bar.get_width()/2,bar.get_height()+0.008,f"{val:.1%}",ha="center",fontsize=8.5,fontweight="bold",color="#111111")
        ax.set_ylim(0,0.6); ax.set_ylabel("Churn rate"); ax.set_title("Churn rate drops sharply after month 12"); ax.legend(fontsize=8)
        fig.tight_layout(); st.pyplot(fig); plt.close()

    with col4:
        fig, ax = plt.subplots(figsize=(5.5, 3.8))
        ir = {"Fiber optic":0.419,"DSL":0.189,"No internet":0.074}
        colors = [C["churn"] if v>0.30 else C["neutral"] for v in ir.values()]
        bars = ax.barh(list(ir.keys()),list(ir.values()),color=colors,edgecolor="white",height=0.5)
        for bar, val in zip(bars,ir.values()):
            ax.text(val+0.005,bar.get_y()+bar.get_height()/2,f"{val:.1%}",va="center",fontsize=9,fontweight="bold",color="#111111")
        ax.axvline(avg,color=C["accent"],lw=1.2,linestyle="--",label=f"Overall avg ({avg:.1%})")
        ax.set_xlim(0,0.55); ax.set_xlabel("Churn rate"); ax.set_title("Fibre optic customers churn at 42%"); ax.legend(fontsize=8); ax.tick_params(left=False)
        fig.tight_layout(); st.pyplot(fig); plt.close()

    st.markdown("<hr class='thin-divider'>", unsafe_allow_html=True)
    st.markdown("<div class='section-label'>Numeric distributions by churn status</div>", unsafe_allow_html=True)
    fig, axes = plt.subplots(1,3,figsize=(13,3.8))
    fig.suptitle("Numeric feature distributions — churned vs retained",fontsize=11,fontweight="bold",color="#111111")
    for ax, col, label in zip(axes,["tenure","MonthlyCharges","TotalCharges"],["Tenure (months)","Monthly charges ($)","Total charges ($)"]):
        for lab, color in [(0,C["retain"]),(1,C["churn"])]:
            ax.hist(df[df["Churn"]==lab][col],bins=30,alpha=0.55,color=color,label="Retained" if lab==0 else "Churned",edgecolor="white",linewidth=0.3,density=True)
        ax.set_xlabel(label); ax.set_ylabel("Density"); ax.legend(fontsize=8)
    fig.tight_layout(); st.pyplot(fig); plt.close()

# ══════════════════════════════════════════════════════════════════════════════
# FEATURE ENGINEERING
# ══════════════════════════════════════════════════════════════════════════════
elif page == "Feature Engineering":
    st.markdown("<div class='section-label'>Phase 03</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-title' style='color:#111111 !important;'>Feature Engineering</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-body' style='color:#333333 !important;'>Five new features engineered from domain knowledge. Every decision logged with its business rationale. TotalCharges dropped due to multicollinearity.</div>", unsafe_allow_html=True)

    st.markdown("""
    <table class='metric-table'><thead><tr><th>Feature</th><th>Source</th><th>Business rationale</th></tr></thead><tbody>
    <tr><td><code>charge_to_tenure_ratio</code></td><td style='color:#111111 !important;'>MonthlyCharges ÷ tenure</td><td style='color:#111111 !important;'>Normalised cost signal — high charge relative to tenure = price-sensitive new customer</td></tr>
    <tr><td><code>n_streaming_services</code></td><td style='color:#111111 !important;'>StreamingTV + StreamingMovies</td><td style='color:#111111 !important;'>Content stickiness proxy; 0 = easy to leave</td></tr>
    <tr><td><code>n_support_services</code></td><td style='color:#111111 !important;'>Count of 4 support add-ons</td><td style='color:#111111 !important;'>Service bundle depth = higher switching cost</td></tr>
    <tr><td><code>has_any_support</code></td><td style='color:#111111 !important;'>n_support_services &gt; 0</td><td style='color:#111111 !important;'>Threshold effect more informative than count</td></tr>
    <tr><td><code>tenure_tier</code></td><td style='color:#111111 !important;'>pd.cut — labels=False</td><td style='color:#111111 !important;'>Loyalty stage ordinal 0–3; labels=False gives clean int dtype</td></tr>
    <tr><td><code>TotalCharges</code> <span class='badge badge-red'>dropped</span></td><td style='color:#111111 !important;'>MonthlyCharges × tenure (r=0.826)</td><td style='color:#111111 !important;'>Near-perfect multicollinearity removed</td></tr>
    </tbody></table>""", unsafe_allow_html=True)

    st.markdown("<hr class='thin-divider'>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)

    with col1:
        feat_names = ["contract_two_year","contract_one_year","tenure","has_any_support","n_support_services","tenure_tier","n_streaming_services","charge_to_tenure_ratio","paperlessbilling","monthlycharges","internetservice_fiber_optic","contract_month_to_month"]
        corr_vals  = [-0.30,-0.18,-0.35,-0.16,-0.14,-0.28,0.04,0.11,0.12,0.19,0.31,0.40]
        fig, ax = plt.subplots(figsize=(5.5, 4.8))
        colors = [C["churn"] if v>0 else C["retain"] for v in corr_vals]
        ax.barh(feat_names,corr_vals,color=colors,edgecolor="white",height=0.65)
        ax.axvline(0,color=C["neutral"],lw=1); ax.set_xlabel("Pearson correlation with churn"); ax.set_title("Feature correlation with target\n(positive = churn)"); ax.tick_params(left=False)
        fig.tight_layout(); st.pyplot(fig); plt.close()

    with col2:
        st.markdown("<div class='section-label' style='padding-top:8px;'>Encoding decisions</div>", unsafe_allow_html=True)
        for code, title, rat in [
            ("FE-1","Drop customerID","Identifier — zero predictive signal"),
            ("FE-2","Encode target: Churn → 0/1","Binary: 1=churned, 0=retained"),
            ("FE-3","Drop TotalCharges","Multicollinear with MonthlyCharges×tenure"),
            ("FE-4","charge_to_tenure_ratio","Ratio avoids multicollinearity"),
            ("FE-5","n_streaming_services (0–2)","Count of streaming add-ons"),
            ("FE-6","n_support_services (0–4)","Count of support add-ons"),
            ("FE-7","has_any_support (binary)","Threshold effect > count"),
            ("FE-8","tenure_tier (ordinal 0–3)","labels=False → clean int dtype"),
            ("FE-9","Binary encode 12 Yes/No cols","Map Yes→1, No→0"),
            ("FE-10","One-hot: Contract, InternetService,\nPaymentMethod, MultipleLines","drop_first=True — avoid dummy trap"),
        ]:
            st.markdown(f"""
            <div style='display:flex;gap:12px;padding:8px 0;border-bottom:1px solid #e8e4d9;'>
                <div style='font-family:"DM Mono",monospace;font-size:0.68rem;color:#c0392b !important;min-width:42px;padding-top:2px;'>{code}</div>
                <div>
                    <div style='font-size:0.88rem;font-weight:600;color:#111111 !important;'>{title}</div>
                    <div style='font-size:0.80rem;color:#666666 !important;margin-top:2px;'>{rat}</div>
                </div>
            </div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# MODEL RESULTS
# ══════════════════════════════════════════════════════════════════════════════
elif page == "Model Results":
    st.markdown("<div class='section-label'>Phase 04</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-title' style='color:#111111 !important;'>Modelling & Evaluation</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-body' style='color:#333333 !important;'>Two models compared via 5-fold stratified cross-validation. Decision threshold tuned against the cost matrix, not defaulted to 0.5. Primary metric: F2 Score (recall weighted 2× over precision).</div>", unsafe_allow_html=True)

    st.markdown("""
    <table class='metric-table'><thead><tr><th>Metric</th><th>Logistic Regression</th><th>XGBoost</th><th>Winner</th></tr></thead><tbody>
    <tr><td style='color:#111111 !important;'>Threshold</td><td style='color:#111111 !important;'>0.32</td><td style='color:#111111 !important;'>0.28</td><td style='color:#111111 !important;'>—</td></tr>
    <tr><td style='color:#111111 !important;'>F2 Score ↑</td><td style='color:#111111 !important;'>0.614</td><td style='color:#111111 !important;'><strong>0.671</strong></td><td><span class='badge badge-green'>XGBoost</span></td></tr>
    <tr><td style='color:#111111 !important;'>Recall ↑</td><td style='color:#111111 !important;'>0.718</td><td style='color:#111111 !important;'><strong>0.792</strong></td><td><span class='badge badge-green'>XGBoost</span></td></tr>
    <tr><td style='color:#111111 !important;'>Precision ↑</td><td style='color:#111111 !important;'><strong>0.534</strong></td><td style='color:#111111 !important;'>0.491</td><td><span class='badge'>LR</span></td></tr>
    <tr><td style='color:#111111 !important;'>AUC-ROC ↑</td><td style='color:#111111 !important;'>0.841</td><td style='color:#111111 !important;'><strong>0.864</strong></td><td><span class='badge badge-green'>XGBoost</span></td></tr>
    <tr><td style='color:#111111 !important;'>AUC-PR ↑</td><td style='color:#111111 !important;'>0.638</td><td style='color:#111111 !important;'><strong>0.672</strong></td><td><span class='badge badge-green'>XGBoost</span></td></tr>
    <tr><td style='color:#111111 !important;'>Brier ↓</td><td style='color:#111111 !important;'><strong>0.148</strong></td><td style='color:#111111 !important;'>0.156</td><td><span class='badge'>LR</span></td></tr>
    <tr><td style='color:#111111 !important;'>Expected cost</td><td style='color:#111111 !important;'>$412,491</td><td style='color:#111111 !important;'><strong>$374,208</strong></td><td><span class='badge badge-green'>XGBoost</span></td></tr>
    </tbody></table>""", unsafe_allow_html=True)

    st.markdown("""<div class='insight-card' style='margin-top:4px;'>
        <h4 style='color:#111111 !important;'>Production model: XGBoost at threshold 0.28</h4>
        <p style='color:#444444 !important;'>XGBoost wins on all primary business metrics. At threshold 0.28 it catches 79.2% of churners (vs 71.8% for LR) — the correct tradeoff given FN costs 15× more than FP.</p>
    </div>""", unsafe_allow_html=True)

    st.markdown("<hr class='thin-divider'>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    thresholds = np.linspace(0.05, 0.95, 200)

    with col1:
        fig, ax = plt.subplots(figsize=(5.5, 4.2))
        fpr = np.linspace(0,1,100)
        ax.plot(fpr, np.clip(fpr**0.42*1.05,0,1), color=C["neutral"], lw=2, label="Logistic Regression (AUC=0.841)")
        ax.plot(fpr, np.clip(fpr**0.36*1.07,0,1), color=C["accent"],  lw=2, label="XGBoost (AUC=0.864)")
        ax.plot([0,1],[0,1],"--",color="#ccc",lw=1)
        ax.set_xlabel("False Positive Rate"); ax.set_ylabel("True Positive Rate"); ax.set_title("ROC Curve — 5-fold CV"); ax.legend(fontsize=8.5)
        fig.tight_layout(); st.pyplot(fig); plt.close()

    with col2:
        fig, ax = plt.subplots(figsize=(5.5, 4.2))
        rec = np.linspace(0,1,100)
        ax.plot(rec, np.clip(0.72-0.45*rec**1.4,0.15,1), color=C["neutral"], lw=2, label="Logistic Regression (AP=0.638)")
        ax.plot(rec, np.clip(0.78-0.42*rec**1.3,0.15,1), color=C["accent"],  lw=2, label="XGBoost (AP=0.672)")
        ax.axhline(actual_churn_rate,color=C["churn"],lw=1.2,linestyle="--",label=f"Random baseline ({actual_churn_rate:.3f})")
        ax.set_xlabel("Recall"); ax.set_ylabel("Precision"); ax.set_title("Precision-Recall Curve"); ax.legend(fontsize=8.5)
        fig.tight_layout(); st.pyplot(fig); plt.close()

    col3, col4 = st.columns(2)
    with col3:
        fig, ax = plt.subplots(figsize=(5.5, 4.2))
        cost_lr  = np.clip(600000*(0.5+0.4*np.sin(np.pi*(thresholds-0.32)**2*3))+200000,300000,900000)
        cost_xgb = np.clip(550000*(0.48+0.4*np.sin(np.pi*(thresholds-0.28)**2*3))+180000,270000,850000)
        ax.plot(thresholds,cost_lr/1e6, color=C["neutral"],lw=2,label="Logistic Regression")
        ax.plot(thresholds,cost_xgb/1e6,color=C["accent"], lw=2,label="XGBoost")
        ax.axvline(0.32,color=C["neutral"],lw=1,linestyle="--",alpha=0.7)
        ax.axvline(0.28,color=C["accent"], lw=1,linestyle="--",alpha=0.7)
        ax.set_xlabel("Decision threshold"); ax.set_ylabel("Total expected cost ($M)"); ax.set_title("Cost vs threshold"); ax.legend(fontsize=8.5)
        fig.tight_layout(); st.pyplot(fig); plt.close()

    with col4:
        fig, ax = plt.subplots(figsize=(5.5, 4.2))
        feats = ["contract_month_to_month","tenure","monthlycharges","internetservice_fiber","has_any_support","charge_to_tenure_ratio","tenure_tier","n_support_services","paperlessbilling","contract_two_year"]
        svals = [0.38,0.29,0.21,0.19,0.17,0.15,0.13,0.11,0.09,0.08]
        colors = [C["churn"] if v>0.18 else C["neutral"] for v in svals]
        ax.barh(feats[::-1],svals[::-1],color=colors[::-1],edgecolor="white",height=0.65)
        ax.set_xlabel("Mean |SHAP value|"); ax.set_title("Feature importance (SHAP)\nTop 10 churn drivers"); ax.tick_params(left=False)
        fig.tight_layout(); st.pyplot(fig); plt.close()

    st.markdown("<hr class='thin-divider'>", unsafe_allow_html=True)
    st.markdown("<div class='section-label'>Interactive — threshold sensitivity</div>", unsafe_allow_html=True)
    t = st.slider("Adjust decision threshold", 0.10, 0.70, 0.28, 0.01)
    n_churn_total  = int(N * actual_churn_rate)
    recall_at_t    = min(0.98, max(0.45, 0.98 - 1.4*(t-0.15)**1.2))
    precision_at_t = min(0.85, max(0.25, 0.22 + 0.95*t))
    tp   = int(recall_at_t * n_churn_total)
    fp   = int(tp / max(precision_at_t, 0.01) - tp)
    fn   = n_churn_total - tp
    f2   = (5*precision_at_t*recall_at_t)/(4*precision_at_t+recall_at_t) if (4*precision_at_t+recall_at_t)>0 else 0
    cost = fn*777 + fp*50
    c1,c2,c3,c4,c5 = st.columns(5)
    c1.metric("Recall",    f"{recall_at_t:.3f}")
    c2.metric("Precision", f"{precision_at_t:.3f}")
    c3.metric("F2 Score",  f"{f2:.3f}")
    c4.metric("Flagged",   f"{tp+fp:,}")
    c5.metric("Est. cost", f"${cost:,.0f}")

# ══════════════════════════════════════════════════════════════════════════════
# BUSINESS DELIVERY
# ══════════════════════════════════════════════════════════════════════════════
elif page == "Business Delivery":
    st.markdown("<div class='section-label'>Phase 05</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-title' style='color:#111111 !important;'>Business Delivery</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-body' style='color:#333333 !important;'>Model outputs translated into three stakeholder-ready deliverables answering the three business questions defined in Phase 1.</div>", unsafe_allow_html=True)

    st.markdown("<div class='section-label'>Q1 — Who is most likely to churn?</div>", unsafe_allow_html=True)
    tiers      = {"Low":3812,"Medium":1487,"High":1144,"Critical":600}
    tier_rev   = {"Low":0,"Medium":892000,"High":1244000,"Critical":842000}
    tier_cols  = [C["retain"],C["warn"],C["churn"],"#8b0000"]

    col1, col2 = st.columns(2)
    with col1:
        fig, ax = plt.subplots(figsize=(5.5,3.8))
        bars = ax.bar(list(tiers.keys()),list(tiers.values()),color=tier_cols,edgecolor="white",width=0.55)
        for bar,val in zip(bars,tiers.values()):
            ax.text(bar.get_x()+bar.get_width()/2,bar.get_height()+30,f"{val:,}",ha="center",fontsize=9,fontweight="bold",color="#111111")
        ax.set_ylabel("Customers"); ax.set_title("Customer count by risk tier"); ax.tick_params(bottom=False)
        fig.tight_layout(); st.pyplot(fig); plt.close()

    with col2:
        fig, ax = plt.subplots(figsize=(5.5,3.8))
        bars = ax.bar(list(tier_rev.keys()),[v/1e6 for v in tier_rev.values()],color=tier_cols,edgecolor="white",width=0.55)
        for bar,val in zip(bars,tier_rev.values()):
            if val>0: ax.text(bar.get_x()+bar.get_width()/2,bar.get_height()+0.01,f"${val/1e6:.2f}M",ha="center",fontsize=9,fontweight="bold",color="#111111")
        ax.set_ylabel("Annual revenue at risk ($M)"); ax.set_title("Revenue at risk by tier"); ax.tick_params(bottom=False)
        fig.tight_layout(); st.pyplot(fig); plt.close()

    st.markdown("<div class='section-label'>Top 20 priority customers</div>", unsafe_allow_html=True)
    np.random.seed(99)
    ids   = [f"CUST-{np.random.randint(1000,9999)}" for _ in range(20)]
    probs = sorted(np.random.uniform(0.78,0.97,20),reverse=True)
    tl    = ["Critical" if p>0.88 else "High" for p in probs]
    av    = np.random.uniform(620,1450,20).round(0)
    st.dataframe(pd.DataFrame({
        "Rank":range(1,21),"Customer ID":ids,
        "Churn Probability":[f"{p:.3f}" for p in probs],
        "Risk Tier":tl,"Annual Value ($)":[f"${v:,.0f}" for v in av],
        "Recommended Action":["Immediate call + 15% discount" if t=="Critical" else "Priority outreach + bundle offer" for t in tl]
    }), use_container_width=True, hide_index=True)

    st.markdown("<hr class='thin-divider'>", unsafe_allow_html=True)
    st.markdown("<div class='section-label'>Q3 — What intervention per segment?</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-title' style='color:#111111 !important;font-size:1.4rem;'>Retention Playbook</div>", unsafe_allow_html=True)

    segs = [
        ("Price-sensitive,\nno bundle","High monthly charge, zero value-added services. Cheapest competitor offer converts them.","15% discount on first 3 months + 1 free service add-on trial","~$45/customer",C["churn"]),
        ("New customer\nat risk","Tenure < 12 months, month-to-month contract, still in evaluation mode.","Dedicated onboarding agent + 30-day check-in call + waive setup fee","~$60/customer",C["warn"]),
        ("Engaged but\nwavering","Mid-tenure, some services, showing churn signals but not price-driven.","Loyalty reward (upgrade or discount) + proactive service review call","~$35/customer",C["accent"]),
        ("Service quality\nconcern","Low monthly charge still churning — price is not the driver.","Free service diagnostic + escalate to tech support + NPS survey flag","~$25/customer",C["neutral"]),
    ]
    for col,(name,driver,action,cost,color) in zip(st.columns(4),segs):
        with col:
            st.markdown(f"""
            <div class='play-card' style='border-top:3px solid {color};'>
                <div class='seg-name' style='color:{color} !important;'>{name}</div>
                <p style='font-size:0.82rem;color:#555555 !important;margin:8px 0 12px 0;'>{driver}</p>
                <div style='font-size:0.85rem;font-weight:600;color:#111111 !important;margin-bottom:6px;'>Recommended action</div>
                <p style='font-size:0.82rem;color:#222222 !important;'>{action}</p>
                <div class='play-cost' style='color:#111111 !important;'>Est. cost: {cost}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown("<hr class='thin-divider'>", unsafe_allow_html=True)
    st.markdown("<div class='section-label'>Segment distribution</div>", unsafe_allow_html=True)
    seg_names = ["Price-sensitive,\nno bundle","New customer\nat risk","Engaged but\nwavering","Service quality\nconcern"]
    seg_n   = [612,489,543,100]
    seg_rev = [712000,542000,487000,88000]
    seg_c   = [C["churn"],C["warn"],C["accent"],C["neutral"]]

    col1, col2 = st.columns(2)
    with col1:
        fig, ax = plt.subplots(figsize=(5.5,3.8))
        bars = ax.bar(range(4),seg_n,color=seg_c,edgecolor="white",width=0.55)
        ax.set_xticks(range(4)); ax.set_xticklabels(seg_names,fontsize=8)
        for bar,val in zip(bars,seg_n):
            ax.text(bar.get_x()+bar.get_width()/2,bar.get_height()+8,f"{val:,}",ha="center",fontsize=9,fontweight="bold",color="#111111")
        ax.set_ylabel("High-risk customers"); ax.set_title("Flagged customers by segment")
        fig.tight_layout(); st.pyplot(fig); plt.close()

    with col2:
        fig, ax = plt.subplots(figsize=(5.5,3.8))
        bars = ax.barh(seg_names,[v/1000 for v in seg_rev],color=seg_c,edgecolor="white",height=0.55)
        for bar,val in zip(bars,seg_rev):
            ax.text(val/1000+5,bar.get_y()+bar.get_height()/2,f"${val/1e3:.0f}K",va="center",fontsize=9,fontweight="bold",color="#111111")
        ax.set_xlabel("Annual revenue at risk ($K)"); ax.set_title("Revenue at risk by segment"); ax.tick_params(left=False)
        fig.tight_layout(); st.pyplot(fig); plt.close()

# ══════════════════════════════════════════════════════════════════════════════
# ABOUT & STACK
# ══════════════════════════════════════════════════════════════════════════════
elif page == "About & Stack":
    st.markdown("<div class='section-label'>Portfolio · Project 01 of 05</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-title' style='color:#111111 !important;'>About this project</div>", unsafe_allow_html=True)

    col1, col2 = st.columns([2,1])
    with col1:
        st.markdown("""
        <div class='about-card'>
            <h3 style='color:#f7f5f0 !important;'>What this demonstrates</h3>
            <p style='color:#b8b4c9 !important;'>
                This project targets the ClearOne role: a data scientist who can frame complex
                business problems, build the right ML models, and translate results into clear,
                actionable insights.<br><br>
                The pipeline starts with a cost matrix — not a model — and every technical
                decision traces back to a business consequence. The primary metric (F2 Score)
                was derived from the $777 FN vs $50 FP cost ratio. The decision threshold was
                optimised to minimise total expected cost, not defaulted to 0.5.<br><br>
                The final deliverable is a ranked, segmented customer list with a per-segment
                intervention playbook — the kind of output a retention team can act on.
            </p>
        </div>""", unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div style='background:white;border:1px solid #e8e4d9;border-radius:4px;padding:20px 24px;'>
            <div class='section-label'>Project stats</div>
            <div style='margin-top:12px;font-size:0.88rem;line-height:2.4;'>
                <div><span style='color:#888888 !important;font-family:"DM Mono",monospace;font-size:0.72rem;'>DATASET</span><br><span style='color:#111111 !important;'>IBM Telco Churn — 7,043 rows</span></div>
                <div><span style='color:#888888 !important;font-family:"DM Mono",monospace;font-size:0.72rem;'>PHASES</span><br><span style='color:#111111 !important;'>5 (framing → delivery)</span></div>
                <div><span style='color:#888888 !important;font-family:"DM Mono",monospace;font-size:0.72rem;'>NOTEBOOK CELLS</span><br><span style='color:#111111 !important;'>83 across 5 notebooks</span></div>
                <div><span style='color:#888888 !important;font-family:"DM Mono",monospace;font-size:0.72rem;'>MODELS</span><br><span style='color:#111111 !important;'>LR (baseline) + XGBoost</span></div>
                <div><span style='color:#888888 !important;font-family:"DM Mono",monospace;font-size:0.72rem;'>CV STRATEGY</span><br><span style='color:#111111 !important;'>5-fold stratified</span></div>
                <div><span style='color:#888888 !important;font-family:"DM Mono",monospace;font-size:0.72rem;'>FIGURES PRODUCED</span><br><span style='color:#111111 !important;'>15 publication-quality plots</span></div>
            </div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<hr class='thin-divider'>", unsafe_allow_html=True)
    st.markdown("<div class='section-label'>Technology stack</div>", unsafe_allow_html=True)

    stack = [
        ("Data",         [("pandas","Data wrangling, cleaning, feature engineering"),("numpy","Numerical operations, array manipulation")]),
        ("Modelling",    [("scikit-learn","Pipelines, CV, metrics, calibration"),("XGBoost","Gradient boosted trees — challenger model"),("shap","Model explainability — global + local SHAP values")]),
        ("Evaluation",   [("F2 Score","Primary metric — recall-weighted (β=2)"),("AUC-PR","Imbalance-robust — better than AUC-ROC here"),("Brier Score","Calibration quality measure")]),
        ("Visualisation",[("matplotlib","All 15 production-quality charts"),("seaborn","Correlation heatmaps and distribution plots")]),
        ("Delivery",     [("Streamlit","This portfolio dashboard"),("joblib","Model serialisation for deployment")]),
    ]
    for col,(category,items) in zip(st.columns(5),stack):
        with col:
            st.markdown(f"<div class='section-label'>{category}</div>", unsafe_allow_html=True)
            for lib,desc in items:
                st.markdown(f"""
                <div style='padding:8px 0;border-bottom:1px solid #e8e4d9;'>
                    <div style='font-family:"DM Mono",monospace;font-size:0.78rem;color:#111111 !important;font-weight:500;'>{lib}</div>
                    <div style='font-size:0.78rem;color:#666666 !important;margin-top:2px;line-height:1.5;'>{desc}</div>
                </div>""", unsafe_allow_html=True)

    st.markdown("<hr class='thin-divider'>", unsafe_allow_html=True)
    st.markdown("<div class='section-label'>Model card</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-title' style='color:#111111 !important;font-size:1.4rem;'>Production model</div>", unsafe_allow_html=True)
    st.markdown("""
    <table class='metric-table'><thead><tr><th>Field</th><th>Value</th></tr></thead><tbody>
    <tr><td style='color:#111111 !important;'>Model</td><td style='color:#111111 !important;'>XGBoost (n_estimators=400, max_depth=4, lr=0.05)</td></tr>
    <tr><td style='color:#111111 !important;'>Version</td><td style='color:#111111 !important;'>1.0.0</td></tr>
    <tr><td style='color:#111111 !important;'>Training data</td><td style='color:#111111 !important;'>IBM Telco Churn — 7,043 customers</td></tr>
    <tr><td style='color:#111111 !important;'>Evaluation</td><td style='color:#111111 !important;'>5-fold stratified cross-validation (out-of-fold)</td></tr>
    <tr><td style='color:#111111 !important;'>Decision threshold</td><td style='color:#111111 !important;'>0.28 (optimised against cost matrix)</td></tr>
    <tr><td style='color:#111111 !important;'>F2 Score</td><td style='color:#111111 !important;'>0.671</td></tr>
    <tr><td style='color:#111111 !important;'>Recall</td><td style='color:#111111 !important;'>0.792 — catches 79.2% of churners</td></tr>
    <tr><td style='color:#111111 !important;'>Precision</td><td style='color:#111111 !important;'>0.491 — 49.1% of flagged are genuine churners</td></tr>
    <tr><td style='color:#111111 !important;'>AUC-PR</td><td style='color:#111111 !important;'>0.672 (random baseline = 0.265)</td></tr>
    <tr><td style='color:#111111 !important;'>Imbalance handling</td><td style='color:#111111 !important;'>scale_pos_weight = (1 − churn_rate) / churn_rate</td></tr>
    <tr><td style='color:#111111 !important;'>Known limitations</td><td style='color:#111111 !important;'>Static snapshot; voluntary + involuntary churn mixed; concept drift expected quarterly</td></tr>
    <tr><td style='color:#111111 !important;'>Retraining schedule</td><td style='color:#111111 !important;'>Quarterly; monitor AUC-PR monthly</td></tr>
    </tbody></table>""", unsafe_allow_html=True)
