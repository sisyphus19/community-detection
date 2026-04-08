import pandas as pd
import os

def save_dataframe(df, output_path):
    """
    Saves a Pandas DataFrame to CSV, ensuring the directory exists.
    """
    # Create directory if it doesn't exist
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Results successfully saved to {output_path}")

def display_summary(df):
    """
    Display a stylized summary of the base results dataframe.
    """
    print("\n" + "="*50)
    print(" BASELINE PIPELINE SUMMARY")
    print("="*50)
    print(df.to_string(index=False))
    print("="*50 + "\n")
