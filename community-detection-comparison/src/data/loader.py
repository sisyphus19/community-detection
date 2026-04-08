import networkx as nx
import os
from src import config

def load_graph(filepath=None, use_fallback=True):

    if filepath and os.path.exists(filepath):
        print(f"Loading graph from {filepath}...")
        G = nx.read_edgelist(filepath, nodetype=int)
    elif use_fallback:
        print("Dataset not found or path not provided. Loading fallback (Zachary's Karate Club)...")
        G = nx.karate_club_graph()
    else:
        raise FileNotFoundError(f"Edge list file not found at {filepath} and fallback is disabled.")
    
    print_graph_stats(G)
    return G

def print_graph_stats(G):
    """
    Print basic node and edge statistics of the graph.
    """
    print(f"Graph loaded successfully.")
    print(f"Number of nodes: {G.number_of_nodes()}")
    print(f"Number of edges: {G.number_of_edges()}")
    print(f"Is Directed: {G.is_directed()}")
