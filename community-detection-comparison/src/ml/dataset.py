import random
import pandas as pd
from src.diffusion.sir import sir_simulation

def generate_labels(G, runs=5, seed=42):

    random.seed(seed)
    labels = {}

    for node in G.nodes():
        total_spread = 0

        for _ in range(runs):
            infected_nodes = sir_simulation(G, start_node=node)

            # safety check
            if infected_nodes is None:
                continue

            total_spread += len(infected_nodes)

        labels[node] = total_spread / runs if runs > 0 else 0

    return labels


def build_dataset(features, labels):

    data = []
    nodes = []

    for node in features:
        if node not in labels:
            continue  # skip mismatch

        row = features[node] + [labels[node]]
        data.append(row)
        nodes.append(node)


    num_features = len(features[next(iter(features))])

    base_columns = [
        "degree",
        "betweenness",
        "clustering",
        "community_id",
        "community_size",
        "pagerank"
    ]

    columns = base_columns[:num_features] + ["spread"]

    df = pd.DataFrame(data, columns=columns)
    df["node"] = nodes

    cols = ["node"] + columns
    df = df[cols]

    return df