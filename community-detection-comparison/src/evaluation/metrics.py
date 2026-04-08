import networkx as nx

def evaluate_modularity(G, communities):
    """
    Compute the modularity of the given community structure.
    Communities should be a list of lists or list of sets.
    """
    if not communities or len(communities) == 0:
        return 0.0
    return nx.community.modularity(G, communities)

def evaluate_num_communities(communities):
    """
    Return the total number of detected communities.
    """
    return len(communities)
