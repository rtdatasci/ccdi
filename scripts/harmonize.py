import pandas as pd
import os
import json
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def load_model(model_path):
    with open(model_path, 'r') as f:
        return json.load(f)['definitions']

def harmonize_clinical(df, model):
    logging.info("Harmonizing Clinical data...")
    # Map sex to controlled vocabulary
    sex_map = {
        'male': 'Male',
        'm': 'Male',
        'female': 'Female',
        'f': 'Female',
        'unknown': 'Unknown',
        'u': 'Unknown'
    }
    if 'sex' in df.columns:
        df['sex'] = df['sex'].str.strip().str.lower().map(sex_map).fillna('Unknown')
    
    # Fill missing ages with a placeholder or flag
    if 'age_at_diagnosis' in df.columns:
        df['age_at_diagnosis'] = pd.to_numeric(df['age_at_diagnosis'], errors='coerce')
        
    return df

def harmonize_data(processed_dir, output_dir, model_path):
    model = load_model(model_path)
    
    # Clinical
    clinical_path = os.path.join(processed_dir, "clinical.csv")
    if os.path.exists(clinical_path):
        df_clinical = pd.read_csv(clinical_path)
        df_clinical = harmonize_clinical(df_clinical, model['clinical'])
        df_clinical.to_csv(os.path.join(output_dir, "clinical_harmonized.csv"), index=False)
        logging.info("Saved harmonized clinical data.")

    # Biospecimen and Assay (mostly pass-through for this demo, 
    # but could include mapping specimen_type here)
    for name in ["biospecimen", "assay"]:
        path = os.path.join(processed_dir, f"{name}.csv")
        if os.path.exists(path):
            df = pd.read_csv(path)
            # Example: Ensure specimen_type is Title Case
            if 'specimen_type' in df.columns:
                df['specimen_type'] = df['specimen_type'].str.title()
            df.to_csv(os.path.join(output_dir, f"{name}_harmonized.csv"), index=False)
            logging.info(f"Saved harmonized {name} data.")

if __name__ == "__main__":
    harmonize_data("data/processed", "output", "model/ccdi_model.json")
