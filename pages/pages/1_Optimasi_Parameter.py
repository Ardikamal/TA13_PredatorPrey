import streamlit as st
import pandas as pd
import numpy as np
from scipy.integrate import odeint
from scipy.optimize import least_squares
import matplotlib.pyplot as plt

st.markdown("<h1>🔧 Optimasi Parameter Lotka–Volterra</h1>", unsafe_allow_html=True)

uploaded = st.sidebar.file_uploader("Unggah Dataset BDS", type=["csv"])

if uploaded:

    df = pd.read_csv(uploaded)
    df_us = df.groupby("Year")[["Data.Establishments.Entered", "Data.Establishments.Exited"]].sum().reset_index()
    df_us = df_us[df_us["Year"].between(1990, 2020)]

    years = df_us["Year"].to_numpy()
    startup = df_us["Data.Establishments.Entered"].to_numpy()
    shutdown = df_us["Data.Establishments.Exited"].to_numpy()

    t = np.linspace(0, len(years)-1, len(years))

    def lv(X, t, a, b, c, d):
        x, y = X
        return [a*x - b*x*y, -c*y + d*x*y]

    def simulate(params):
        sol = odeint(lv, [startup[0], shutdown[0]], t, args=tuple(params))
        return sol[:,0], sol[:,1]

    def loss(params):
        prey, pred = simulate(params)
        return np.concatenate([(prey - startup), (pred - shutdown)])

    st.write("⏳ Menghitung parameter optimal...")
    result = least_squares(loss, x0=[0.1, 0.0001, 0.1, 0.0001])
    alpha, beta, gamma, delta = result.x

    st.success(f"""
    ### Parameter Optimal
    - α = {alpha:.5f}
    - β = {beta:.7f}
    - γ = {gamma:.5f}
    - δ = {delta:.7f}
    """)

    prey_opt, pred_opt = simulate([alpha, beta, gamma, delta])

    fig, ax = plt.subplots(figsize=(12,5))
    ax.plot(years, startup, "--", color="cyan", label="Data Startup")
    ax.plot(years, prey_opt, color="cyan", label="Fit Startup")
    ax.plot(years, shutdown, "--", color="magenta", label="Data Shutdown")
    ax.plot(years, pred_opt, color="magenta", label="Fit Shutdown")

    ax.set_facecolor("#020617")
    ax.grid(color="#334155")
    ax.tick_params(colors="white")
    for sp in ax.spines.values():
        sp.set_color("white")

    plt.legend()
    st.pyplot(fig)

else:
    st.info("📂 Unggah dataset CSV untuk memulai.")
