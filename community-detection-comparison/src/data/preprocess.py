import networkx as nx

def preprocess_graph(G):

    print("Preprocessing graph...")
    
    # Remove self-loops
    if nx.number_of_selfloops(G) > 0:
        G.remove_edges_from(nx.selfloop_edges(G))
        print("Removed self-loops.")
        
    # Remove isolated nodes
    isolates = list(nx.isolates(G))
    if len(isolates) > 0:
        G.remove_nodes_from(isolates)
        print(f"Removed {len(isolates)} isolated nodes.")
        
    # Treat as undirected for most standard community detection tasks
    if G.is_directed():
        G = G.to_undirected()
        print("Converted graph to undirected.")
        
    # Extract largest connected component
    components = sorted(nx.connected_components(G), key=len, reverse=True)
    if not components:
        raise ValueError("Graph is fully empty after removing isolates.")
    
    largest_cc = components[0]
    G_lcc = G.subgraph(largest_cc).copy()
    
    print(f"Extracted Largest Connected Component: {G_lcc.number_of_nodes()} nodes, {G_lcc.number_of_edges()} edges.")
    return G_lcc
