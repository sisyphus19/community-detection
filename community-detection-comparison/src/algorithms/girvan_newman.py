import networkx as nx

def detect_communities(G, max_splits=1):

    comp = nx.community.girvan_newman(G)
    communities = None
    
    # Extract the community structure at the requested level of hierarchy
    for i in range(max_splits):
        try:
            communities = next(comp)
        except StopIteration:
            break
            
    if communities is None:
        return [list(G.nodes())]
        
    return [list(c) for c in communities]
