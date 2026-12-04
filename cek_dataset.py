
import pandas as pd
import os

folder = "dataset/raw"

files = [
    "games_ranking.csv",
    "games_description.csv",
    "steam_game_reviews.csv"
]

for file in files:
    path = os.path.join(folder, file)

    print("\n================================")
    print("NAMA FILE:", file)
    print("================================")

    # Membaca data secara bertahap
    total_rows = 0

    for chunk in pd.read_csv(path, chunksize=100000):
        total_rows += len(chunk)

    # Membaca sebagian data untuk memeriksa kolom
    sample = pd.read_csv(path, nrows=5)

    print("Jumlah baris:", total_rows)
    print("Jumlah kolom:", len(sample.columns))
    print("Nama kolom:", list(sample.columns))
    print("Ukuran file (MB):",
          round(os.path.getsize(path) / (1024 * 1024), 2))
