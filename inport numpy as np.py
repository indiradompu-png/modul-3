import networkx as nx
import matplotlib.pyplot as plt

# Membuat graf
G = nx.Graph()

# Menentukan vertex
G.add_nodes_from(["Kos", "Fotokopi", "Kampus"])

# Menentukan edge
G.add_edge("Kos", "Fotokopi", weight=2)
G.add_edge("Fotokopi", "Kampus", weight=3)
G.add_edge("Kampus", "Kos", weight=3)

# Menentukan posisi vertex
pos = {
    "Kos": (0, 1),
    "Fotokopi": (3, 3),
    "Kampus": (1.3, 0)
}

# Membuat 2 gambar graf
plt.figure(figsize=(12, 5))

# Graf 1: Tidak berbobot
plt.subplot(1, 2, 1)
nx.draw(
    G, pos,
    with_labels=True,
    node_color="skyblue",
    node_size=2500,
    font_size=12,
    font_weight="bold"
)
plt.title("Graf Tidak Berbobot")

# Graf 2: Graf berbobot
plt.subplot(1, 2, 2)
nx.draw(
    G, pos,
    with_labels=True,
    node_color="lightgreen",
    node_size=2500,
    font_size=12,
    font_weight="bold"
)

# Menampilkan bobot jarak
bobot = nx.get_edge_attributes(G, "weight")
nx.draw_networkx_edge_labels(
    G, pos,
    edge_labels=bobot,
    font_size=12
)

plt.title("Graf Berbobot (Jarak km)")
plt.tight_layout()
plt.show()