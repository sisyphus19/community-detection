import os
from experiments.run_experiments import run_pipeline
from src.config import DEFAULT_EDGE_LIST

if __name__ == "__main__":
    print(" COMPARISON OF COMMUNITY DETECTION ALGORITHMS")

    edge_list = DEFAULT_EDGE_LIST
    
    try:
        run_pipeline(edge_list)
    except Exception as e:
        print(f"\n[ERROR] Pipeline failed with exception: {e}")
        raise
