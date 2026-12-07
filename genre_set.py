# SET: genre unik
from storage import GENRE

def semua_genre(data):
    genres = set()
    for a in data:
        for g in a[GENRE]:
            genres.add(g)
    return genres

def genre_sama(a, b):
    return set(a[GENRE]) & set(b[GENRE])  # irisan
