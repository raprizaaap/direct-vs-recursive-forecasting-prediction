import os
import json
import textwrap
import joblib
import numpy as np
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import matplotlib as mpl

# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="BBCA Stock Prediction Dashboard",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ============================================================
# MATPLOTLIB STYLE (DARK THEME SYNC)
# ============================================================

mpl.rcParams["font.family"] = "DejaVu Sans"
mpl.rcParams["axes.titleweight"] = "bold"
mpl.rcParams["axes.edgecolor"] = "#334155"
mpl.rcParams["axes.labelcolor"] = "#CBD5E1"
mpl.rcParams["xtick.color"] = "#94A3B8"
mpl.rcParams["ytick.color"] = "#94A3B8"
mpl.rcParams["text.color"] = "#F8FAFC"
mpl.rcParams["figure.facecolor"] = "#0B1D2B"
mpl.rcParams["axes.facecolor"] = "#081724"

HORIZONS = {
    "1D": 1,
    "1W": 5,
    "1M": 22,
    "3M": 66,
    "1Y": 252,
}

DIRECT_HORIZONS = {
    "1D": "Target_1D",
    "1W": "Target_1W",
    "1M": "Target_1M",
    "3M": "Target_3M",
    "1Y": "Target_1Y",
}

# ============================================================
# HELPER FOR HTML
# ============================================================

def render_html(html):
    """
    Render custom HTML directly.
    st.html avoids Streamlit Markdown interpreting parts of nested
    HTML blocks as code.
    """
    st.html(textwrap.dedent(html))


# ============================================================
# HEADER
# ============================================================

render_html(
    """
    <div class="dashboard-container animate-fade-down">
        <div class="header-badge">IDX: BBCA • MULTI-HORIZON AI</div>
        <div class="dashboard-title">BBCA Stock Prediction Dashboard</div>
        <div class="dashboard-subtitle">
            XGBoost Direct & Recursive Multi-Horizon Forecasting
        </div>
    </div>
    """
)

# ============================================================
# PATH
# ============================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DIRECT_DIR = os.path.join(BASE_DIR, "DIRECT_RESULT")
RECURSIVE_DIR = os.path.join(BASE_DIR, "RECURSIVE_FINAL")


# ============================================================
# LOAD MODELS
# ============================================================

@st.cache_resource
def load_models():
    direct_models = {
        "Target_1D": joblib.load(
            os.path.join(
                DIRECT_DIR,
                "models",
                "model_direct_Target_1D.pkl",
            )
        ),
        "Target_1W": joblib.load(
            os.path.join(
                DIRECT_DIR,
                "models",
                "model_direct_Target_1W.pkl",
            )
        ),
        "Target_1M": joblib.load(
            os.path.join(
                DIRECT_DIR,
                "models",
                "model_direct_Target_1M.pkl",
            )
        ),
        "Target_3M": joblib.load(
            os.path.join(
                DIRECT_DIR,
                "models",
                "model_direct_Target_3M.pkl",
            )
        ),
        "Target_1Y": joblib.load(
            os.path.join(
                DIRECT_DIR,
                "models",
                "model_direct_Target_1Y.pkl",
            )
        ),
    }

    recursive_models = joblib.load(
        os.path.join(
            RECURSIVE_DIR,
            "final_models.pkl",
        )
    )

    return direct_models, recursive_models


# ============================================================
# LOAD DATA
# ============================================================

@st.cache_data
def load_data():
    direct_data = pd.read_csv(
        os.path.join(
            DIRECT_DIR,
            "data",
            "BBCA_direct_processed.csv",
        )
    )

    recursive_data = joblib.load(
        os.path.join(
            RECURSIVE_DIR,
            "processed_data.pkl",
        )
    )

    with open(
        os.path.join(
            DIRECT_DIR,
            "konfigurasi",
            "features_direct.json",
        ),
        "r",
        encoding="utf-8",
    ) as f:
        direct_features = json.load(f)

    with open(
        os.path.join(
            RECURSIVE_DIR,
            "FEATURES.json",
        ),
        "r",
        encoding="utf-8",
    ) as f:
        features = json.load(f)

    with open(
        os.path.join(
            RECURSIVE_DIR,
            "HORIZONS.json",
        ),
        "r",
        encoding="utf-8",
    ) as f:
        horizons = json.load(f)

    direct_eval = pd.read_csv(
        os.path.join(
            DIRECT_DIR,
            "data",
            "evaluasi_direct.csv",
        )
    )

    recursive_eval = pd.read_csv(
        os.path.join(
            RECURSIVE_DIR,
            "recursive_evaluation.csv",
        )
    )

    return (
        direct_data,
        recursive_data,
        direct_features,
        features,
        horizons,
        direct_eval,
        recursive_eval,
    )


# ============================================================
# INITIAL LOAD
# ============================================================

try:
    direct_models, recursive_models = load_models()

    (
        direct_data,
        recursive_data,
        DIRECT_FEATURES,
        FEATURES,
        HORIZONS_FROM_FILE,
        direct_eval,
        recursive_eval,
    ) = load_data()

    if isinstance(HORIZONS_FROM_FILE, dict) and HORIZONS_FROM_FILE:
        HORIZONS = {
            key: int(value)
            for key, value in HORIZONS_FROM_FILE.items()
        }

except Exception as e:
    st.error(
        "File model/data belum lengkap atau struktur folder belum sesuai. "
        f"Detail: {repr(e)}"
    )
    st.stop()


# ============================================================
# DATA PREPARATION
# ============================================================

if isinstance(recursive_data, dict):
    if "BBCA.JK" in recursive_data:
        recursive_df = recursive_data["BBCA.JK"].copy()
    else:
        recursive_df = next(iter(recursive_data.values())).copy()
else:
    recursive_df = recursive_data.copy()

direct_data["Date"] = pd.to_datetime(direct_data["Date"])
recursive_df["Date"] = pd.to_datetime(recursive_df["Date"])


# ============================================================
# HELPERS (ML LOGIC UNCHANGED)
# ============================================================

def format_rupiah(value, decimals=0):
    return f"Rp {value:,.{decimals}f}"


def create_features(history):
    df = pd.DataFrame({"Close": history})

    df["SMA20"] = df["Close"].rolling(window=20).mean()
    df["EMA20"] = df["Close"].ewm(span=20, adjust=False).mean()
    df["SMA50"] = df["Close"].rolling(window=50).mean()
    df["EMA50"] = df["Close"].ewm(span=50, adjust=False).mean()

    rolling_mean = df["Close"].rolling(window=20).mean()
    rolling_std = df["Close"].rolling(window=20).std()

    df["BB_Upper"] = rolling_mean + (2 * rolling_std)
    df["BB_Lower"] = rolling_mean - (2 * rolling_std)

    denominator = df["BB_Upper"] - df["BB_Lower"]
    df["BB_Pct"] = (df["Close"] - df["BB_Lower"]) / denominator
    df["BB_Width"] = denominator / rolling_mean

    df["Lag_1"] = df["Close"].shift(1)
    df["Lag_5"] = df["Close"].shift(5)
    df["Lag_10"] = df["Close"].shift(10)
    df["Lag_22"] = df["Close"].shift(22)
    df["Lag_66"] = df["Close"].shift(66)

    df["Return_66"] = df["Close"].pct_change(66)

    return_1 = df["Close"].pct_change()
    df["Volatility_20"] = return_1.rolling(window=20).std()
    df["Volatility_60"] = return_1.rolling(window=60).std()

    return df


def run_recursive_deployment(stock, horizon_name):
    model = recursive_models[stock]

    df = recursive_data[stock].copy()
    df["Date"] = pd.to_datetime(df["Date"])

    history = df["Close"].dropna().tolist()
    steps = int(HORIZONS[horizon_name])

    predictions = []

    for _ in range(steps):
        feature_df = create_features(history)

        X_input = feature_df[FEATURES].iloc[[-1]]

        pred = model.predict(X_input)[0]

        predictions.append(pred)
        history.append(pred)

    last_date = df["Date"].iloc[-1]

    future_dates = pd.bdate_range(
        start=last_date + pd.Timedelta(days=1),
        periods=steps,
    )

    result = pd.DataFrame(
        {
            "Date": future_dates,
            "Step": range(1, steps + 1),
            "Predicted_Close": predictions,
        }
    )

    last_close = float(df["Close"].iloc[-1])
    predicted_close = float(predictions[-1])

    change = predicted_close - last_close
    change_pct = (change / last_close) * 100

    return {
        "data": result,
        "last_close": last_close,
        "predicted_close": predicted_close,
        "change": change,
        "change_pct": change_pct,
        "steps": steps,
    }


def run_prediction(strategy, horizon):
    stock = "BBCA.JK"

    if strategy == "Direct":
        target = DIRECT_HORIZONS[horizon]
        model = direct_models[target]

        X_input = direct_data[DIRECT_FEATURES].iloc[[-1]]

        predicted_close = float(
            model.predict(X_input)[0]
        )

        last_close = float(
            direct_data["Close"].iloc[-1]
        )

        return {
            "strategy": "Direct",
            "horizon": horizon,
            "predicted_close": predicted_close,
            "last_close": last_close,
            "path": None,
        }

    if strategy == "Recursive":
        result = run_recursive_deployment(
            stock,
            horizon,
        )

        return {
            "strategy": "Recursive",
            "horizon": horizon,
            "predicted_close": result["predicted_close"],
            "last_close": result["last_close"],
            "path": result["data"],
        }

    raise ValueError("Strategi tidak valid.")


def get_rmse(strategy, horizon):
    if strategy == "Direct":
        target = DIRECT_HORIZONS[horizon]

        row = direct_eval[
            direct_eval["Horizon"].astype(str) == target
        ]

    else:
        row = recursive_eval[
            recursive_eval["Horizon"].astype(str) == horizon
        ]

    if len(row) == 0:
        raise ValueError(
            f"RMSE untuk {strategy} {horizon} tidak ditemukan."
        )

    return float(row.iloc[0]["RMSE"])


def investment_simulation(
    capital,
    buy_price,
    predicted_price,
):
    lot = int(capital // (buy_price * 100))
    shares = lot * 100

    used_capital = shares * buy_price
    remaining_capital = capital - used_capital

    future_value = shares * predicted_price
    profit_loss = future_value - used_capital

    if used_capital != 0:
        return_pct = (
            profit_loss / used_capital
        ) * 100
    else:
        return_pct = 0

    return {
        "Modal": capital,
        "Jumlah Lot": lot,
        "Jumlah Saham": shares,
        "Dana Digunakan": used_capital,
        "Sisa Modal": remaining_capital,
        "Nilai Investasi": future_value,
        "Untung/Rugi": profit_loss,
        "Return (%)": return_pct,
    }


def create_scenarios(
    strategy,
    horizon,
    predicted_close,
):
    rmse = get_rmse(
        strategy,
        horizon,
    )

    pessimistic = max(
        0,
        predicted_close - rmse,
    )

    optimistic = predicted_close + rmse

    return {
        "Pesimis": pessimistic,
        "Prediksi": predicted_close,
        "Optimis": optimistic,
        "RMSE": rmse,
    }


def scenario_investment(
    capital,
    buy_price,
    strategy,
    horizon,
    predicted_close,
):
    scenarios = create_scenarios(
        strategy,
        horizon,
        predicted_close,
    )

    results = []

    for scenario_name in [
        "Pesimis",
        "Prediksi",
        "Optimis",
    ]:
        future_price = scenarios[scenario_name]

        price_change_pct = (
            (future_price - buy_price)
            / buy_price
        ) * 100

        simulation = investment_simulation(
            capital=capital,
            buy_price=buy_price,
            predicted_price=future_price,
        )

        simulation["Skenario"] = scenario_name
        simulation["Harga Prediksi"] = future_price
        simulation["Perubahan Harga (%)"] = price_change_pct
        simulation["RMSE"] = scenarios["RMSE"]

        results.append(simulation)

    return pd.DataFrame(results)


def make_prediction_chart(
    result,
    strategy,
    horizon,
):
    last_close = float(result["last_close"])

    fig, ax = plt.subplots(
        figsize=(14, 5.5),
    )

    if (
        strategy == "Recursive"
        and result.get("path") is not None
    ):
        path = result["path"].copy()
        history = recursive_df.copy()

        path["Date"] = pd.to_datetime(path["Date"])
        history["Date"] = pd.to_datetime(
            history["Date"]
        )

        ax.plot(
            history["Date"].tail(100),
            history["Close"].tail(100),
            label="Historis",
            linewidth=2.5,
            color="#38BDF8",
        )

        ax.plot(
            path["Date"],
            path["Predicted_Close"],
            label="Prediksi Recursive",
            linewidth=2.5,
            color="#20D17A",
            marker="o",
            markersize=4,
        )

    else:
        history = direct_data.copy()
        history["Date"] = pd.to_datetime(
            history["Date"]
        )

        last_date = history["Date"].iloc[-1]
        steps = int(HORIZONS[horizon])

        future_dates = pd.bdate_range(
            start=last_date + pd.Timedelta(days=1),
            periods=steps,
        )

        future_date = future_dates[-1]

        ax.plot(
            history["Date"].tail(100),
            history["Close"].tail(100),
            label="Historis",
            linewidth=2.5,
            color="#38BDF8",
        )

        ax.plot(
            [last_date, future_date],
            [
                last_close,
                result["predicted_close"],
            ],
            marker="o",
            markersize=7,
            label="Prediksi Direct",
            linewidth=2.5,
            color="#20D17A",
        )

    ax.set_title(
        f"BBCA.JK — {strategy} Prediction ({horizon})",
        fontsize=15,
        pad=14,
        color="#F8FAFC",
    )

    ax.set_xlabel(
        "Tanggal",
        fontsize=11,
        color="#94A3B8",
    )

    ax.set_ylabel(
        "Harga Penutupan (Rp)",
        fontsize=11,
        color="#94A3B8",
    )

    legend = ax.legend(
        frameon=True,
        facecolor="#0F2638",
        edgecolor="#334155",
        fontsize=11,
        loc="upper left",
    )
    for text in legend.get_texts():
        text.set_color("#F1F5F9")

    ax.grid(
        alpha=0.18,
        linestyle="--",
        color="#64748B",
    )

    for spine in [
        "top",
        "right",
    ]:
        ax.spines[spine].set_visible(False)

    fig.tight_layout()

    return fig


def make_scenario_chart(scenario_df):
    fig, ax = plt.subplots(
        figsize=(11, 5.5),
    )

    bars = ax.bar(
        scenario_df["Skenario"],
        scenario_df["Nilai Investasi"],
        color=[
            "#EF4444",
            "#38BDF8",
            "#20D17A",
        ],
        width=0.52,
    )

    for bar in bars:
        height = bar.get_height()

        ax.text(
            bar.get_x()
            + bar.get_width() / 2,
            height,
            format_rupiah(height),
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold",
            color="#F1F5F9",
        )

    ax.set_title(
        "Perbandingan Nilai Investasi Berdasarkan Skenario",
        fontsize=14,
        pad=14,
        color="#F8FAFC",
    )

    ax.set_xlabel(
        "Skenario",
        fontsize=11,
        color="#94A3B8",
    )

    ax.set_ylabel(
        "Nilai Investasi (Rp)",
        fontsize=11,
        color="#94A3B8",
    )

    ax.grid(
        axis="y",
        alpha=0.18,
        linestyle="--",
        color="#64748B",
    )

    for spine in [
        "top",
        "right",
    ]:
        ax.spines[spine].set_visible(False)

    fig.tight_layout()

    return fig


# ============================================================
# TABS
# ============================================================

tab_prediction, tab_simulation = st.tabs(
    [
        "📈 Prediksi",
        "💰 Simulasi Pembelian",
    ]
)


# ============================================================
# PAGE 1 — PREDIKSI
# ============================================================

with tab_prediction:

    render_html(
        """
        <div class="page-header animate-fade-up">
            <div class="page-title">
                Prediksi Harga Saham BBCA
            </div>

            <div class="page-description">
                Pilih strategi dan horizon untuk melihat hasil
                prediksi harga saham.
            </div>
        </div>

        <div class="content animate-fade-up">
            <div class="input-title">
                ⚙️ Pengaturan Prediksi
            </div>
        </div>
        """
    )

    input_col, info_col = st.columns(
        [1, 1],
        gap="large",
    )

    with input_col:

        c1, c2 = st.columns(
            [0.25, 0.75]
        )

        with c1:
            render_html(
                """
                <div class="form-label">
                    Strategi
                </div>
                """
            )

        with c2:
            strategy = st.selectbox(
                "Strategi",
                [
                    "Direct",
                    "Recursive",
                ],
                index=0,
                label_visibility="collapsed",
                key="prediction_strategy",
            )

        c1, c2 = st.columns(
            [0.25, 0.75]
        )

        with c1:
            render_html(
                """
                <div class="form-label">
                    Horizon
                </div>
                """
            )

        with c2:
            horizon = st.selectbox(
                "Horizon",
                list(HORIZONS.keys()),
                index=0,
                label_visibility="collapsed",
                key="prediction_horizon",
            )

        run_prediction_button = st.button(
            "📈  Tampilkan Prediksi",
            key="run_prediction",
            type="primary",
            use_container_width=True,
        )

    with info_col:
        # --------------------------------------------------------
        # INFORMASI DATA AWAL PREDIKSI
        # --------------------------------------------------------
        _initial_df = direct_data.copy()
        _initial_df["Date"] = pd.to_datetime(_initial_df["Date"])
        _initial_df = _initial_df.sort_values("Date")

        _first_date = _initial_df["Date"].iloc[0]
        _last_date = _initial_df["Date"].iloc[-1]
        _last_close = float(_initial_df["Close"].iloc[-1])
        _total_rows = len(_initial_df)

        render_html(
            f"""
            <div class="data-start-box animate-fade-up">
                <div class="data-start-title">📌 Data Awal Prediksi</div>
                <div class="data-start-grid">
                    <div class="data-start-item">
                        <span class="data-label">Periode Data</span>
                        <b>{_first_date.strftime("%d-%m-%Y")} s.d. {_last_date.strftime("%d-%m-%Y")}</b>
                    </div>
                    <div class="data-start-item">
                        <span class="data-label">Jumlah Data</span>
                        <b>{_total_rows:,} observasi</b>
                    </div>
                    <div class="data-start-item">
                        <span class="data-label">Tanggal Data Terakhir</span>
                        <b>{_last_date.strftime("%d-%m-%Y")}</b>
                    </div>
                    <div class="data-start-item">
                        <span class="data-label">Close Terakhir</span>
                        <b>{format_rupiah(_last_close, 2)}</b>
                    </div>
                </div>
                <div class="data-start-note">
                    Data terakhir digunakan sebagai titik awal untuk menghasilkan prediksi berdasarkan strategi dan horizon yang dipilih.
                </div>
            </div>
            """
        )

    if run_prediction_button:

        try:
            result = run_prediction(
                strategy,
                horizon,
            )

            last_close = float(
                result["last_close"]
            )

            predicted_close = float(
                result["predicted_close"]
            )

            change = (
                predicted_close
                - last_close
            )

            change_pct = (
                change
                / last_close
            ) * 100

            change_color = (
                "#20D17A"
                if change >= 0
                else "#FF5360"
            )

            change_sign = (
                "+"
                if change >= 0
                else ""
            )

            render_html(
                """
                <div class="content animate-fade-up">
                    <div class="section-title">
                        Hasil Prediksi Harga Saham
                    </div>
                </div>
                """
            )

            cards_html = f"""
            <div class="content">
                <div class="cards-row">

                    <div class="result-card card-delay-1"
                         style="border-top:3px solid #38BDF8;">

                        <div class="card-title">
                            Harga Terakhir
                        </div>

                        <div class="card-value">
                            {format_rupiah(
                                last_close,
                                2
                            )}
                        </div>

                        <div class="card-subtitle">
                            Harga penutupan terakhir
                        </div>

                    </div>


                    <div class="result-card card-delay-2"
                         style="border-top:3px solid #F97316;">

                        <div class="card-title">
                            Harga Prediksi
                        </div>

                        <div class="card-value">
                            {format_rupiah(
                                predicted_close,
                                2
                            )}
                        </div>

                        <div class="card-subtitle">
                            {strategy} • {horizon}
                        </div>

                    </div>


                    <div class="result-card card-delay-3"
                         style="border-top:3px solid {change_color};">

                        <div class="card-title">
                            Perubahan Harga
                        </div>

                        <div class="card-value"
                             style="color:{change_color} !important;">

                            {change_sign}
                            {format_rupiah(
                                change,
                                2
                            )}

                        </div>

                        <div class="card-subtitle"
                             style="color:{change_color} !important;">

                            {change_sign}
                            {change_pct:.2f}%

                        </div>

                    </div>


                    <div class="result-card card-delay-4"
                         style="border-top:3px solid #A855F7;">

                        <div class="card-title">
                            Horizon
                        </div>

                        <div class="card-value">
                            {horizon}
                        </div>

                        <div class="card-subtitle">
                            {HORIZONS[horizon]}
                            hari perdagangan
                        </div>

                    </div>

                </div>
            </div>
            """

            render_html(cards_html)

            render_html('<div class="chart-wrap animate-fade-up">')
            fig = make_prediction_chart(
                result,
                strategy,
                horizon,
            )

            st.pyplot(
                fig,
                use_container_width=True,
            )

            plt.close(fig)
            render_html("</div>")

            if (
                strategy == "Recursive"
                and result.get("path") is not None
            ):

                render_html(
                    """
                    <div class="content animate-fade-up">
                        <div class="section-title">
                            Detail Prediksi Recursive
                        </div>
                    </div>
                    """
                )

                path_display = (
                    result["path"].copy()
                )

                path_display[
                    "Predicted_Close"
                ] = (
                    path_display[
                        "Predicted_Close"
                    ].map(
                        lambda x:
                        format_rupiah(
                            x,
                            2
                        )
                    )
                )

                path_display["Date"] = (
                    pd.to_datetime(
                        path_display["Date"]
                    ).dt.strftime(
                        "%d-%m-%Y"
                    )
                )

                path_display = (
                    path_display.rename(
                        columns={
                            "Date": "Tanggal",
                            "Step": "Step",
                            "Predicted_Close":
                                "Predicted Close",
                        }
                    )
                )

                st.dataframe(
                    path_display,
                    hide_index=True,
                    use_container_width=True,
                )

            else:

                history = direct_data.copy()

                history["Date"] = (
                    pd.to_datetime(
                        history["Date"]
                    )
                )

                last_date = (
                    history["Date"].iloc[-1]
                )

                future_dates = (
                    pd.bdate_range(
                        start=(
                            last_date
                            + pd.Timedelta(
                                days=1
                            )
                        ),
                        periods=int(
                            HORIZONS[horizon]
                        ),
                    )
                )

                render_html(
                    f"""
                    <div class="content animate-fade-up">

                        <div class="info-box">

                            <div class="info-title">
                                ℹ️ Informasi Prediksi
                            </div>

                            <div class="info-grid">
                                <div>
                                    <span class="data-label">Tanggal harga terakhir</span>
                                    <b>
                                        {last_date.strftime(
                                            '%d-%m-%Y'
                                        )}
                                    </b>
                                </div>

                                <div>
                                    <span class="data-label">Tanggal akhir horizon</span>
                                    <b>
                                        {future_dates[-1].strftime(
                                            '%d-%m-%Y'
                                        )}
                                    </b>
                                </div>

                                <div>
                                    <span class="data-label">Strategi</span>
                                    <b>{strategy}</b>
                                </div>

                                <div>
                                    <span class="data-label">Horizon</span>
                                    <b>{horizon}</b>
                                </div>
                            </div>

                        </div>

                    </div>
                    """
                )

        except Exception as e:

            render_html(
                f"""
                <div class="content">

                    <div class="error-box">

                        <b>
                            Prediksi tidak dapat dijalankan.
                        </b>

                        <br><br>

                        {repr(e)}

                    </div>

                </div>
                """
            )


# ============================================================
# PAGE 2 — SIMULASI
# ============================================================

with tab_simulation:

    render_html(
        """
        <div class="page-header animate-fade-up">

            <div class="page-title">
                Simulasi Pembelian Saham BBCA
            </div>

            <div class="page-description">
                Simulasikan investasi berdasarkan modal
                dan hasil prediksi model.
            </div>

        </div>

        <div class="content animate-fade-up">

            <div class="input-title">
                ⚙️ Parameter Simulasi
            </div>

        </div>
        """
    )

    input_col, empty_col = st.columns(
        [1, 1],
        gap="large",
    )

    with input_col:

        c1, c2 = st.columns(
            [0.25, 0.75]
        )

        with c1:
            render_html(
                """
                <div class="form-label">
                    Strategi
                </div>
                """
            )

        with c2:
            simulation_strategy = st.selectbox(
                "Strategi",
                [
                    "Direct",
                    "Recursive",
                ],
                index=1,
                label_visibility="collapsed",
                key="simulation_strategy",
            )

        c1, c2 = st.columns(
            [0.25, 0.75]
        )

        with c1:
            render_html(
                """
                <div class="form-label">
                    Horizon
                </div>
                """
            )

        with c2:
            simulation_horizon = st.selectbox(
                "Horizon",
                list(HORIZONS.keys()),
                index=2,
                label_visibility="collapsed",
                key="simulation_horizon",
            )

        c1, c2 = st.columns(
            [0.25, 0.75]
        )

        with c1:
            render_html(
                """
                <div class="form-label">
                    Modal (Rp)
                </div>
                """
            )

        with c2:
            simulation_capital = st.number_input(
                "Modal (Rp)",
                min_value=0.0,
                value=100_000_000.0,
                step=1_000_000.0,
                format="%.0f",
                label_visibility="collapsed",
                key="simulation_capital",
            )

        run_simulation_button = st.button(
            "💰  Jalankan Simulasi",
            key="run_simulation",
            type="primary",
            use_container_width=True,
        )

    if run_simulation_button:

        capital = float(
            simulation_capital
        )

        if capital <= 0:

            render_html(
                """
                <div class="content">

                    <div class="error-box">
                        Modal harus lebih besar dari Rp0.
                    </div>

                </div>
                """
            )

        else:

            try:

                result = run_prediction(
                    strategy=simulation_strategy,
                    horizon=simulation_horizon,
                )

                last_close = float(
                    result["last_close"]
                )

                predicted_close = float(
                    result["predicted_close"]
                )

                buy_price = last_close

                simulation = (
                    investment_simulation(
                        capital=capital,
                        buy_price=buy_price,
                        predicted_price=predicted_close,
                    )
                )

                lot = simulation[
                    "Jumlah Lot"
                ]

                shares = simulation[
                    "Jumlah Saham"
                ]

                used_capital = simulation[
                    "Dana Digunakan"
                ]

                remaining_capital = simulation[
                    "Sisa Modal"
                ]

                future_value = simulation[
                    "Nilai Investasi"
                ]

                profit_loss = simulation[
                    "Untung/Rugi"
                ]

                return_pct = simulation[
                    "Return (%)"
                ]

                scenario_df = (
                    scenario_investment(
                        capital=capital,
                        buy_price=buy_price,
                        strategy=simulation_strategy,
                        horizon=simulation_horizon,
                        predicted_close=predicted_close,
                    )
                )

                ret_color = "#20D17A" if return_pct >= 0 else "#FF5360"

                render_html(
                    """
                    <div class="content animate-fade-up">
                        <div class="section-title">
                            Hasil Simulasi Pembelian
                        </div>
                    </div>
                    """
                )

                simulation_cards = f"""
                <div class="content">

                    <div class="cards-row">

                        <div class="result-card card-delay-1"
                             style="border-top:3px solid #38BDF8;">

                            <div class="card-title">
                                Modal
                            </div>

                            <div class="card-value">
                                {format_rupiah(capital)}
                            </div>

                            <div class="card-subtitle">
                                Modal investasi
                            </div>

                        </div>


                        <div class="result-card card-delay-2"
                             style="border-top:3px solid #F97316;">

                            <div class="card-title">
                                Jumlah Lot
                            </div>

                            <div class="card-value">
                                {lot:,}
                            </div>

                            <div class="card-subtitle">
                                {shares:,} saham
                            </div>

                        </div>


                        <div class="result-card card-delay-3"
                             style="border-top:3px solid #A855F7;">

                            <div class="card-title">
                                Harga Prediksi
                            </div>

                            <div class="card-value">
                                {format_rupiah(
                                    predicted_close,
                                    2
                                )}
                            </div>

                            <div class="card-subtitle">
                                {simulation_strategy}
                                •
                                {simulation_horizon}
                            </div>

                        </div>


                        <div class="result-card card-delay-4"
                             style="border-top:3px solid {ret_color};">

                            <div class="card-title">
                                Estimasi Return
                            </div>

                            <div class="card-value"
                                 style="color:{ret_color} !important;">
                                {return_pct:.2f}%
                            </div>

                            <div class="card-subtitle">
                                Estimasi keuntungan
                            </div>

                        </div>

                    </div>

                </div>
                """

                render_html(
                    simulation_cards
                )

                render_html(
                    f"""
                    <div class="content animate-fade-up">

                        <div class="info-box">

                            <div class="info-title">
                                📋 Detail Investasi
                            </div>

                            <div class="info-grid">
                                <div>
                                    <span class="data-label">Strategi</span>
                                    <b>{simulation_strategy}</b>
                                </div>

                                <div>
                                    <span class="data-label">Horizon</span>
                                    <b>{simulation_horizon}</b>
                                </div>

                                <div>
                                    <span class="data-label">Harga terakhir</span>
                                    <b>
                                        {format_rupiah(
                                            last_close,
                                            2
                                        )}
                                    </b>
                                </div>

                                <div>
                                    <span class="data-label">Harga beli</span>
                                    <b>
                                        {format_rupiah(
                                            buy_price,
                                            2
                                        )}
                                    </b>
                                </div>

                                <div>
                                    <span class="data-label">Jumlah saham</span>
                                    <b>{shares:,}</b>
                                </div>

                                <div>
                                    <span class="data-label">Dana digunakan</span>
                                    <b>
                                        {format_rupiah(
                                            used_capital
                                        )}
                                    </b>
                                </div>

                                <div>
                                    <span class="data-label">Sisa modal</span>
                                    <b>
                                        {format_rupiah(
                                            remaining_capital
                                        )}
                                    </b>
                                </div>

                                <div>
                                    <span class="data-label">Estimasi nilai investasi</span>
                                    <b>
                                        {format_rupiah(
                                            future_value
                                        )}
                                    </b>
                                </div>

                                <div>
                                    <span class="data-label">Estimasi untung/rugi</span>
                                    <b style="color:{ret_color} !important;">
                                        {format_rupiah(
                                            profit_loss
                                        )}
                                    </b>
                                </div>
                            </div>

                        </div>

                    </div>
                    """
                )

                render_html(
                    """
                    <div class="content animate-fade-up">
                        <div class="section-title">
                            Simulasi Tiga Skenario
                        </div>
                    </div>
                    """
                )

                table_df = scenario_df[
                    [
                        "Skenario",
                        "Harga Prediksi",
                        "Nilai Investasi",
                        "Untung/Rugi",
                        "Return (%)",
                    ]
                ].copy()

                table_df[
                    "Harga Prediksi"
                ] = table_df[
                    "Harga Prediksi"
                ].map(
                    lambda x:
                    format_rupiah(
                        x,
                        2
                    )
                )

                table_df[
                    "Nilai Investasi"
                ] = table_df[
                    "Nilai Investasi"
                ].map(
                    lambda x:
                    format_rupiah(x)
                )

                table_df[
                    "Untung/Rugi"
                ] = table_df[
                    "Untung/Rugi"
                ].map(
                    lambda x:
                    format_rupiah(x)
                )

                table_df[
                    "Return (%)"
                ] = table_df[
                    "Return (%)"
                ].map(
                    lambda x:
                    f"{x:.2f}%"
                )

                table_df = table_df.rename(
                    columns={
                        "Harga Prediksi": "Harga",
                    }
                )

                st.dataframe(
                    table_df,
                    hide_index=True,
                    use_container_width=True,
                )

                render_html('<div class="chart-wrap animate-fade-up">')
                fig = make_scenario_chart(
                    scenario_df
                )

                st.pyplot(
                    fig,
                    use_container_width=True,
                )

                plt.close(fig)
                render_html("</div>")

                render_html(
                    """
                    <div class="content animate-fade-up">

                        <div class="note-box">

                            <b>Catatan:</b>
                            simulasi menggunakan
                            1 lot = 100 saham dan belum
                            memperhitungkan biaya transaksi
                            serta pajak.

                        </div>

                    </div>
                    """
                )

            except Exception as e:

                render_html(
                    f"""
                    <div class="content">

                        <div class="error-box">

                            Prediksi tidak dapat dijalankan.

                            <br><br>

                            {repr(e)}

                        </div>

                    </div>
                    """
                )


# ============================================================
# CLEAN PREMIUM FINANCE THEME + RESPONSIVE & ANIMATIONS
# ============================================================
st.markdown(r"""
<style>

/* =========================================================
   GLOBAL / FULLSCREEN
   ========================================================= */
html, body, .stApp,
[data-testid="stAppViewContainer"],
[data-testid="stAppViewContainer"] > .main,
section.main {
    background:
        radial-gradient(circle at 8% 82%, rgba(18, 184, 122, .12), transparent 28%),
        radial-gradient(circle at 88% 12%, rgba(43, 105, 180, .14), transparent 32%),
        linear-gradient(135deg, #06101B 0%, #081722 52%, #06111D 100%)
        !important;
    color: #EAF2F7 !important;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
}

[data-testid="stHeader"] {
    background: transparent !important;
    height: 0 !important;
}

[data-testid="stToolbar"],
[data-testid="stDecoration"] {
    display: none !important;
}

.block-container {
    max-width: 1380px !important;
    width: 100% !important;
    padding: 0 24px 64px 24px !important;
    margin: 0 auto !important;
}

/* =========================================================
   ANIMATION KEYFRAMES
   ========================================================= */
@keyframes financeGridMove {
    from { background-position: 0 0, 0 0, 0 0, 0 0; }
    to   { background-position: 0 0, 0 0, -80px 0, 0 -80px; }
}

@keyframes marketFlow {
    from { transform: translate3d(0, 8px, 0) skewY(-8deg); opacity: .35; }
    to   { transform: translate3d(-45px, -8px, 0) skewY(-8deg); opacity: .62; }
}

@keyframes fadeInUp {
    from {
        opacity: 0;
        transform: translateY(18px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes fadeInDown {
    from {
        opacity: 0;
        transform: translateY(-14px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes headerGlow {
    0%, 100% { box-shadow: 0 12px 30px rgba(0,0,0,.22), inset 0 1px 0 rgba(255,255,255,.04); }
    50%      { box-shadow: 0 14px 36px rgba(32,209,122,.08), inset 0 1px 0 rgba(32,209,122,.14); }
}

.animate-fade-up {
    animation: fadeInUp 0.5s cubic-bezier(0.16, 1, 0.3, 1) both;
}

.animate-fade-down {
    animation: fadeInDown 0.55s cubic-bezier(0.16, 1, 0.3, 1) both;
}

.card-delay-1 { animation: fadeInUp 0.45s cubic-bezier(0.16, 1, 0.3, 1) 0.05s both; }
.card-delay-2 { animation: fadeInUp 0.45s cubic-bezier(0.16, 1, 0.3, 1) 0.12s both; }
.card-delay-3 { animation: fadeInUp 0.45s cubic-bezier(0.16, 1, 0.3, 1) 0.19s both; }
.card-delay-4 { animation: fadeInUp 0.45s cubic-bezier(0.16, 1, 0.3, 1) 0.26s both; }

/* =========================================================
   FINANCE ANIMATED BACKGROUND
   ========================================================= */
.stApp::before {
    content: "";
    position: fixed;
    inset: 0;
    z-index: 0;
    pointer-events: none;

    background:
        radial-gradient(circle at 15% 80%, rgba(16, 185, 129, .10), transparent 24%),
        radial-gradient(circle at 83% 28%, rgba(37, 99, 235, .09), transparent 25%),
        repeating-linear-gradient(
            90deg,
            transparent 0,
            transparent 78px,
            rgba(65, 110, 137, .045) 79px,
            transparent 80px
        ),
        repeating-linear-gradient(
            0deg,
            transparent 0,
            transparent 78px,
            rgba(65, 110, 137, .035) 79px,
            transparent 80px
        );

    animation: financeGridMove 18s linear infinite;
}

.stApp::after {
    content: "";
    position: fixed;
    width: 65vw;
    height: 35vh;
    right: -8vw;
    bottom: 5vh;
    z-index: 1;
    pointer-events: none;

    background:
        linear-gradient(
            145deg,
            transparent 0%,
            transparent 18%,
            rgba(32, 209, 122, .13) 18.5%,
            rgba(32, 209, 122, .13) 19%,
            transparent 19.5%,
            transparent 36%,
            rgba(255, 83, 96, .11) 36.5%,
            rgba(255, 83, 96, .11) 37%,
            transparent 37.5%,
            transparent 56%,
            rgba(32, 209, 122, .10) 56.5%,
            rgba(32, 209, 122, .10) 57%,
            transparent 57.5%
        );

    opacity: .55;
    filter: blur(.2px);
    transform: skewY(-8deg);
    animation: marketFlow 9s ease-in-out infinite alternate;
}

/* =========================================================
   EVERYTHING ABOVE BACKGROUND
   ========================================================= */
.dashboard-container,
div[data-testid="stTabs"],
.page-header,
.content,
.data-start-box,
.result-card,
.info-box,
.chart-wrap,
.note-box,
.error-box,
[data-testid="stSelectbox"],
[data-testid="stNumberInput"],
[data-testid="stButton"],
[data-testid="stDataFrame"] {
    position: relative !important;
    z-index: 10 !important;
}

/* =========================================================
   HEADER
   ========================================================= */
.dashboard-container {
    margin: 0 0 8px 0 !important;
    padding: 28px 32px !important;

    background:
        linear-gradient(
            120deg,
            rgba(9, 28, 44, .96),
            rgba(9, 38, 53, .92)
        ) !important;

    border: 1px solid rgba(75, 118, 140, .32) !important;
    border-top: none !important;
    border-radius: 0 0 20px 20px !important;
    animation: headerGlow 6s ease-in-out infinite;
}

.header-badge {
    display: inline-block;
    padding: 4px 10px;
    margin-bottom: 10px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.9px;
    color: #20D17A;
    background: rgba(32, 209, 122, 0.12);
    border: 1px solid rgba(32, 209, 122, 0.30);
    border-radius: 999px;
}

.dashboard-title {
    color: #F7FAFC !important;
    font-size: 30px !important;
    font-weight: 800 !important;
    letter-spacing: -.6px !important;
    line-height: 1.2 !important;
}

.dashboard-subtitle {
    color: #91A7B8 !important;
    font-size: 14px !important;
    margin-top: 6px !important;
}

/* =========================================================
   TABS
   ========================================================= */
div[data-testid="stTabs"] > div:first-child {
    background: rgba(5, 14, 24, .78) !important;
    border-bottom: 1px solid rgba(80, 117, 136, .24) !important;
    backdrop-filter: blur(12px) !important;
    border-radius: 12px 12px 0 0 !important;
    padding: 0 8px !important;
}

div[data-testid="stTabs"] button[data-baseweb="tab"] {
    background: transparent !important;
    color: #8297A7 !important;
    border: 0 !important;
    border-bottom: 2px solid transparent !important;
    font-weight: 600 !important;
    padding: 12px 18px !important;
    transition: all 0.25s ease !important;
}

div[data-testid="stTabs"] button[data-baseweb="tab"]:hover {
    color: #E2E8F0 !important;
}

div[data-testid="stTabs"] button[data-baseweb="tab"][aria-selected="true"] {
    color: #F8FAFC !important;
    border-bottom-color: #20D17A !important;
    background: rgba(32, 209, 122, .07) !important;
}

/* =========================================================
   PAGE HEADER & SECTION TITLES
   ========================================================= */
.page-header {
    margin-top: 20px !important;
    margin-bottom: 20px !important;
    padding: 20px 24px !important;

    background:
        linear-gradient(
            135deg,
            rgba(13, 30, 45, .75),
            rgba(7, 22, 35, .58)
        ) !important;

    border: 1px solid rgba(86, 125, 145, .28) !important;
    border-radius: 16px !important;
    box-shadow: 0 10px 26px rgba(0,0,0,.14) !important;
    backdrop-filter: blur(8px) !important;
}

.page-title {
    color: #F3F7FA !important;
    font-size: 24px !important;
    font-weight: 800 !important;
    line-height: 1.25 !important;
}

.page-description {
    color: #8FA5B6 !important;
    font-size: 14px !important;
    margin-top: 4px !important;
}

.content {
    margin-top: 14px !important;
    margin-bottom: 10px !important;
}

.input-title,
.section-title {
    color: #E2E8F0 !important;
    font-size: 15px !important;
    font-weight: 700 !important;
    letter-spacing: .5px !important;
    text-transform: uppercase !important;
    margin-bottom: 10px !important;
}

.section-title {
    margin-top: 22px !important;
    padding-bottom: 6px !important;
    border-bottom: 1px solid rgba(86, 125, 145, .24) !important;
}

/* =========================================================
   SETTINGS / FORM INPUTS
   ========================================================= */
.form-label {
    color: #9BAFBE !important;
    font-weight: 600 !important;
    font-size: 14px !important;
    padding-top: 8px !important;
}

div[data-testid="stSelectbox"] [data-baseweb="select"] > div,
div[data-testid="stNumberInput"] input {
    background: rgba(8, 22, 35, .92) !important;
    color: #F3F7FA !important;
    border: 1px solid rgba(88, 126, 145, .38) !important;
    border-radius: 10px !important;
    transition: all 0.25s ease !important;
}

div[data-testid="stSelectbox"] [data-baseweb="select"] > div:hover,
div[data-testid="stNumberInput"] input:focus {
    border-color: rgba(32, 209, 122, .65) !important;
    box-shadow: 0 0 0 2px rgba(32,209,122,.14) !important;
}

div[data-testid="stSelectbox"] svg {
    fill: #9AAEBB !important;
    color: #9AAEBB !important;
}

/* =========================================================
   DATA AWAL & INFO BOX (RESPONSIVE GRID)
   ========================================================= */
.data-start-box,
.info-box {
    padding: 18px 22px !important;
    background:
        linear-gradient(
            135deg,
            rgba(10, 31, 43, .82),
            rgba(8, 22, 35, .66)
        ) !important;

    border: 1px solid rgba(76, 117, 135, .32) !important;
    border-left: 4px solid #20D17A !important;
    border-radius: 14px !important;
    box-shadow: 0 10px 26px rgba(0,0,0,.14) !important;
    backdrop-filter: blur(8px) !important;
    transition: transform 0.25s ease, border-color 0.25s ease !important;
}

.data-start-box:hover,
.info-box:hover {
    transform: translateY(-2px);
    border-color: rgba(32, 209, 122, .48) !important;
}

.data-start-title,
.info-title {
    color: #20D17A !important;
    font-size: 15px !important;
    font-weight: 800 !important;
    margin-bottom: 12px !important;
}

.data-start-grid,
.info-grid {
    display: grid !important;
    grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
    gap: 12px 16px !important;
}

.data-start-grid > div,
.info-grid > div {
    display: flex !important;
    flex-direction: column !important;
    background: rgba(6, 17, 29, 0.45) !important;
    padding: 8px 12px !important;
    border-radius: 8px !important;
    border: 1px solid rgba(86, 125, 145, 0.16) !important;
}

.data-label {
    color: #7D95A5 !important;
    font-size: 12px !important;
    margin-bottom: 2px !important;
}

.data-start-grid b,
.info-grid b {
    color: #F1F6F8 !important;
    font-size: 14px !important;
}

.data-start-note {
    color: #8299A8 !important;
    font-size: 12px !important;
    margin-top: 12px !important;
    padding-top: 10px !important;
    border-top: 1px solid rgba(100, 135, 151, .18) !important;
    line-height: 1.45 !important;
}

/* =========================================================
   RESULT CARDS (RESPONSIVE 4 -> 2 -> 1 COLUMNS)
   ========================================================= */
.cards-row {
    display: grid !important;
    grid-template-columns: repeat(4, minmax(0, 1fr)) !important;
    gap: 16px !important;
    width: 100% !important;
}

.result-card {
    padding: 18px 20px !important;
    background:
        linear-gradient(
            145deg,
            rgba(12, 32, 48, .85),
            rgba(7, 20, 32, .72)
        ) !important;

    border: 1px solid rgba(76, 117, 136, .30) !important;
    border-radius: 14px !important;
    box-shadow: 0 10px 25px rgba(0,0,0,.15) !important;
    backdrop-filter: blur(8px) !important;
    transition: transform 0.28s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.28s ease, border-color 0.28s ease !important;
}

.result-card:hover {
    transform: translateY(-4px) !important;
    box-shadow: 0 16px 32px rgba(0,0,0,.28) !important;
    border-color: rgba(125, 165, 185, .48) !important;
}

.card-title {
    color: #879EAC !important;
    font-size: 12px !important;
    font-weight: 700 !important;
    text-transform: uppercase !important;
    letter-spacing: 0.6px !important;
}

.card-value {
    color: #F5F9FB !important;
    font-size: 22px !important;
    font-weight: 800 !important;
    margin: 8px 0 4px 0 !important;
    word-break: break-word !important;
}

.card-subtitle {
    color: #7D95A5 !important;
    font-size: 12.5px !important;
}

/* =========================================================
   CHART CONTAINER
   ========================================================= */
.chart-wrap {
    margin-top: 16px !important;
    padding: 14px !important;
    background: rgba(11, 29, 43, .82) !important;
    border: 1px solid rgba(76, 117, 136, .28) !important;
    border-radius: 16px !important;
    box-shadow: 0 12px 28px rgba(0,0,0,.16) !important;
}

/* =========================================================
   BUTTON
   ========================================================= */
div[data-testid="stButton"] > button {
    margin-top: 6px !important;
    background: linear-gradient(135deg, #159B55, #20C56F) !important;
    color: #FFFFFF !important;
    border: 1px solid rgba(32,209,122,.45) !important;
    border-radius: 10px !important;
    padding: 10px 20px !important;
    font-weight: 700 !important;
    letter-spacing: 0.3px !important;
    box-shadow: 0 8px 22px rgba(20,160,85,.22) !important;
    transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1) !important;
}

div[data-testid="stButton"] > button:hover {
    filter: brightness(1.08) !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 12px 28px rgba(32,209,122,.32) !important;
}

div[data-testid="stButton"] > button:active {
    transform: translateY(0) !important;
}

/* =========================================================
   NOTE & ERROR BOX
   ========================================================= */
.note-box {
    margin-top: 14px !important;
    padding: 14px 18px !important;
    background: rgba(55, 40, 8, .58) !important;
    color: #F3D36A !important;
    border: 1px solid rgba(217, 155, 38, .4) !important;
    border-left: 4px solid #EAB308 !important;
    border-radius: 10px !important;
    font-size: 13px !important;
}

.error-box {
    margin-top: 14px !important;
    padding: 16px 20px !important;
    background: rgba(69, 15, 22, .65) !important;
    color: #FCA5A5 !important;
    border: 1px solid rgba(239, 68, 68, .45) !important;
    border-left: 4px solid #EF4444 !important;
    border-radius: 10px !important;
    font-size: 13.5px !important;
}

/* =========================================================
   REMOVE WHITE STREAMLIT SURFACES
   ========================================================= */
[data-testid="stAppViewContainer"] .element-container,
[data-testid="stVerticalBlock"] {
    background: transparent !important;
}

/* =========================================================
   RESPONSIVE BREAKPOINTS (TABLET & MOBILE)
   ========================================================= */
@media (max-width: 1024px) {
    .cards-row {
        grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
    }
}

@media (max-width: 640px) {
    .block-container {
        padding-left: 12px !important;
        padding-right: 12px !important;
    }

    .dashboard-container {
        padding: 20px 18px !important;
        border-radius: 0 0 14px 14px !important;
    }

    .dashboard-title {
        font-size: 22px !important;
    }

    .page-header {
        padding: 16px !important;
    }

    .page-title {
        font-size: 20px !important;
    }

    .cards-row {
        grid-template-columns: 1fr !important;
        gap: 12px !important;
    }

    .data-start-grid,
    .info-grid {
        grid-template-columns: 1fr !important;
    }

    .card-value {
        font-size: 20px !important;
    }

    .form-label {
        padding-top: 0 !important;
        margin-bottom: 4px !important;
    }
}

</style>
""", unsafe_allow_html=True)
