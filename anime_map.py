# DICTIONARY: nama anime -> daftar ID
from storage import ID, NAME

def buat_index(data):
    index = {}
    for a in data:
        key = a[NAME].lower()
        if key not in index:
            index[key] = []
        index[key].append(a[ID])
    return index
