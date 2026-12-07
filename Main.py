import copy
from storage import *
from anime import *
from algoritma import bubble_sort, linear_search
from statistik import tampil_statistik
from stack import Stack
from antrean import Queue
from linked_list import LinkedList
from genre_set import semua_genre, genre_sama
from anime_map import buat_index
from genre_tree import buat_tree, tampil_tree
from graph import buat_graph, rekomendasi, bfs

data = load_data()
antrean = Queue(int(b[0]) for b in baca_baris("queue.txt"))
history = LinkedList()
for b in baca_baris("history.txt"):
    history.append(b)
undo_stack = Stack()


def simpan():
    save_data(data)
    tulis_baris("queue.txt", [[i] for i in antrean.items])
    tulis_baris("history.txt", history.traverse())


def catat_undo(aksi):
    undo_stack.push((aksi, copy.deepcopy(data), list(antrean.items)))


def catat_history(a):
    history.append([a[ID], a[NAME], a[SEASON], a[WATCH]])


def tambah():
    id_baru = max([a[ID] for a in data], default=0) + 1
    baru = input_anime(id_baru)
    catat_undo("ADD " + baru[NAME])
    data.append(baru)
    if not baru[WATCH].startswith("watch later"):
        catat_history(baru)
    print(f"'{baru[NAME]}' ditambahkan.")


def edit():
    a = pilih_anime(data)
    if not a:
        return
    print("\n=== Edit (Enter = biarkan nilai lama) ===")
    baru = input_anime(a[ID], lama=a)
    catat_undo("EDIT " + a[NAME])
    progres_berubah = a[WATCH] != baru[WATCH]
    a[:] = baru
    if progres_berubah:
        catat_history(a)
    if a[WATCH] == "finished" or a[WATCH].startswith("dropped"):
        antrean.remove(a[ID])
    print("Anime diperbarui.")


def hapus():
    a = pilih_anime(data)
    if not a:
        return
    if input_pilihan(f"Hapus '{a[NAME]}'?", ["ya", "tidak"]) == "ya":
        catat_undo("DELETE " + a[NAME])
        data.remove(a)
        antrean.remove(a[ID])
        print("Anime dihapus.")
    else:
        print("Dibatalkan.")


def cari():
    print("1. Status rilis  2. Status nonton  3. Sebagian nama  4. Nama persis")
    p = input_angka("Pilih", 1, 4)
    kata = input_teks("Cari")
    if p == 4:
        ids = buat_index(data).get(kata.lower(), [])
        hasil = [cari_id(data, i) for i in ids]
    else:
        hasil = linear_search(data, [RELEASE, WATCH, NAME][p - 1], kata)
    print(f"\nDitemukan {len(hasil)} hasil.")
    tampil(hasil)


def urutkan():
    print("1. Rating  2. Nama  3. Episode")
    p = input_angka("Urutkan berdasarkan", 1, 3)
    kolom = [RATING, NAME, EPISODES][p - 1]
    terbalik = p != 2  # rating & episode: terbesar dulu; nama: A-Z
    tampil(bubble_sort(data, kolom, terbalik=terbalik))


def menu_antrean():
    daftar = []
    for i in antrean.items:
        a = cari_id(data, i)
        if a and a[WATCH] == "watch later":
            daftar.append(a)
    print("\n=== Watch Later (Queue) ===")
    tampil(daftar)
    p = input_angka("1.Tambah  2.Tonton berikutnya  3.Hapus  0.Kembali", 0, 3)
    if p == 1:
        a = pilih_anime(data)
        if a and a[WATCH] == "watch later" and a[ID] not in antrean.items:
            antrean.enqueue(a[ID])
            print(f"'{a[NAME]}' masuk antrean.")
        elif a:
            print("Hanya anime berstatus 'watch later' yang bisa ditambahkan, atau sudah ada di antrean.")
    elif p == 2 and not antrean.is_empty():
        ditemukan = False
        while not antrean.is_empty():
            a = cari_id(data, antrean.front())
            if a and a[WATCH] == "watch later":
                ditemukan = True
                break
            antrean.dequeue()
        if not ditemukan:
            print("Tidak ada anime watch later di antrean.")
            return
        if a[RELEASE] == "belum release":
            print(f"'{a[NAME]}' belum rilis.")
            return
        catat_undo("WATCH " + a[NAME])
        antrean.dequeue()
        a[WATCH] = f"watching 0/{a[EPISODES]}"
        catat_history(a)
        print(f"Mulai menonton '{a[NAME]}'.")
    elif p == 3:
        id_hapus = input_angka("ID yang dihapus dari antrean", 1)
        if id_hapus in antrean.items:
            antrean.remove(id_hapus)
            print("Dihapus dari antrean.")
        else:
            print("ID tidak ada di antrean.")


def menu_history():
    print("\n=== Watch History (Linked List) ===")
    daftar = history.traverse()
    if not daftar:
        print("History kosong.")
    else:
        for no, h in enumerate(daftar, 1):
            print(f"{no}. {h[1]} S{h[2]} - {h[3]}")
    p = input_angka("1.Cari  2.Hapus  3.Edit episode  0.Kembali", 0, 3)
    if p == 1:
        for h in history.search(input_teks("Nama")):
            print(f"  {h[1]} - {h[3]}")
    elif p == 2:
        if daftar:
            history.delete(input_angka("Nomor", 1, len(daftar)) - 1)
            print("Dihapus dari history.")
    elif p == 3:
        edit_history_episode()


def edit_history_episode():
    daftar = history.traverse()
    if not daftar:
        print("History kosong.")
        return
    no = input_angka("Nomor history yang diedit", 1, len(daftar))
    h = daftar[no - 1]
    anime = cari_id(data, int(h[0]))
    total_eps = anime[EPISODES] if anime else 9999
    print(f"Edit progress: {h[1]} (saat ini: {h[3]})")
    ditonton = input_angka(f"Episode sudah ditonton (0-{total_eps})", 0, total_eps)
    if ditonton == 0:
        status_baru = "watch later"
    elif anime and ditonton >= anime[EPISODES]:
        status_baru = "finished"
    else:
        status_baru = f"watching {ditonton}/{anime[EPISODES] if anime else total_eps}"
    h[3] = status_baru
    if anime:
        catat_undo("EDIT HISTORY " + anime[NAME])
        anime[WATCH] = status_baru
        if status_baru == "finished":
            antrean.remove(anime[ID])
    print(f"Progress diperbarui: {h[1]} -> {status_baru}")


def undo():
    if undo_stack.is_empty():
        print("Tidak ada yang bisa di-undo.")
        return
    if input_pilihan(f"Undo '{undo_stack.peek()[0]}'?", ["ya", "tidak"]) == "ya":
        aksi, data_lama, antrean_lama = undo_stack.pop()
        data[:] = data_lama
        antrean.items.clear()
        antrean.items.extend(antrean_lama)
        print("Berhasil di-undo.")


def menu_tree():
    print("\n=== Browse Genre (Tree) ===")
    root = buat_tree(data)
    tampil_tree(root)
    print("\nSemua genre:", ", ".join(sorted(semua_genre(data))) or "(belum ada)")
    kata = input("Cari genre (Enter = lewati): ").strip().lower()
    if kata:
        for node in root.children:
            if node.name.lower() == kata:
                print()
                tampil_tree(node)
                break
        else:
            print("Genre tidak ditemukan.")
    


def menu_graph():
    a = pilih_anime(data)
    if not a:
        return
    graph = buat_graph(data)
    print(f"\nRekomendasi untuk '{a[NAME]}':")
    rekom = rekomendasi(graph, a[ID])
    if not rekom:
        print("  (tidak ada rekomendasi berdasarkan genre yang sama)")
    for i, bobot in rekom:
        b = cari_id(data, i)
        print(f"  - {b[NAME]} S{b[SEASON]} (mirip {bobot}: {', '.join(genre_sama(a, b))})")
    jalur = bfs(graph, a[ID])
    print("Penelusuran BFS:", " -> ".join(cari_id(data, i)[NAME] for i in jalur))


menu = [
    ("Show All Anime", lambda: tampil(data)),
    ("Add Anime", tambah),
    ("Edit Anime", edit),
    ("Delete Anime", hapus),
    ("Search", cari),
    ("Sort", urutkan),
    ("Statistics", lambda: tampil_statistik(data)),
    ("Watch Later (Queue)", menu_antrean),
    ("Watch History (Linked List)", menu_history),
    ("Undo (Stack)", undo),
    ("Browse Genre (Tree)", menu_tree),
    ("Recommendation (Graph)", menu_graph),
]

while True:
    print("\n=== ANIME TRACKER ===")
    for no, (judul, _) in enumerate(menu, 1):
        print(f"{no}. {judul}")
    print("0. Exit")
    pilihan = input_angka("Pilih", 0, len(menu))
    if pilihan == 0:
        simpan()
        print("Data disimpan. Sampai jumpa!")
        break
    menu[pilihan - 1][1]()
    simpan()
