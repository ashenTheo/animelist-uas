# Statistik dengan rekursi
from storage import EPISODES, RATING, WATCH


def total(data, kolom, i=0):
    if i == len(data):
        return 0
    return data[i][kolom] + total(data, kolom, i + 1)


def hitung_status(data, status, i=0):
    if i == len(data):
        return 0
    match = 1 if data[i][WATCH].startswith(status) else 0
    return match + hitung_status(data, status, i + 1)


def tampil_statistik(data):
    if not data:
        print("Belum ada data")
        return
    print("Total episode     :", total(data, EPISODES))
    print("Finished          :", hitung_status(data, "finished"))
    print("Watching          :", hitung_status(data, "watching"))
    print("Watch later       :", hitung_status(data, "watch later"))
    print("Dropped           :", hitung_status(data, "dropped"))
    print("Rata-rata rating  :", round(total(data, RATING) / len(data), 2))
