# Comparison of Community Detection Algorithms

This repository provides a comprehensive and modular implementation for comparing multiple community detection algorithms on network graphs. It includes baseline evaluations as well as advanced novelty features such as robustness analysis, diffusion simulation over the detected community structure, and cross-algorithm agreement profiling.

It is designed as a production-quality analytical pipeline suitable for academic submissions in Social Network Analysis.

## Project Structure

```
community-detection-comparison/
├── data/                    # Dataset storage (raw edge lists and processed items)
├── src/
│   ├── algorithms/          # Implementations (Louvain, Girvan-Newman, Label-Propagation)
│   ├── analysis/            # Novelty: Robustness, multi-resolution sweeps, and bridge node ID
│   ├── data/                # Loaders and Preprocessing logic
│   ├── diffusion/           # SIR epidemic routing simulated over communities
│   ├── evaluation/          # Modularity and agreement scorers (NMI / ARI) 
│   ├── utils/               # Helpers
│   ├── visualization/       # Graphing logic via Matplotlib
│   └── config.py            # Global variables and constants
├── experiments/
│   └── run_experiments.py   # Main pipeline sequence controller
├── results/                 # Auto-generated CSV datasets and plots
├── main.py                  # Entry Point
└── requirements.txt         # Dependencies
```

## Setup Instructions

1. Ensure you have Python 3.8+ installed.
2. We highly recommend using a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## How to Run

You can run the full end-to-end experimental pipeline by simply invoking:

```bash
python main.py
```

By default, the loader will look for `data/raw/edges.txt`. If the dataset does not exist, it will automatically fall back to Zachary's Karate Club dataset. 

If employing a custom dataset such as `ego-Facebook` or Kaggle datasets, ensure that the `.txt` edge lists are placed into `data/raw/` in a format parsed seamlessly by `networkx`.

## Explanation of Novelty Features

1. **Robustness Analysis (`src/analysis/robustness.py`)** 
   * Simulates graph perturbation by introducing noisy randomized edge additions and deletions at varying intensities (e.g., 5%, 10%, 20%). Validates the stability of algorithms based on the NMI/ARI index.
   
2. **Diffusion Study (`src/diffusion/sir.py`)**
   * Employs the SIR (Susceptible-Infected-Recovered) epidemiological model to simulate the spread of an infection over the network. Logs track whether infections predominantly spread via single communities (Intra-Spread) or penetrate other domains via bridge nodes (Inter-Spread).

3. **Multi-Resolution Sweeping (`src/analysis/multi_resolution.py`)**
   * Generates a profile for the Louvain heuristic evaluating modularity variations by tuning the hyperparameter `gamma`. Output highlights the fractal splitting of communities.

4. **Role & Bridge Node Analysis (`src/analysis/roles.py`)**
   * Uses Betweenness Centrality metrics to ascertain bridge nodes spanning isolated local clusters. Hub discovery relies upon explicit high Degree Centrality configurations.

5. **Cross-Algorithm Agreement (`src/evaluation/agreement.py`)**
   * Not all structural algorithms share consensus. Uses NMI (Normalized Mutual Information) & ARI (Adjusted Rand Index) scores across pairwise groupings of (Louvain vs Label Propagation vs Girvan-Newman) determining how similar isolated heuristics perform against each other.

## Expected / Example Outputs

The program logs continuous structural calculations to standard-output before depositing metrics.

1. **results.csv**
   * A table specifying `algorithm, modularity, runtime, num_communities, avg_stability_nmi`.
2. **agreement_results.csv**
   * NMI and ARI scores reflecting cross-algorithm structural similarities.
3. **Plots (`results/plots/`)**
   * `modularity_comparison.png`
   * `runtime_comparison.png`
   * `stability_trends.png`
   * `multi_resolution_trends.png`
   * `sir_diffusion.png`
