from src.algorithms.louvain import detect_communities as louvain_detect
from src.evaluation.metrics import evaluate_modularity

def run_multi_resolution_analysis(G, resolutions=[0.5, 1.0, 1.5, 2.0]):
    results = []
    
    for res in resolutions:
        communities = louvain_detect(G, resolution=res)
        num_comm = len(communities)
        modularity = evaluate_modularity(G, communities)
        
        results.append({
            'resolution': res,
            'num_communities': num_comm,
            'modularity': modularity
        })
        
    return results
