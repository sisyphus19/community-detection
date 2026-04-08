import os

# Project root based on config.py location
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Paths
DATA_DIR = os.path.join(PROJECT_ROOT, 'data')
RAW_DATA_DIR = os.path.join(DATA_DIR, 'raw')
PROCESSED_DATA_DIR = os.path.join(DATA_DIR, 'processed')

RESULTS_DIR = os.path.join(PROJECT_ROOT, 'results')
PLOTS_DIR = os.path.join(RESULTS_DIR, 'plots')

# Create necessary directories
for path in [RAW_DATA_DIR, PROCESSED_DATA_DIR, RESULTS_DIR, PLOTS_DIR]:
    os.makedirs(path, exist_ok=True)

# Graph parameters
RANDOM_SEED = 42

# Fallback Edge List Path if no Kaggle data is placed
DEFAULT_EDGE_LIST = os.path.join(RAW_DATA_DIR, 'edges.txt')
