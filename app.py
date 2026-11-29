import streamlit as st
import pandas as pd
import html

from src.prediction import predict_sentiment
from src.visualization import (
    create_sentiment_pie_chart,
    create_sentiment_bar_chart
)

st.set_page_config(
    page_title="Product Review Analyzer",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
:root {
    --bg-page: #0B0E14;
    --bg-sidebar: #080A0F;
    --bg-card: #121620;
    --bg-card-secondary: #161B26;
    --bg-card-hover: #192030;
    --border-color: #1F2536;
    --border-hover: #2B3448;
    --accent-pink: #FF2D78;
    --accent-purple: #8B5CF6;
    --accent-cyan: #06B6D4;
    --text-primary: #F8FAFC;
    --text-secondary: #94A3B8;
    --text-muted: #64748B;
}

.stApp, [data-testid="stMain"] {
    background-color: var(--bg-page) !important;
    color: var(--text-primary) !important;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
}

.block-container {
    max-width: 1360px;
    padding: 2rem 2.5rem 3rem;
}

.stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp p, .stApp span, .stApp label {
    color: var(--text-primary);
}

.stApp h1 {
    font-size: 2.15rem;
    font-weight: 750;
    letter-spacing: -0.6px;
    margin-bottom: 0.25rem;
}

[data-testid="stCaptionContainer"] p {
    color: var(--text-secondary);
    font-size: 0.92rem;
    margin-bottom: 1.25rem;
}

section[data-testid="stSidebar"],
section[data-testid="stSidebar"] > div {
    background-color: var(--bg-sidebar) !important;
}

section[data-testid="stSidebar"] {
    border-right: 1px solid var(--border-color) !important;
}

section[data-testid="stSidebar"] [data-testid="stSidebarContent"] {
    padding: 1.25rem 1rem 1.75rem;
}

.sidebar-brand {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    padding: 0.4rem 0.25rem 1.5rem;
}

.sidebar-brand-icon {
    width: 38px;
    height: 38px;
    border-radius: 10px;
    background: linear-gradient(135deg, #FF2D78 0%, #8B5CF6 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.15rem;
    box-shadow: 0 4px 14px rgba(255, 45, 120, 0.35);
}

.sidebar-brand-text h2 {
    color: #FFFFFF !important;
    font-size: 1.05rem;
    font-weight: 750;
    letter-spacing: -0.3px;
    margin: 0;
    line-height: 1.2;
}

.sidebar-brand-text p {
    color: var(--accent-pink) !important;
    font-size: 0.62rem;
    font-weight: 750;
    letter-spacing: 1.8px;
    margin: 0.15rem 0 0;
    text-transform: uppercase;
}

.sidebar-section {
    color: var(--text-muted) !important;
    font-size: 0.65rem;
    font-weight: 750;
    letter-spacing: 1.5px;
    margin: 0.5rem 0 0.75rem 0.2rem;
    text-transform: uppercase;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] > div {
    gap: 0.4rem;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label {
    background: transparent;
    border: 1px solid transparent;
    border-radius: 10px;
    padding: 0.75rem 0.85rem;
    transition: all 160ms ease;
    cursor: pointer;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label:hover {
    background: #121620 !important;
    border-color: #22293C !important;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label:has(input:checked) {
    background: linear-gradient(135deg, rgba(255, 45, 120, 0.14), rgba(139, 92, 246, 0.08)) !important;
    border-color: rgba(255, 45, 120, 0.4) !important;
    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.25);
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label > div:first-child {
    display: none;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label p {
    color: var(--text-secondary);
    font-size: 0.88rem;
    font-weight: 550;
    transition: color 160ms ease;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label:has(input:checked) p {
    color: #FFFFFF !important;
    font-weight: 650;
}

.sidebar-divider {
    border: 0;
    border-top: 1px solid var(--border-color);
    margin: 1.5rem 0 1.25rem;
}

.sidebar-about-card {
    background: linear-gradient(145deg, #121620, #0D1017);
    border: 1px solid var(--border-color);
    border-radius: 14px;
    padding: 1.1rem;
    position: relative;
    overflow: hidden;
}

.sidebar-about-card::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 2px;
    background: linear-gradient(90deg, #FF2D78, #8B5CF6);
}

.sidebar-about-kicker {
    display: inline-block;
    padding: 0.2rem 0.5rem;
    border-radius: 5px;
    background: rgba(255, 45, 120, 0.12);
    color: var(--accent-pink) !important;
    font-size: 0.62rem;
    font-weight: 750;
    letter-spacing: 0.8px;
    margin: 0 0 0.65rem;
}

.sidebar-about-name {
    color: #FFFFFF !important;
    font-size: 0.92rem;
    font-weight: 700;
    margin: 0 0 0.4rem;
}

.sidebar-about-description {
    color: var(--text-secondary) !important;
    font-size: 0.76rem;
    line-height: 1.55;
    margin: 0 0 0.85rem;
}

.sidebar-spec-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0.38rem 0;
    border-top: 1px solid #1A2030;
}

.sidebar-spec-label {
    color: var(--text-muted) !important;
    font-size: 0.7rem;
    font-weight: 500;
}

.sidebar-spec-value {
    color: #E2E8F0 !important;
    font-size: 0.72rem;
    font-weight: 600;
}

[data-testid="stMetric"] {
    background: var(--bg-card) !important;
    border: 1px solid var(--border-color) !important;
    border-radius: 14px !important;
    padding: 1.15rem 1.25rem !important;
    min-height: 110px !important;
    box-shadow: 0 4px 16px rgba(0, 0, 0, 0.25) !important;
    transition: transform 160ms ease, border-color 160ms ease !important;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-2px);
    border-color: var(--border-hover) !important;
}

[data-testid="stMetricLabel"] p {
    color: var(--text-secondary) !important;
    font-size: 0.82rem !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"] div {
    color: #FFFFFF !important;
    font-size: 1.95rem !important;
    font-weight: 750 !important;
    letter-spacing: -0.5px;
    margin-top: 0.25rem;
}

.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(135deg, #FF2D78 0%, #8B5CF6 100%) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 650 !important;
    font-size: 0.9rem !important;
    padding: 0.6rem 1.4rem !important;
    box-shadow: 0 4px 14px rgba(255, 45, 120, 0.3) !important;
    transition: all 160ms ease !important;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    box-shadow: 0 6px 20px rgba(255, 45, 120, 0.45) !important;
    transform: translateY(-1px) !important;
    filter: brightness(1.08) !important;
}

.stButton > button:active,
.stFormSubmitButton > button:active {
    transform: translateY(0px) !important;
}

.stTextArea textarea,
.stTextInput input {
    background: var(--bg-card) !important;
    border: 1px solid var(--border-color) !important;
    border-radius: 10px !important;
    color: var(--text-primary) !important;
    font-size: 0.9rem !important;
    padding: 0.8rem 0.95rem !important;
    transition: border-color 160ms ease, box-shadow 160ms ease !important;
}

.stTextArea textarea:focus,
.stTextInput input:focus {
    border-color: var(--accent-pink) !important;
    box-shadow: 0 0 0 1px var(--accent-pink), 0 0 12px rgba(255, 45, 120, 0.25) !important;
}

.stSelectbox [data-baseweb="select"] > div {
    background: var(--bg-card) !important;
    border: 1px solid var(--border-color) !important;
    border-radius: 10px !important;
    color: var(--text-primary) !important;
}

.stSelectbox [data-baseweb="select"] span {
    color: var(--text-primary) !important;
}

[data-testid="stFileUploader"] {
    background: var(--bg-card) !important;
    border: 1px dashed #2A3348 !important;
    border-radius: 14px !important;
    padding: 1.1rem !important;
    transition: border-color 160ms ease !important;
}

[data-testid="stFileUploader"]:hover {
    border-color: var(--accent-pink) !important;
}

[data-testid="stFileUploader"] section {
    background: transparent !important;
}

[data-testid="stFileUploader"] section button {
    background: #181E2C !important;
    border: 1px solid var(--border-color) !important;
    color: #FFFFFF !important;
    border-radius: 8px !important;
}

[data-testid="stFileUploader"] section button:hover {
    border-color: var(--accent-pink) !important;
    color: var(--accent-pink) !important;
}

[data-testid="stDataFrame"] {
    border: 1px solid var(--border-color) !important;
    border-radius: 12px !important;
    overflow: hidden !important;
    background: var(--bg-card) !important;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background: var(--bg-card) !important;
    border: 1px solid var(--border-color) !important;
    border-radius: 14px !important;
    padding: 0.75rem !important;
}

[data-testid="stAlert"] {
    border-radius: 12px !important;
    border-width: 1px !important;
    border-style: solid !important;
}

div[data-testid="stAlert"]:has([data-testid="stNotificationContentSuccess"]) {
    background: rgba(6, 182, 212, 0.1) !important;
    border-color: rgba(6, 182, 212, 0.3) !important;
    color: #E2E8F0 !important;
}

div[data-testid="stAlert"]:has([data-testid="stNotificationContentError"]) {
    background: rgba(255, 45, 120, 0.1) !important;
    border-color: rgba(255, 45, 120, 0.3) !important;
    color: #E2E8F0 !important;
}

div[data-testid="stAlert"]:has([data-testid="stNotificationContentInfo"]) {
    background: rgba(139, 92, 246, 0.1) !important;
    border-color: rgba(139, 92, 246, 0.3) !important;
    color: #E2E8F0 !important;
}

div[data-testid="stAlert"]:has([data-testid="stNotificationContentWarning"]) {
    background: rgba(245, 158, 11, 0.1) !important;
    border-color: rgba(245, 158, 11, 0.3) !important;
    color: #E2E8F0 !important;
}

[data-testid="stProgress"] > div > div > div > div {
    background: linear-gradient(90deg, #FF2D78, #8B5CF6) !important;
}

header[data-testid="stHeader"] {
    background: transparent !important;
}

.empty-state-card {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: 14px;
    padding: 2.25rem 1.5rem;
    text-align: center;
    margin: 0.5rem 0 1rem;
}

.empty-state-icon {
    font-size: 2.4rem;
    margin-bottom: 0.6rem;
}

.empty-state-title {
    color: #FFFFFF !important;
    font-size: 1.1rem;
    font-weight: 700;
    margin: 0 0 0.45rem;
}

.empty-state-desc {
    color: var(--text-secondary) !important;
    font-size: 0.85rem;
    max-width: 520px;
    margin: 0 auto;
    line-height: 1.55;
}

.about-analysis-card {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: 14px;
    padding: 1.4rem;
    margin-top: 0.5rem;
}

.card-kicker {
    display: inline-block;
    padding: 0.2rem 0.5rem;
    border-radius: 5px;
    background: rgba(139, 92, 246, 0.12);
    color: var(--accent-purple);
    font-size: 0.64rem;
    font-weight: 750;
    letter-spacing: 0.8px;
    margin-bottom: 0.5rem;
}

.card-title {
    color: #FFFFFF !important;
    font-size: 1.15rem;
    font-weight: 700;
    margin: 0 0 0.5rem;
}

.card-description {
    color: var(--text-secondary);
    font-size: 0.86rem;
    line-height: 1.6;
    margin: 0 0 1rem;
}

.sentiment-pill-row {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 0.85rem;
}

.sentiment-pill {
    display: flex;
    align-items: flex-start;
    gap: 0.75rem;
    padding: 0.85rem 1rem;
    border-radius: 10px;
    background: #161B26;
    border: 1px solid var(--border-color);
}

.positive-pill {
    border-left: 3px solid var(--accent-cyan);
}

.negative-pill {
    border-left: 3px solid var(--accent-pink);
}

.pill-dot {
    width: 9px;
    height: 9px;
    border-radius: 50%;
    margin-top: 0.35rem;
    flex-shrink: 0;
}

.positive-pill .pill-dot {
    background-color: var(--accent-cyan);
    box-shadow: 0 0 8px var(--accent-cyan);
}

.negative-pill .pill-dot {
    background-color: var(--accent-pink);
    box-shadow: 0 0 8px var(--accent-pink);
}

.pill-text strong {
    display: block;
    color: #FFFFFF;
    font-size: 0.88rem;
    font-weight: 650;
    margin-bottom: 0.15rem;
}

.pill-text span {
    color: var(--text-secondary);
    font-size: 0.78rem;
    line-height: 1.4;
}

.result-card {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: 14px;
    padding: 1.4rem;
    margin: 1rem 0;
}

.result-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    padding: 0.45rem 1.1rem;
    border-radius: 9999px;
    font-size: 0.88rem;
    font-weight: 700;
    letter-spacing: 0.3px;
    margin-bottom: 1.1rem;
}

.badge-positive {
    background: rgba(6, 182, 212, 0.12);
    border: 1px solid rgba(6, 182, 212, 0.35);
    color: var(--accent-cyan);
    box-shadow: 0 0 16px rgba(6, 182, 212, 0.2);
}

.badge-negative {
    background: rgba(255, 45, 120, 0.12);
    border: 1px solid rgba(255, 45, 120, 0.35);
    color: var(--accent-pink);
    box-shadow: 0 0 16px rgba(255, 45, 120, 0.2);
}

.review-detail-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 1rem;
}

.review-box {
    background: #161B26;
    border: 1px solid var(--border-color);
    border-radius: 10px;
    padding: 0.95rem 1.1rem;
}

.review-box-label {
    color: var(--text-muted);
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-bottom: 0.45rem;
}

.review-box-content {
    color: #F8FAFC;
    font-size: 0.88rem;
    line-height: 1.55;
}

.review-box-content.preprocessed {
    color: #38BDF8;
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 0.84rem;
}

.app-footer {
    color: var(--text-muted);
    font-size: 0.72rem;
    text-align: center;
    padding: 2.5rem 0 0.5rem;
    letter-spacing: 0.3px;
}

@media (max-width: 900px) {
    .block-container {
        padding: 1.5rem 1rem 2.5rem;
    }
}
</style>
""", unsafe_allow_html=True)

if "analysis_results" not in st.session_state:
    st.session_state.analysis_results = pd.DataFrame(
        columns=[
            "original_review",
            "cleaned_review",
            "sentiment",
            "source"
        ]
    )

def save_analysis(result, source):
    new_result = {
        "original_review": result["original_review"],
        "cleaned_review": result["cleaned_review"],
        "sentiment": result["sentiment"],
        "source": source
    }
    new_df = pd.DataFrame([new_result])
    st.session_state.analysis_results = pd.concat(
        [
            st.session_state.analysis_results,
            new_df
        ],
        ignore_index=True
    )

def show_footer():
    st.markdown("""
        <div class="app-footer">
            Product Review Analyzer &bull; Multinomial Naive Bayes &bull; TF-IDF
        </div>
    """, unsafe_allow_html=True)

with st.sidebar:
    st.markdown("""
        <div class="sidebar-brand">
            <div class="sidebar-brand-icon">◈</div>
            <div class="sidebar-brand-text">
                <h2>Product Review</h2>
                <p>ANALYZER</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<p class="sidebar-section">MAIN MENU</p>',
        unsafe_allow_html=True
    )

    selected_page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Prediksi Manual",
            "Analisis Dataset"
        ],
        format_func=lambda x: {
            "Dashboard": "▦  Dashboard",
            "Prediksi Manual": "✦  Prediksi Manual",
            "Analisis Dataset": "▤  Analisis Dataset"
        }[x],
        label_visibility="collapsed"
    )

    st.markdown(
        '<hr class="sidebar-divider">',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="sidebar-about-card">
            <span class="sidebar-about-kicker">ABOUT THIS PROJECT</span>
            <div class="sidebar-about-name">Product Review Analyzer</div>
            <div class="sidebar-about-description">
                Analisis sentimen ulasan produk marketplace untuk memahami persepsi dan feedback pelanggan.
            </div>
            <div class="sidebar-spec-row">
                <span class="sidebar-spec-label">Model</span>
                <span class="sidebar-spec-value">Multinomial Naive Bayes</span>
            </div>
            <div class="sidebar-spec-row">
                <span class="sidebar-spec-label">Feature</span>
                <span class="sidebar-spec-value">TF-IDF Vectorizer</span>
            </div>
            <div class="sidebar-spec-row">
                <span class="sidebar-spec-label">Output</span>
                <span class="sidebar-spec-value">Positive / Negative</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

if selected_page == "Dashboard":
    st.title("Product Review Analyzer")
    st.caption("Overview of marketplace product review sentiment analysis.")

    results = st.session_state.analysis_results.copy()
    total_reviews = len(results)

    positive_count = (
        int(results["sentiment"].eq("Positive").sum())
        if total_reviews > 0 else 0
    )

    negative_count = (
        int(results["sentiment"].eq("Negative").sum())
        if total_reviews > 0 else 0
    )

    positive_rate = (
        positive_count / total_reviews * 100
        if total_reviews > 0 else 0.0
    )

    st.markdown("### Analysis Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Reviews", f"{total_reviews:,}")

    with col2:
        st.metric("Positive Reviews", f"{positive_count:,}")

    with col3:
        st.metric("Negative Reviews", f"{negative_count:,}")

    with col4:
        st.metric("Positive Rate", f"{positive_rate:.1f}%")

    st.markdown("")
    st.markdown("### Sentiment Distribution")

    if total_reviews > 0:
        chart_col1, chart_col2 = st.columns(2)

        with chart_col1:
            with st.container(border=True):
                st.markdown("**Sentiment Proportion**")
                pie_chart = create_sentiment_pie_chart(results)
                st.plotly_chart(pie_chart, use_container_width=True)

        with chart_col2:
            with st.container(border=True):
                st.markdown("**Sentiment Comparison**")
                bar_chart = create_sentiment_bar_chart(results)
                st.plotly_chart(bar_chart, use_container_width=True)
    else:
        st.markdown("""
            <div class="empty-state-card">
                <div class="empty-state-icon">📊</div>
                <div class="empty-state-title">Belum Ada Data Analisis</div>
                <div class="empty-state-desc">
                    Silakan lakukan analisis melalui menu <strong>Prediksi Manual</strong> atau unggah dataset CSV pada menu <strong>Analisis Dataset</strong> untuk melihat visualisasi data.
                </div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("")

    st.markdown("""
        <div class="about-analysis-card">
            <span class="card-kicker">INFORMASI ANALISIS</span>
            <div class="card-title">Metodologi & Ekstraksi Fitur</div>
            <div class="card-description">
                Dashboard ini menyajikan ringkasan hasil analisis sentimen ulasan produk pada marketplace.
                Model menggunakan <strong>TF-IDF</strong> untuk representasi teks dan
                <strong>Multinomial Naive Bayes</strong> untuk mengklasifikasikan ulasan ke dalam dua kategori:
            </div>
            <div class="sentiment-pill-row">
                <div class="sentiment-pill positive-pill">
                    <span class="pill-dot"></span>
                    <div class="pill-text">
                        <strong>Positive</strong>
                        <span>Ulasan yang mengekspresikan kepuasan atau feedback positif pelanggan.</span>
                    </div>
                </div>
                <div class="sentiment-pill negative-pill">
                    <span class="pill-dot"></span>
                    <div class="pill-text">
                        <strong>Negative</strong>
                        <span>Ulasan yang mengekspresikan ketidakpuasan, kritik, atau komplain pelanggan.</span>
                    </div>
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)

    show_footer()

elif selected_page == "Prediksi Manual":
    st.title("Prediksi Manual")
    st.caption("Analyze the sentiment of an individual product review.")

    st.markdown("### Enter Product Review")
    st.write("Masukkan ulasan produk yang ingin dianalisis.")

    with st.form("manual_prediction_form"):
        review_input = st.text_area(
            "Product Review",
            placeholder=(
                "Contoh: Barangnya bagus banget, "
                "kualitas sesuai harga dan pengiriman cepat..."
            ),
            height=130,
            label_visibility="collapsed"
        )

        submitted = st.form_submit_button("Analyze Sentiment")

    if submitted:
        if not review_input.strip():
            st.warning("Silakan masukkan ulasan produk terlebih dahulu.")
        else:
            try:
                prediction = predict_sentiment(review_input.strip())
                save_analysis(prediction, "Manual")
                st.success("Prediksi sentimen berhasil dilakukan.")
                st.session_state.manual_prediction_result = prediction
            except Exception as e:
                st.error(f"Gagal melakukan prediksi: {e}")

    if "manual_prediction_result" in st.session_state:
        result = st.session_state.manual_prediction_result
        sentiment = result["sentiment"]

        safe_original = html.escape(str(result["original_review"]))
        safe_cleaned = html.escape(str(result["cleaned_review"]))

        st.markdown("### Prediction Result")

        badge_class = "badge-positive" if sentiment == "Positive" else "badge-negative"
        badge_icon = "✦" if sentiment == "Positive" else "●"

        st.markdown(f"""
            <div class="result-card">
                <div class="result-badge {badge_class}">
                    <span>{badge_icon}</span>
                    <span>{sentiment} Sentiment</span>
                </div>
                <div class="review-detail-grid">
                    <div class="review-box">
                        <div class="review-box-label">Original Review</div>
                        <div class="review-box-content">{safe_original}</div>
                    </div>
                    <div class="review-box">
                        <div class="review-box-label">Preprocessed Review</div>
                        <div class="review-box-content preprocessed">{safe_cleaned}</div>
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)

    show_footer()

elif selected_page == "Analisis Dataset":
    st.title("Dataset Analysis")
    st.caption("Analyze product reviews from an uploaded CSV dataset.")

    st.markdown("### Upload Dataset")
    st.write("Upload file CSV yang berisi kumpulan ulasan produk.")

    uploaded_file = st.file_uploader(
        "Upload CSV",
        type=["csv"],
        help="Upload dataset dalam format CSV."
    )

    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)

            if df.empty:
                st.warning("Dataset yang diunggah tidak memiliki data.")
            else:
                st.markdown("### Dataset Preview")
                st.dataframe(
                    df.head(10),
                    use_container_width=True,
                    hide_index=True
                )
                st.caption(f"Total dataset rows: {len(df):,}")

                st.markdown("### Select Review Column")
                st.write("Pilih kolom yang berisi teks ulasan produk.")

                text_columns = [
                    column
                    for column in df.columns
                    if (
                        pd.api.types.is_object_dtype(df[column])
                        or pd.api.types.is_string_dtype(df[column])
                    )
                ]

                if not text_columns:
                    st.error("Dataset tidak memiliki kolom teks yang dapat dianalisis.")
                else:
                    default_column = (
                        "review_text"
                        if "review_text" in text_columns
                        else text_columns[0]
                    )

                    default_index = text_columns.index(default_column)

                    selected_column = st.selectbox(
                        "Review Column",
                        options=text_columns,
                        index=default_index,
                        label_visibility="collapsed"
                    )

                    if st.button("Analyze Dataset", key="analyze_dataset_button"):
                        try:
                            analysis_data = []
                            progress = st.progress(0)
                            valid_reviews = df[selected_column].dropna()
                            total_to_process = len(valid_reviews)

                            for index, review in enumerate(valid_reviews):
                                review_text = str(review).strip()
                                if review_text:
                                    try:
                                        prediction = predict_sentiment(review_text)
                                        analysis_data.append({
                                            "original_review": prediction["original_review"],
                                            "cleaned_review": prediction["cleaned_review"],
                                            "sentiment": prediction["sentiment"],
                                            "source": "Dataset"
                                        })
                                    except ValueError:
                                        pass

                                progress.progress((index + 1) / total_to_process)

                            progress.empty()

                            if analysis_data:
                                new_results = pd.DataFrame(analysis_data)
                                st.session_state.analysis_results = pd.concat(
                                    [
                                        st.session_state.analysis_results,
                                        new_results
                                    ],
                                    ignore_index=True
                                )
                                st.success(f"Berhasil menganalisis {len(analysis_data)} ulasan.")
                                st.session_state.dataset_result = new_results.copy()
                            else:
                                st.warning("Tidak ada ulasan yang dapat dianalisis.")

                        except Exception as e:
                            st.error(f"Gagal menganalisis dataset: {e}")

                    if "dataset_result" in st.session_state:
                        dataset_results = st.session_state.dataset_result
                        st.markdown("### Analysis Results")
                        st.dataframe(
                            dataset_results,
                            use_container_width=True,
                            hide_index=True
                        )
                        st.caption(f"Total analyzed reviews: {len(dataset_results):,}")

        except Exception as e:
            st.error(f"Gagal membaca file CSV: {e}")

    show_footer()
