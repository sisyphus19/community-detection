import networkx as nx

def analyze_roles(G, communities=None, top_k=5):

    # Compute centralities
    print("Computing Betweenness Centrality...")
    # To reduce computation time for large graphs, one could use k sample nodes, but we'll use exact if possible
    # We will limit sample k to 100 for very large graphs
    k = min(100, G.number_of_nodes())
    betweenness = nx.betweenness_centrality(G, k=k, seed=42)
    
    print("Computing Degree Centrality...")
    degree = nx.degree_centrality(G)
    
    # Sort dictionaries to find top nodes
    top_bridges = sorted(betweenness.items(), key=lambda x: x[1], reverse=True)[:top_k]
    top_hubs = sorted(degree.items(), key=lambda x: x[1], reverse=True)[:top_k]
    
    print("\n--- Role Analysis ---")
    print("Top Bridge Nodes (High Betweenness):")
    for node, score in top_bridges:
        print(f"Node {node}: {score:.4f}")
        
    print("\nTop Hub Nodes (High Degree Centrality):")
    for node, score in top_hubs:
        print(f"Node {node}: {score:.4f}")
        
    return {
        'bridges': top_bridges,
        'hubs': top_hubs,
        'betweenness_dict': betweenness,
        'degree_dict': degree
    }
