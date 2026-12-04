import csv
import os
import io

file = "dataset/processed/steam_game_reviews_clean.csv"
folder = "dataset/processed/upload_parts"

os.makedirs(folder, exist_ok=True)

batas = 90 * 1024 * 1024

with open(file, "r", encoding="utf-8", newline="") as f:

    reader = csv.reader(f)
    header = next(reader)

    nomor = 1
    ukuran = 0

    output = None
    writer = None

    for row in reader:

        buffer = io.StringIO()
        temp = csv.writer(buffer)
        temp.writerow(row)

        isi = buffer.getvalue()
        ukuran_baris = len(isi.encode("utf-8"))

        if output is None or ukuran + ukuran_baris > batas:

            if output:
                output.close()

            nama = f"{folder}/part_{nomor:02d}.csv"

            output = open(
                nama, "w", encoding="utf-8", newline=""
            )

            writer = csv.writer(output)
            writer.writerow(header)

            nomor += 1
            ukuran = len(",".join(header).encode("utf-8"))

        writer.writerow(row)
        ukuran += ukuran_baris

    if output:
        output.close()

print("Pembagian data selesai.")
print("Jumlah file:", nomor - 1)
