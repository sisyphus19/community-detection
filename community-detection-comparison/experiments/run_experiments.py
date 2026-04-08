import time
import os
import pandas as pd

from src.config import DEFAULT_EDGE_LIST, RESULTS_DIR
from src.data.loader import load_graph
from src.data.preprocess import preprocess_graph

from src.algorithms.louvain import detect_communities as louvain_detect
from src.algorithms.girvan_newman import detect_communities as gn_detect
from src.algorithms.label_propagation import detect_communities as lp_detect

from src.evaluation.metrics import evaluate_modularity, evaluate_num_communities
from src.evaluation.agreement import compute_nmi, compute_ari

from src.analysis.robustness import evaluate_robustness
from src.analysis.roles import analyze_roles
from src.analysis.multi_resolution import run_multi_resolution_analysis
from src.diffusion.sir import simulate_sir

from src.visualization.plot_results import (
    plot_modularity_comparison, 
    plot_runtime_comparison, 
    plot_stability_trends,
    plot_multi_resolution_trends,
    plot_diffusion_curve
)
from src.utils.helpers import save_dataframe, display_summary

def run_pipeline(edge_list_path=DEFAULT_EDGE_LIST):

    print("\n[1] Loading and Preprocessing Graph")
    G_raw = load_graph(edge_list_path)
    G = preprocess_graph(G_raw)
    
    algorithms = {
        'Louvain': louvain_detect,
        'Girvan-Newman': gn_detect,
        'Label-Propagation': lp_detect
    }
    
    results_base = []
    partitions = {}
    
    print("\n[2] Running Community Detection Algorithms")
    for algo_name, algo_func in algorithms.items():
        print(f"Running {algo_name}...")
        start_time = time.time()
        communities = algo_func(G)
        runtime = time.time() - start_time
        
        modularity = evaluate_modularity(G, communities)
        num_comm = evaluate_num_communities(communities)
        
        partitions[algo_name] = communities
        
        results_base.append({
            'algorithm': algo_name,
            'modularity': modularity,
            'runtime': runtime,
            'num_communities': num_comm
        })
        
    df_results = pd.DataFrame(results_base)
    display_summary(df_results)
    
    print("\n[3] Generating Base Plots")
    plot_modularity_comparison(df_results)
    plot_runtime_comparison(df_results)
    
    print("\n[4] Running Robustness Analysis")
    noise_levels = [0.05, 0.1, 0.2]
    stability_data = {}
    
    # We add average stability scores to the df_results
    avg_stabilities = []
    
    for algo_name, algo_func in algorithms.items():
        print(f"Testing robustness for {algo_name}...")
        stability_res = evaluate_robustness(G, algo_func, noise_levels=noise_levels)
        stability_data[algo_name] = stability_res
        
        # Calculate mean NMI across noise levels
        mean_nmi = sum(r['nmi'] for r in stability_res) / len(stability_res)
        avg_stabilities.append(mean_nmi)
        
    df_results['avg_stability_nmi'] = avg_stabilities
    plot_stability_trends(stability_data)
    
    print("\n[5] Calculating Cross-Algorithm Agreement")
    node_list = list(G.nodes())
    pairs = [
        ('Louvain', 'Label-Propagation'),
        ('Louvain', 'Girvan-Newman'),
        ('Label-Propagation', 'Girvan-Newman')
    ]
    agreement_results = []
    
    for a1, a2 in pairs:
        c1 = partitions[a1]
        c2 = partitions[a2]
        nmi = compute_nmi(c1, c2, node_list)
        ari = compute_ari(c1, c2, node_list)
        agreement_results.append({'pair': f"{a1} vs {a2}", 'nmi': nmi, 'ari': ari})
        print(f"Agreement {a1} - {a2}: NMI={nmi:.4f}, ARI={ari:.4f}")
        
    print("\n[6] Running Multi-Resolution Study (Louvain only)")
    res_results = run_multi_resolution_analysis(G, resolutions=[0.5, 0.8, 1.0, 1.2, 1.5, 2.0])
    plot_multi_resolution_trends(res_results)
    
    print("\n[7] Role / Bridge Node Analysis")
    role_stats = analyze_roles(G, top_k=5)
    
    print("\n[8] Running SIR Diffusion Simulation")
    # Simulate based on Louvain clusters as the underlying community structure
    sir_history = simulate_sir(G, partitions['Louvain'], beta=0.1, gamma=0.05, max_steps=50, initial_infected=2)
    plot_diffusion_curve(sir_history)
    intra = sum(h['intra_spreads'] for h in sir_history)
    inter = sum(h['inter_spreads'] for h in sir_history)
    print(f"Total Diffusion Spreads - Intra-community: {intra}, Inter-community (bridges): {inter}")
    
    print("\n[9] Saving All Numerical Results")
    results_path = os.path.join(RESULTS_DIR, 'results.csv')
    save_dataframe(df_results, results_path)
    
    agreement_df = pd.DataFrame(agreement_results)
    save_dataframe(agreement_df, os.path.join(RESULTS_DIR, 'agreement_results.csv'))

    print("\nPipeline execution complete! Check 'results/' for CSVs and plots.")

    from src.ml.features import extract_features
    from src.ml.dataset import generate_labels, build_dataset
    from src.ml.train import train_pipeline
    
    print("\n[10] Running ML + SNA Hybrid Model")
    
    features = extract_features(G, communities)
    labels = generate_labels(G)
    
    df_ml = build_dataset(features, labels)
    
    model = train_pipeline(df_ml)
