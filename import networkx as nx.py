import networkx as nx 
import matplotlib.pyplot as plt 

G = nx.Graph() 
# Tambahkan edge dengan bobot 
G.add_edge("A", "B", weight=4) 
G.add_edge("A", "C", weight=2) 
G.add_edge("B", "D", weight=3) 
G.add_edge("C", "D", weight=1) 
G.add_edge("D", "E", weight=4) 

nx.draw(G, with_labels=True, 
node_color='lightblue', 
node_size=800) 
plt.show()

pos = nx.spring_layout(G) 
# Gambar graf dasar 
nx.draw(G, pos, with_labels=True,       
         node_color='lightblue',        
         node_size=800) 

# Tampilkan bobot edge 
labels = nx.get_edge_attributes(   
    G, "weight") 
nx.draw_networkx_edge_labels(    
    G, pos, edge_labels=labels) 

plt.title("Graf Jaringan Kampus") 
plt.show()

# Shortest path: A → C → D → E 
path_edges = [("A","C"), ("C","D"), ("D","E")] 

# Warna berbeda untuk path 
edge_colors = [ 
    "red" if e in path_edges  
    else "black" 
    for e in G.edges() 
] 

nx.draw(G, pos, 
    edge_color=edge_colors, 
    width=[3 if e in path_edges 
    else 1 for e in G.edges()], 
    with_labels=True)

# Cell 1: Import library 
import numpy as np 
from collections import deque 
import networkx as nx 
import matplotlib.pyplot as plt 

# Cell 2: Definisi graf 
graph = { 
    "A": [("B",4), ("C",2)], 
    "B": [("A",4), ("D",3)], 
    "C": [("A",2), ("D",1)], 
    "D": [("B",3), ("C",1), 
    ("E",5)], 
    "E": [("D",5)] 
    } 

# Cell 3: dst.

graph = {    
    "A": [("B", 4), ("C", 2)],    
    "B": [("A", 4), ("D", 3)],    
    "C": [("A", 2), ("D", 1)],    
    "D": [("B", 3), ("C", 1),           
    ("E", 5)],    
    "E": [("D", 5)] 
} 
# Iterasi untuk verifikasi 
for vertex, neighbors in graph.items():    
    print(f"\nVertex {vertex}:")    
    for neighbor, weight in neighbors:        
        print(f"  → {neighbor} "              
              f"(bobot: {weight})")

import networkx as nx 
import matplotlib.pyplot as plt 

G = nx.Graph() 

# Tambahkan edge dengan bobot 
edges = [("A","B",4), ("A","C",2),         
         ("B","D",3), ("C","D",1),         
         ("D","E",5)] 
for u, v, w in edges:    
      G.add_edge(u, v, weight=w) 
      
# Layout dan gambar 
pos = nx.spring_layout(G, seed=42) 
nx.draw(G, pos,        
        with_labels=True,        
        node_color="lightblue",        
        node_size=1000,        
        font_size=12) 

# Bobot edge 
labels = nx.get_edge_attributes(    
     G, "weight") 
nx.draw_networkx_edge_labels(    
     G, pos, edge_labels=labels) 

plt.title("Graf Jaringan - Modul 3") 
plt.show()

pos = nx.spring_layout(G, seed=42) 

# Gambar semua edge (abu-abu) 
nx.draw_networkx_edges(    
     G, pos, edge_color="gray",    
     width=2) 
# Gambar semua node 
nx.draw_networkx_nodes(    
     G, pos, node_color="lightblue",   
     node_size=1000) 

# Label node 
nx.draw_networkx_labels(G, pos) 

# Label bobot edge 
labels = nx.get_edge_attributes(    
     G, "weight") 
nx.draw_networkx_edge_labels(    
     G, pos, edge_labels=labels,    
     font_color="darkred") 

plt.axis("off") 
plt.show()

# Shortest path: A → C → D → E 
sp = ["A", "C", "D", "E"] 

# Daftar edge pada shortest path 
path_edges = list(    
     zip(sp[:-1], sp[1:])) 
# [("A","C"), ("C","D"), ("D","E")] 

# # Warna semua edge 
edge_colors = [    
     "red" if (u,v) in path_edges    
     or (v,u) in path_edges    
    else "lightgray"    
    for u,v in G.edges() 
] 
edge_widths = [    
     4 if (u,v) in path_edges   
     or (v,u) in path_edges    
     else 1.5    
     for u,v in G.edges() 
] 

nx.draw(G, pos,    
        edge_color=edge_colors,    
        width=edge_widths,   
        with_labels=True,    
        node_color="lightblue",    
        node_size=1000)