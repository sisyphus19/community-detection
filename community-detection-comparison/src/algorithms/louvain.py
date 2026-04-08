import community.community_louvain as community_louvain
import networkx as nx
from src.config import RANDOM_SEED

def detect_communities(G, resolution=1.0):

    partition_dict = community_louvain.best_partition(G, resolution=resolution, random_state=RANDOM_SEED)
    
    # Convert partition dict {node: cid} to a list of lists
    communities = {}
    for node, cid in partition_dict.items():
        if cid not in communities:
            communities[cid] = []
        communities[cid].append(node)
        
    return list(communities.values())
