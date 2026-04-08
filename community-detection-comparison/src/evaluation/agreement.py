from sklearn.metrics import adjusted_rand_score, normalized_mutual_info_score

def _communities_to_labels(communities, node_list):
    """
    Convert a list of communities (list of sets/lists) to a flat array of integer labels
    matching the order of elements in `node_list`.
    """
    # Create mapping from node to community ID
    node_to_cid = {}
    for cid, comm in enumerate(communities):
        for node in comm:
            node_to_cid[node] = cid
            
    # Map each node in the reference list to its label
    # Use -1 for nodes not found (though all nodes should be present)
    return [node_to_cid.get(node, -1) for node in node_list]

def compute_nmi(communities_1, communities_2, node_list):
    """
    Compute Normalized Mutual Information (NMI) between two community partitions.
    """
    labels_1 = _communities_to_labels(communities_1, node_list)
    labels_2 = _communities_to_labels(communities_2, node_list)
    return normalized_mutual_info_score(labels_1, labels_2)

def compute_ari(communities_1, communities_2, node_list):
    """
    Compute Adjusted Rand Index (ARI) between two community partitions.
    """
    labels_1 = _communities_to_labels(communities_1, node_list)
    labels_2 = _communities_to_labels(communities_2, node_list)
    return adjusted_rand_score(labels_1, labels_2)
