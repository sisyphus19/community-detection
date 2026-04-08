import matplotlib.pyplot as plt
import pandas as pd
import os
from src.config import PLOTS_DIR

def plot_modularity_comparison(df):
    """
    Plot modularity vs algorithm.
    df: Pandas DataFrame containing 'algorithm' and 'modularity'
    """
    plt.figure(figsize=(8, 5))
    plt.bar(df['algorithm'], df['modularity'], color=['#3498db', '#e74c3c', '#2ecc71'])
    plt.title("Modularity Comparison by Algorithm")
    plt.ylabel("Modularity")
    plt.xlabel("Algorithm")
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, 'modularity_comparison.png'))
    plt.close()

def plot_runtime_comparison(df):
    """
    Plot runtime vs algorithm.
    """
    plt.figure(figsize=(8, 5))
    plt.bar(df['algorithm'], df['runtime'], color=['#3498db', '#e74c3c', '#2ecc71'])
    plt.title("Runtime Comparison by Algorithm")
    plt.ylabel("Runtime (seconds)")
    plt.xlabel("Algorithm")
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, 'runtime_comparison.png'))
    plt.close()

def plot_stability_trends(stability_data):
    """
    Plot stability (NMI) vs noise level for all algorithms.
    stability_data: dict of form { 'algorithm_name': [{'noise_level': n, 'nmi': x, 'ari': y}, ...] }
    """
    plt.figure(figsize=(8, 5))
    
    for algo, results in stability_data.items():
        noise = [r['noise_level'] for r in results]
        nmi = [r['nmi'] for r in results]
        plt.plot(noise, nmi, marker='o', label=algo)
        
    plt.title("Stability (NMI) vs Noise Level")
    plt.ylabel("NMI")
    plt.xlabel("Noise Level (fraction of edges changed)")
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, 'stability_trends.png'))
    plt.close()

def plot_multi_resolution_trends(res_results):
    """
    Plot modularity and number of communities vs resolution.
    res_results: list of dicts [{'resolution': r, 'num_communities': n, 'modularity': m}]
    """
    res = [r['resolution'] for r in res_results]
    mod = [r['modularity'] for r in res_results]
    num = [r['num_communities'] for r in res_results]
    
    fig, ax1 = plt.subplots(figsize=(8, 5))
    
    color = 'tab:blue'
    ax1.set_xlabel(r'Resolution ($\gamma$)')
    ax1.set_ylabel('Modularity', color=color)
    ax1.plot(res, mod, marker='o', color=color, label='Modularity')
    ax1.tick_params(axis='y', labelcolor=color)
    
    ax2 = ax1.twinx()
    color = 'tab:red'
    ax2.set_ylabel('Number of Communities', color=color)
    ax2.plot(res, num, marker='s', color=color, label='Num Communities')
    ax2.tick_params(axis='y', labelcolor=color)
    
    plt.title("Multi-Resolution Analysis (Louvain)")
    fig.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, 'multi_resolution_trends.png'))
    plt.close()

def plot_diffusion_curve(sir_history):
    """
    Plot SIR curve from history.
    sir_history: list of dicts from SIR simulation
    """
    steps = [h['step'] for h in sir_history]
    S = [h['S'] for h in sir_history]
    I = [h['I'] for h in sir_history]
    R = [h['R'] for h in sir_history]
    
    plt.figure(figsize=(8, 5))
    plt.plot(steps, S, label='Susceptible', color='blue')
    plt.plot(steps, I, label='Infected', color='red')
    plt.plot(steps, R, label='Recovered', color='green')
    
    plt.title("SIR Diffusion Model")
    plt.ylabel("Number of Nodes")
    plt.xlabel("Time Step")
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, 'sir_diffusion.png'))
    plt.close()
