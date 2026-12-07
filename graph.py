# GRAPH: anime = vertex, genre yang sama = edge (bobot = jumlah genre sama)
from storage import ID
from genre_set import genre_sama

def buat_graph(data):
    graph = {a[ID]: {} for a in data}
    for a in data:
        for b in data:
            bobot = len(genre_sama(a, b))
            if a[ID] != b[ID] and bobot > 0:
                graph[a[ID]][b[ID]] = bobot
    return graph

def rekomendasi(graph, mulai):
    return sorted(graph[mulai].items(), key=lambda x: x[1], reverse=True)

def bfs(graph, mulai):
    dikunjungi = [mulai]
    antre = [mulai]
    while antre:
        sekarang = antre.pop(0)
        for tetangga in graph[sekarang]:
            if tetangga not in dikunjungi:
                dikunjungi.append(tetangga)
                antre.append(tetangga)
    return dikunjungi
