import networkx as nx

def extract_features(G, communities):
    features = {}

    degree = dict(G.degree())
    betweenness = nx.betweenness_centrality(G)
    clustering = nx.clustering(G)
    pagerank = nx.pagerank(G)   
    
    node_to_comm = {}
    for i, comm in enumerate(communities):
        for node in comm:
            node_to_comm[node] = i

    # community sizes
    comm_sizes = {i: len(comm) for i, comm in enumerate(communities)}

    for node in G.nodes():
        # safety fallback (just in case)
        comm_id = node_to_comm.get(node, -1)
        comm_size = comm_sizes.get(comm_id, 0)

        features[node] = [
            degree[node],
            betweenness[node],
            clustering[node],
            comm_id,
            comm_size,
            pagerank[node]
        ]

    return features