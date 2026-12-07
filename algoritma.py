# Bubble sort dan linear search
from storage import NAME


def bubble_sort(data, kolom, terbalik=False):
    hasil = data[:]
    for i in range(len(hasil) - 1):
        for j in range(len(hasil) - 1 - i):
            kiri, kanan = hasil[j][kolom], hasil[j + 1][kolom]
            if kolom == NAME:
                kiri, kanan = kiri.lower(), kanan.lower()
            if (kiri < kanan) if terbalik else (kiri > kanan):
                hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]
    return hasil


def linear_search(data, kolom, kata):
    kata = kata.lower()
    return [a for a in data if kata in str(a[kolom]).lower()]
