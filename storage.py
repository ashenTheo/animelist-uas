# Baca dan simpan file
import os

ID, NAME, SEASON, EPISODES, RATING, RELEASE, WATCH, GENRE = range(8)

FOLDER = os.path.dirname(os.path.abspath(__file__))

def path(nama):
    return os.path.join(FOLDER, nama)

def baca_baris(nama_file):
    try:
        with open(path(nama_file)) as f:
            return [b.strip().split("|") for b in f if b.strip()]
    except FileNotFoundError:
        return []

def tulis_baris(nama_file, baris):
    with open(path(nama_file), "w") as f:
        for b in baris:
            f.write("|".join(str(x) for x in b) + "\n")

def load_data():
    data = []
    for b in baca_baris("data.txt"):
        if len(b) == 6:  # format lama tanpa ID & genre
            b = [len(data) + 1] + b + ["Unknown"]
        elif len(b) == 7:  # punya ID, belum genre
            b = b + ["Unknown"]
        data.append([int(b[0]), b[1], int(b[2]), int(b[3]), float(b[4]),
                     b[5], b[6], b[7].split(",")])
    return data

def save_data(data):
    tulis_baris("data.txt", [a[:GENRE] + [",".join(a[GENRE])] for a in data])
