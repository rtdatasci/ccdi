import pandas as pd
import os
import glob
import logging

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def normalize_columns(df):
    """Normalize column names to lowercase and underscores."""
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_').str.replace('+', '_')
    return df

def ingest_data(input_dir, output_dir):
    """Read CSVs from input_dir, normalize, and save to output_dir."""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    for file_path in glob.glob(os.path.join(input_dir, "*.csv")):
        file_name = os.path.basename(file_path)
        logging.info(f"Ingesting {file_name}...")
        
        try:
            df = pd.read_csv(file_path)
            if df.empty:
                logging.warning(f"{file_name} is empty. Skipping.")
                continue
                
            df = normalize_columns(df)
            
            # Basic sanity check: ensure no completely empty columns
            df = df.dropna(how='all', axis=1)
            
            output_path = os.path.join(output_dir, file_name)
            df.to_csv(output_path, index=False)
            logging.info(f"Saved normalized {file_name} to {output_path}")
            
        except Exception as e:
            logging.error(f"Failed to ingest {file_name}: {e}")

if __name__ == "__main__":
    ingest_data("data/raw", "data/processed")
