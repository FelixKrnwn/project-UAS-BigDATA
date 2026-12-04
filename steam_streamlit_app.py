
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
import re

st.set_page_config(
    page_title="Analisis Ulasan Steam",
    page_icon="🎮",
    layout="wide"
)

DEFAULT_FILE = "steam_game_reviews_clean.csv"


@st.cache_resource(show_spinner="Memuat dataset...")
def load_data(file_path):
    df = pd.read_csv(
        file_path,
        low_memory=False
    )

  
    for col in ["hours_played", "helpful", "funny"]:
        if col in df.columns:
            df[col] = pd.to_numeric(
                df[col],
                errors="coerce"
            )

   
    if "date" in df.columns:
        years = (
            df["date"]
            .astype("string")
            .str.extract(
                r"\b(20\d{2}|19\d{2})\b",
                expand=False
            )
        )

        df["tahun"] = pd.to_numeric(
            years,
            errors="coerce"
        )

   
    if "recommendation" in df.columns:
        df["recommendation"] = (
            df["recommendation"]
            .astype("string")
            .str.strip()
        )

        df["recommendation"] = (
            df["recommendation"]
            .fillna("Tidak diketahui")
            .replace("", "Tidak diketahui")
        )

    return df


st.title("🎮 Analisis Ulasan Game Steam")
st.caption(
    "Dashboard interaktif untuk melihat pola ulasan, "
    "rekomendasi, dan aktivitas pemain."
)


with st.sidebar:
    st.header("Pengaturan data")
    path = st.text_input("Lokasi file CSV", DEFAULT_FILE)


if not Path(path).exists():
    st.warning(f"File tidak ditemukan: {path}")
    st.stop()

try:
    df = load_data(path)
except Exception as e:
    st.error(f"Dataset gagal dibaca: {e}")
    st.stop()

required = {
    "review",
    "hours_played",
    "helpful",
    "funny",
    "recommendation",
    "date",
    "game_name",
    "username"
}

missing = required - set(df.columns)

if missing:
    st.error(
        "Kolom dataset tidak ditemukan: "
        + ", ".join(sorted(missing))
    )
    st.stop()


total_dataset = len(df)

def extract_year(value):
    if pd.isna(value):
        return None

    match = re.search(
        r"\b(20\d{2}|19\d{2})\b",
        str(value).strip()
    )

    return int(match.group(1)) if match else None


df["tahun"] = df["date"].map(extract_year)

df["recommendation"] = (
    df["recommendation"]
    .astype(str)
    .str.strip()
)

df.loc[
    df["recommendation"].isin(["", "nan", "None"]),
    "recommendation"
] = "Tidak diketahui"


# Statistik tanggal
tanggal_valid = df["tahun"].notna().sum()
tanggal_tidak_valid = df["tahun"].isna().sum()

with st.sidebar:
    st.divider()
    st.header("Filter dashboard")

    rec_options = sorted(
        df["recommendation"].dropna().unique().tolist()
    )

    selected_rec = st.multiselect(
        "Rekomendasi",
        rec_options,
        default=rec_options
    )

    year_values = sorted(
        df["tahun"].dropna().astype(int).unique().tolist()
    )

    selected_years = st.multiselect(
        "Tahun ulasan",
        year_values,
        default=year_values
    )

    game_options = sorted(
        df["game_name"].dropna().astype(str).unique().tolist()
    )

    selected_games = st.multiselect(
        "Game (opsional)",
        game_options
    )




mask = df["recommendation"].isin(selected_rec)


if set(selected_years) != set(year_values):
    mask &= df["tahun"].isin(selected_years)


if selected_games:
    mask &= df["game_name"].isin(selected_games)

filtered = df.loc[mask]


total_reviews = len(filtered)

total_games = filtered["game_name"].nunique()

positive = (
    filtered["recommendation"] == "Recommended"
).sum()

negative = (
    filtered["recommendation"] == "Not Recommended"
).sum()

known_recommendations = positive + negative

positive_pct = (
    positive / known_recommendations * 100
    if known_recommendations else 0
)

avg_hours = filtered["hours_played"].mean()
avg_helpful = filtered["helpful"].mean()
avg_funny = filtered["funny"].mean()


st.subheader("Ringkasan Dataset")

k1, k2, k3, k4 = st.columns(4)

k1.metric(
    "Total ulasan dataset",
    f"{total_dataset:,.0f}".replace(",", ".")
)

k2.metric(
    "Ulasan setelah filter",
    f"{total_reviews:,.0f}".replace(",", ".")
)

k3.metric(
    "Game dianalisis",
    f"{total_games:,.0f}".replace(",", ".")
)

k4.metric(
    "Rekomendasi positif",
    f"{positive_pct:.2f}%"
)

k5, k6, k7, k8 = st.columns(4)

k5.metric(
    "Ulasan positif",
    f"{positive:,.0f}".replace(",", ".")
)

k6.metric(
    "Ulasan negatif",
    f"{negative:,.0f}".replace(",", ".")
)

k7.metric(
    "Rata-rata jam bermain",
    f"{avg_hours:,.2f}" if pd.notna(avg_hours) else "-"
)

k8.metric(
    "Rata-rata helpful",
    f"{avg_helpful:,.2f}" if pd.notna(avg_helpful) else "-"
)

st.caption(
    f"Data tanggal valid: {tanggal_valid:,} | "
    f"Data tanggal kosong/tidak dikenali: {tanggal_tidak_valid:,}"
    .replace(",", ".")
)

st.divider()

left, right = st.columns(2)

with left:
    st.subheader("Komposisi rekomendasi")

    rec_counts = (
        filtered["recommendation"]
        .value_counts()
        .reset_index()
    )

    rec_counts.columns = ["rekomendasi", "jumlah"]

    if not rec_counts.empty:
        fig = px.pie(
            rec_counts,
            names="rekomendasi",
            values="jumlah",
            hole=0.45
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )
    else:
        st.info("Tidak ada data rekomendasi.")

with right:
    st.subheader("Tren ulasan berdasarkan tahun")

    yearly = (
        filtered.dropna(subset=["tahun"])
        .groupby("tahun")
        .size()
        .reset_index(name="jumlah_ulasan")
    )

    if not yearly.empty:
        fig = px.line(
            yearly,
            x="tahun",
            y="jumlah_ulasan",
            markers=True
        )

        fig.update_xaxes(dtick=1)

        st.plotly_chart(
            fig,
            width="stretch"
        )
    else:
        st.info("Tidak ada data tahun untuk filter ini.")


left, right = st.columns(2)

with left:
    st.subheader("10 game dengan ulasan terbanyak")

    top_games = (
        filtered.groupby("game_name")
        .size()
        .sort_values(ascending=False)
        .head(10)
        .reset_index(name="jumlah_ulasan")
    )

    if not top_games.empty:
        fig = px.bar(
            top_games.sort_values("jumlah_ulasan"),
            x="jumlah_ulasan",
            y="game_name",
            orientation="h"
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

with right:
    st.subheader("Rata-rata jam bermain berdasarkan rekomendasi")

    hours_rec = (
        filtered.groupby("recommendation")["hours_played"]
        .mean()
        .reset_index()
    )

    if not hours_rec.empty:
        fig = px.bar(
            hours_rec,
            x="recommendation",
            y="hours_played"
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )


left, right = st.columns(2)

with left:
    st.subheader("Rata-rata helpful berdasarkan rekomendasi")

    helpful_rec = (
        filtered.groupby("recommendation")["helpful"]
        .mean()
        .reset_index()
    )

    if not helpful_rec.empty:
        fig = px.bar(
            helpful_rec,
            x="recommendation",
            y="helpful"
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

with right:
    st.subheader("Rata-rata funny berdasarkan rekomendasi")

    funny_rec = (
        filtered.groupby("recommendation")["funny"]
        .mean()
        .reset_index()
    )

    if not funny_rec.empty:
        fig = px.bar(
            funny_rec,
            x="recommendation",
            y="funny"
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )


st.subheader("Distribusi jam bermain")

hours_data = filtered["hours_played"].dropna()

if not hours_data.empty:

    display_hours = hours_data[
        hours_data <= hours_data.quantile(0.99)
    ]

    fig = px.histogram(
        display_hours,
        nbins=40
    )

    fig.update_xaxes(
        title="Jam bermain (hingga persentil ke-99)"
    )

    fig.update_yaxes(
        title="Jumlah ulasan"
    )

    st.plotly_chart(
        fig,
        width="stretch"
    )

    st.caption(
        "Tampilan histogram dibatasi hingga persentil ke-99 "
        "agar nilai ekstrem tidak mendominasi grafik."
    )



st.subheader(
    "Game dengan persentase rekomendasi tertinggi"
)

game_stats = (
    filtered.groupby("game_name")
    .agg(
        total_ulasan=("recommendation", "size"),
        ulasan_positif=(
            "recommendation",
            lambda x: (x == "Recommended").sum()
        )
    )
    .reset_index()
)

game_stats["persentase_positif"] = (
    game_stats["ulasan_positif"]
    / game_stats["total_ulasan"]
    * 100
)

game_stats = (
    game_stats[
        game_stats["total_ulasan"] >= 100
    ]
    .sort_values(
        "persentase_positif",
        ascending=False
    )
    .head(10)
)

if not game_stats.empty:

    fig = px.bar(
        game_stats.sort_values("persentase_positif"),
        x="persentase_positif",
        y="game_name",
        orientation="h",
        hover_data=[
            "total_ulasan",
            "ulasan_positif"
        ]
    )

    fig.update_xaxes(
        title="Persentase rekomendasi positif (%)"
    )

    st.plotly_chart(
        fig,
        width="stretch"
    )

    st.caption(
        "Game dibatasi pada minimal 100 ulasan "
        "untuk mengurangi bias dari sampel kecil."
    )


with st.expander("Lihat data yang sedang dianalisis"):

    st.write(
        f"Total dataset awal: "
        f"{total_dataset:,}".replace(",", ".")
    )

    st.write(
        f"Jumlah baris setelah filter: "
        f"{len(filtered):,}".replace(",", ".")
    )

    st.dataframe(
        filtered.head(1000),
        width="stretch"
    )

    st.download_button(
        "Unduh data hasil filter (CSV)",
        filtered.to_csv(index=False).encode("utf-8"),
        "steam_reviews_filtered.csv",
        "text/csv"
    )


st.caption(
    "Sumber data: dataset Steam Game Reviews "
    "yang telah melalui proses pembersihan."
)
