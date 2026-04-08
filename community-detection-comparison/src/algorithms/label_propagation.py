import networkx as nx

def detect_communities(G):
    # Networkx function returns an iterator of sets
    communities_sets = nx.community.label_propagation_communities(G)
    
    # Convert to list of lists
    return [list(c) for c in communities_sets]
