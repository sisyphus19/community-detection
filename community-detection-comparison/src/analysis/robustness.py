import networkx as nx
import random
import copy
from src.evaluation.agreement import compute_nmi, compute_ari
from src.config import RANDOM_SEED

def perturb_graph(G, noise_level=0.05):

    random.seed(RANDOM_SEED)
    G_noisy = copy.deepcopy(G)
    
    num_edges = G_noisy.number_of_edges()
    num_to_modify = max(1, int(num_edges * noise_level))
    
    # 1. Remove edges
    edges = list(G_noisy.edges())
    edges_to_remove = random.sample(edges, min(num_to_modify, len(edges)))
    G_noisy.remove_edges_from(edges_to_remove)
    
    # 2. Add edges
    nodes = list(G_noisy.nodes())
    edges_added = 0
    while edges_added < num_to_modify:
        u, v = random.sample(nodes, 2)
        if not G_noisy.has_edge(u, v):
            G_noisy.add_edge(u, v)
            edges_added += 1
            
    return G_noisy

def evaluate_robustness(G, algorithm_func, noise_levels=[0.05, 0.1, 0.2]):
    """
    Evaluate the robustness of a community detection algorithm.
    algorithm_func: A callable that takes a graph and returns communities (list of lists).
    Returns a dictionary of stability scores at different noise levels.
    """
    # Base communities
    base_communities = algorithm_func(G)
    node_list = list(G.nodes())
    
    results = []
    
    for noise in noise_levels:
        G_perturbed = perturb_graph(G, noise_level=noise)
        noisy_communities = algorithm_func(G_perturbed)
        
        nmi = compute_nmi(base_communities, noisy_communities, node_list)
        ari = compute_ari(base_communities, noisy_communities, node_list)
        
        results.append({
            'noise_level': noise,
            'nmi': nmi,
            'ari': ari
        })
        
    return results
