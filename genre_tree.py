# TREE: Anime (root) -> genre -> judul
from storage import NAME, SEASON, GENRE

class TreeNode:
    def __init__(self, name):
        self.name = name
        self.children = []

def buat_tree(data):
    root = TreeNode("Anime")
    nodes = {}
    for a in data:
        for g in a[GENRE]:
            if g not in nodes:
                nodes[g] = TreeNode(g)
                root.children.append(nodes[g])
            nodes[g].children.append(TreeNode(f"{a[NAME]} S{a[SEASON]}"))
    return root

def tampil_tree(node, level=0):  # rekursif
    print("    " * level + node.name)
    for child in node.children:
        tampil_tree(child, level + 1)
