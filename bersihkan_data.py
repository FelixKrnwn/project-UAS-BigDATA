import pandas as pd
import numpy as np

file = "dataset/raw/steam_game_reviews.csv"

hasil = []

for df in pd.read_csv(file, chunksize=100000, low_memory=False):

    df["hours_played"] = pd.to_numeric(
        df["hours_played"].astype(str).str.replace(",", "", regex=False),
        errors="coerce"
    )

    df["helpful"] = pd.to_numeric(
        df["helpful"].astype(str).str.replace(",", "", regex=False),
        errors="coerce"
    )

    df["funny"] = pd.to_numeric(
        df["funny"].astype(str).str.replace(",", "", regex=False),
        errors="coerce"
    )

    df.loc[
    df["funny"].isin([4294967295, 4294967293]),
    "funny"
    ] = np.nan

    df["recommendation"] = df["recommendation"].str.strip().str.title()

    hasil.append(df)

data = pd.concat(hasil, ignore_index=True)

data.to_csv(
    "dataset/processed/steam_game_reviews_clean.csv",
    index=False
)

print("Total data bersih:", len(data))
print("Total kolom:", len(data.columns))
print("File CLEAN berhasil dibuat")
