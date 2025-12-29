import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import io
from scipy.integrate import odeint

# ===========================
# PAGE CONFIG
# ===========================
st.set_page_config(
    page_title="Predator–Prey Dynamics Dashboard",
    page_icon="📊",
    layout="wide"
)

# ===========================
# CORPORATE BLUE CSS (FIXED)
# ===========================
st.markdown("""
<style>

html, body, [class*="css"] {
    font-family: "Segoe UI", Roboto, sans-serif;
    background-color: #F3F6FA;
}

/* Sidebar corporate blue */
[data-testid="stSidebar"] {
    background-color: #1E3A8A !important;
}

/* Sidebar general text */
[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
    font-weight: 600 !important;
}

/* ==== FIX FILE UPLOADER TEXT ==== */
[data-testid="stSidebar"] [data-testid="stFileUploader"] * {
    color: #0F172A !important;   /* Dark navy, visible */
    font-weight: 600 !important;
}

/* File uploader background */
[data-testid="stSidebar"] [data-testid="stFileUploader"] section {
    background-color: #FFFFFF !important;
    border-radius: 10px;
    padding: 10px;
}

/* Corporate card */
.card {
    background: #FFFFFF;
    padding: 28px;
    border-radius: 10px;
    border: 1px solid #E2E8F0;
    margin-bottom: 30px;
    box-shadow: 0 2px 6px rgba(0,0,0,0.05);
}

/* Titles */
h1, h2, h3, h4 {
    color: #1E3A8A;
    font-weight: 700;
}

/* Buttons */
div.stButton > button {
    background: #2563EB !important;
    border-radius: 6px;
    padding: 10px 18px;
    color: white;
    font-size: 15px;
    border: none;
}

div.stButton > button:hover {
    background: #1D4ED8 !important;
}

/* Dataframe border */
.dataframe {
    border: 1px solid #E5E7EB;
}

</style>
""", unsafe_allow_html=True)

# ===========================
# HEADER
# ===========================
st.markdown("<h1>📊 Predator–Prey Dynamics Dashboard</h1>", unsafe_allow_html=True)
st.write("Simulasi Lotka–Volterra • Business Dynamics Dataset (BDS) • Tema Corporate Blue")

uploaded = st.sidebar.file_uploader("Unggah Dataset (.csv)", type=["csv"])

# ===========================
# MAIN LOGIC
# ===========================
if uploaded:

    df = pd.read_csv(uploaded)

    st.markdown("<div class='card'><h3>📘 Data Preview</h3></div>", unsafe_allow_html=True)
    st.dataframe(df.head(), use_container_width=True)

    # Aggregate national totals
    df_us = df.groupby("Year")[["Data.Establishments.Entered", "Data.Establishments.Exited"]].sum().reset_index()
    df_us = df_us[df_us["Year"].between(1990, 2020)]

    years = df_us["Year"].to_numpy()
    startup = df_us["Data.Establishments.Entered"].to_numpy()
    shutdown = df_us["Data.Establishments.Exited"].to_numpy()

    # ===========================
    # PARAMETERS
    # ===========================
    st.markdown("<div class='card'><h3>⚙️ Parameter Lotka–Volterra</h3></div>", unsafe_allow_html=True)

    colA, colB, colC, colD = st.columns(4)

    alpha = colA.slider("α Pertumbuhan Startup", 0.01, 1.0, 0.15, 0.01)
    beta  = colB.slider("β Predasi", 0.00001, 0.005, 0.00020, 0.00001)
    gamma = colC.slider("γ Penurunan Shutdown", 0.01, 1.0, 0.10, 0.01)
    delta = colD.slider("δ Pertumbuhan Predator", 0.00001, 0.005, 0.00010, 0.00001)

    # Model LV
    def lv(X, t, a, b, c, d):
        x, y = X
        return [a*x - b*x*y, -c*y + d*x*y]

    # Simulation process
    t = np.linspace(0, len(years)-1, len(years))
    sol = odeint(lv, [startup[0], shutdown[0]], t, args=(alpha, beta, gamma, delta))
    prey_sim, pred_sim = sol[:,0], sol[:,1]

    # ===========================
    # TIME SERIES OVERLAY
    # ===========================
    st.markdown("<div class='card'><h3>📈 Time Series — Data vs Simulasi</h3></div>", unsafe_allow_html=True)

    fig, ax = plt.subplots(figsize=(14,5))
    ax.plot(years, startup, "tab:blue", linestyle="--", label="Data Startup")
    ax.plot(years, prey_sim, "tab:blue", label="Sim Startup")
    ax.plot(years, shutdown, "tab:red", linestyle="--", label="Data Shutdown")
    ax.plot(years, pred_sim, "tab:red", label="Sim Shutdown")
    ax.set_xlabel("Tahun")
    ax.set_ylabel("Populasi")
    ax.grid(True, linestyle="--", alpha=0.3)
    ax.legend()

    st.pyplot(fig)

    # DOWNLOAD
    buf = io.BytesIO()
    fig.savefig(buf, format="png")
    st.download_button("📥 Download Grafik (PNG)", buf.getvalue(), "dashboard_timeseries.png", "image/png")

    # ===========================
    # PHASE PORTRAIT
    # ===========================
    st.markdown("<div class='card'><h3>🌀 Phase Portrait</h3></div>", unsafe_allow_html=True)

    fig2, ax2 = plt.subplots(figsize=(7,6))
    ax2.plot(prey_sim, pred_sim, color="#0EA5E9", linewidth=2)
    ax2.set_xlabel("Startup (Prey)")
    ax2.set_ylabel("Shutdown (Predator)")
    ax2.grid(True, linestyle="--", alpha=0.3)

    st.pyplot(fig2)

    # ===========================
    # PREDICTION
    # ===========================
    st.markdown("<div class='card'><h3>🔮 Prediksi Masa Depan</h3></div>", unsafe_allow_html=True)

    future_years = st.slider("Berapa tahun ingin diprediksi?", 1, 30, 10)

    t_future = np.linspace(0, len(years)-1 + future_years, len(years) + future_years)
    sol_future = odeint(lv, [startup[0], shutdown[0]], t_future, args=(alpha, beta, gamma, delta))

    prey_future = sol_future[:,0]
    pred_future = sol_future[:,1]

    future_labels = np.arange(years[0], years[0] + len(t_future))

    fig3, ax3 = plt.subplots(figsize=(14,5))
    ax3.plot(future_labels, prey_future, "tab:blue", label="Prediksi Startup")
    ax3.plot(future_labels, pred_future, "tab:red", label="Prediksi Shutdown")
    ax3.grid(True, linestyle="--", alpha=0.3)
    ax3.set_xlabel("Tahun")
    ax3.set_ylabel("Populasi")
    ax3.legend()

    st.pyplot(fig3)

    # ===========================
    # INTERPRETATION ENGINE
    # ===========================
    st.markdown("<div class='card'><h3>📘 Interpretasi Prediksi</h3></div>", unsafe_allow_html=True)

    trend_startup = "meningkat" if prey_future[-1] > prey_future[-10] else "menurun"
    trend_shutdown = "meningkat" if pred_future[-1] > pred_future[-10] else "menurun"

    ratio = pred_future[-1] / (prey_future[-1] + 1e-9)

    if ratio < 0.4:
        pressure = "Ekosistem bisnis relatif stabil."
    elif ratio < 0.8:
        pressure = "Tekanan ekonomi mulai meningkat."
    else:
        pressure = "Ekosistem berisiko tinggi, shutdown mendominasi."

    dif = np.diff(prey_future[-20:])
    if (dif > 0).all():
        cycle = "Trend startup sedang naik."
    elif (dif < 0).all():
        cycle = "Startup sedang turun."
    else:
        cycle = "Terjadi pola siklus (osilasi)."

    st.markdown(f"""
    ### Ringkasan Prediksi  
    **Tren Startup:** {trend_startup}  
    **Tren Shutdown:** {trend_shutdown}  
    **Tekanan Ekosistem:** {pressure}  
    **Dinamika Siklus:** {cycle}  

    **Analisis Ekonomi:**  
    - Startup (prey) mencerminkan usaha baru yang masuk pasar.  
    - Shutdown (predator) mewakili tekanan ekonomi & kompetisi.  
    - Pola interaksi menunjukkan bagaimana pasar bereaksi secara dinamis.  
    """)

    # ===========================
    # PREDICTION TABLE
    # ===========================
    st.markdown("<div class='card'><h3>📄 Tabel Prediksi</h3></div>", unsafe_allow_html=True)

    pred_table = pd.DataFrame({
        "Year": future_labels,
        "Predicted Startup": prey_future,
        "Predicted Shutdown": pred_future
    })

    st.dataframe(pred_table, use_container_width=True)

else:
    st.info("📂 Unggah dataset CSV pada sidebar untuk memulai analisis.")

# ===========================
# FOOTER AKADEMIK
# ===========================
st.markdown("""
<div style="
    margin-top:50px;
    padding:20px;
    background:#E8EDF6;
    border-radius:10px;
    border:1px solid #D0D7E5;
    color:#1E3A8A;
    font-family: 'Segoe UI', sans-serif;
">
    <h4 style="margin:0;">📘 Informasi Akademik</h4>
    <p style="margin:6px 0 0 0; font-size:15px;">
        Program ini dibuat oleh <b>Ardi Kamal Karima</b> sebagai bagian dari
        <b>Tugas Akhir TA-13</b> Mata Kuliah Praktikum Pemodelan & Simulasi.<br>
        <b>NIM:</b> 301230023 —
        <b>Kelas:</b> 5C —
        <b>Program Studi:</b> S1 Teknik Informatika<br>
        <b>Universitas Bale Bandung (UNIBBA)</b>
    </p>
</div>
""", unsafe_allow_html=True)

