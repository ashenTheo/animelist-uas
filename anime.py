# Input, validasi, dan tampilan anime
from storage import *

RELEASE_OPTIONS = ["completed", "onair", "hiatus", "belum release"]
WATCH_OPTIONS = ["watch later", "watching", "finished", "dropped"]


def input_angka(pesan, minimal, maksimal=100000, tipe=int, lama=None):
    """Minta angka. Enter = pakai nilai lama (saat edit)."""
    while True:
        try:
            teks = input(f"{pesan}" + (f" [{lama}]: " if lama is not None else ": ")).strip()
            if teks == "" and lama is not None:
                return lama
            nilai = tipe(teks)
            if minimal <= nilai <= maksimal:
                return nilai
        except ValueError:
            pass
        print(f"Masukkan angka {minimal} - {maksimal}")


def input_teks(pesan, lama=None):
    """Minta teks. Enter = pakai nilai lama (saat edit)."""
    while True:
        teks = input(f"{pesan}" + (f" [{lama}]: " if lama is not None else ": ")).strip()
        if teks == "" and lama is not None:
            return lama
        if teks and "|" not in teks:
            return teks
        print("Tidak boleh kosong atau berisi |")


def input_pilihan(pesan, opsi, lama=None):
    """Tampilkan opsi bernomor, return teks pilihan."""
    print(pesan)
    for i, o in enumerate(opsi, 1):
        print(f"  {i}. {o}")
    while True:
        teks = input("Pilih" + (f" [{lama}]: " if lama is not None else ": ")).strip()
        if teks == "" and lama is not None:
            return lama
        if teks.isdigit() and 1 <= int(teks) <= len(opsi):
            return opsi[int(teks) - 1]
        print("Pilihan tidak valid")


def status_watch(watch):
    """'watching 6/24' -> 'watching'"""
    for s in ("watching", "dropped", "finished", "watch later"):
        if watch.startswith(s):
            return s
    return "watch later"


def progress_watch(watch):
    """'watching 6/24' -> 6"""
    if watch.startswith("watching") or watch.startswith("dropped"):
        try:
            return int(watch.split()[1].split("/")[0])
        except (IndexError, ValueError):
            return 0
    return None


def input_watch(episodes, release, lama=None):
    if release == "belum release":
        print("Status nonton otomatis 'watch later' (belum rilis).")
        return "watch later"
    status_lama = status_watch(lama) if lama else None
    progress_lama = progress_watch(lama) if lama else None
    status = input_pilihan("Status nonton:", WATCH_OPTIONS, status_lama)
    if status in ("watching", "dropped"):
        if status != status_lama:
            progress_lama = None
        ditonton = input_angka(f"Episode sudah ditonton (0-{episodes})", 0, episodes, lama=progress_lama)
        return f"{status} {ditonton}/{episodes}"
    return status


def input_anime(id_anime, lama=None):
    """Input data anime baru, atau edit (lama = data lama)."""
    nama = input_teks("Nama", lama[NAME] if lama else None)
    season = input_angka("Season", 1, lama=lama[SEASON] if lama else None)
    episodes = input_angka("Jumlah episode", 1, lama=lama[EPISODES] if lama else None)
    rating = input_angka("Rating (1-10)", 1, 10, float, lama=lama[RATING] if lama else None)
    rilis = input_pilihan("Status rilis:", RELEASE_OPTIONS, lama[RELEASE] if lama else None)
    watch = input_watch(episodes, rilis, lama[WATCH] if lama else None)
    genres = []
    while not genres:
        teks = input_teks("Genre (pisahkan koma)", ", ".join(lama[GENRE]) if lama else None)
        genres = list({g.strip().title() for g in teks.split(",") if g.strip()})
    return [id_anime, nama, season, episodes, rating, rilis, watch, genres]


def tampil(data):
    if not data:
        print("Tidak ada data")
        return
    print()
    print(f"{'ID':<5}{'Nama':<24}{'S':<4}{'Eps':<6}{'Rating':<8}{'Rilis':<14}{'Status':<20}{'Genre'}")
    print("-" * 105)
    for a in data:
        print(f"{a[ID]:<5}{a[NAME][:22]:<24}{a[SEASON]:<4}{a[EPISODES]:<6}"
              f"{a[RATING]:<8}{a[RELEASE]:<14}{a[WATCH]:<20}{', '.join(a[GENRE])}")


def cari_id(data, id_anime):
    for a in data:
        if a[ID] == id_anime:
            return a
    return None


def pilih_anime(data):
    if not data:
        print("Tidak ada data")
        return None
    tampil(data)
    a = cari_id(data, input_angka("ID anime (0 batal)", 0))
    return a
