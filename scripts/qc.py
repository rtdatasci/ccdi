import pandas as pd
import os
import json
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def run_qc(output_dir, model_path):
    model = json.load(open(model_path, 'r'))['definitions']
    qc_results = []

    # Load harmonized files
    clinical = pd.read_csv(os.path.join(output_dir, "clinical_harmonized.csv"))
    biospecimen = pd.read_csv(os.path.join(output_dir, "biospecimen_harmonized.csv"))
    assay = pd.read_csv(os.path.join(output_dir, "assay_harmonized.csv"))

    # 1. Duplication Check
    if clinical['subject_id'].duplicated().any():
        dupes = clinical[clinical['subject_id'].duplicated()]['subject_id'].tolist()
        qc_results.append({"check": "Clinical Duplication", "status": "FAIL", "message": f"Duplicate subject_ids found: {dupes}"})
    else:
        qc_results.append({"check": "Clinical Duplication", "status": "PASS"})

    # 2. Completeness Check (Required fields)
    for entity, df in [("clinical", clinical), ("biospecimen", biospecimen), ("assay", assay)]:
        required = model[entity]['required_fields']
        missing = [col for col in required if col not in df.columns or df[col].isnull().any()]
        if missing:
            qc_results.append({"check": f"{entity.capitalize()} Completeness", "status": "FAIL", "message": f"Missing required values in: {missing}"})
        else:
            qc_results.append({"check": f"{entity.capitalize()} Completeness", "status": "PASS"})

    # 3. Permissible Value Check
    valid_sex = model['clinical']['sex']
    invalid_sex = clinical[~clinical['sex'].isin(valid_sex)]['sex'].unique().tolist()
    if invalid_sex:
        qc_results.append({"check": "Clinical Sex Permissible Values", "status": "FAIL", "message": f"Invalid sex values found: {invalid_sex}"})
    else:
        qc_results.append({"check": "Clinical Sex Permissible Values", "status": "PASS"})

    # 4. Referential Integrity (Foreign Keys)
    # Check if all subjects in Biospecimen exist in Clinical
    missing_subjects = biospecimen[~biospecimen['subject_id'].isin(clinical['subject_id'])]['subject_id'].unique().tolist()
    if missing_subjects:
        qc_results.append({"check": "Biospecimen-Clinical Link", "status": "FAIL", "message": f"Specimens found for unknown subjects: {missing_subjects}"})
    else:
        qc_results.append({"check": "Biospecimen-Clinical Link", "status": "PASS"})

    # Check if all specimens in Assay exist in Biospecimen
    missing_specimens = assay[~assay['specimen_id'].isin(biospecimen['specimen_id'])]['specimen_id'].unique().tolist()
    if missing_specimens:
        qc_results.append({"check": "Assay-Biospecimen Link", "status": "FAIL", "message": f"Assays found for unknown specimens: {missing_specimens}"})
    else:
        qc_results.append({"check": "Assay-Biospecimen Link", "status": "PASS"})

    # Output QC Report
    with open(os.path.join(output_dir, "qc_report.json"), "w") as f:
        json.dump(qc_results, f, indent=2)
    
    logging.info("QC report generated in output/qc_report.json")
    return qc_results

if __name__ == "__main__":
    run_qc("output", "model/ccdi_model.json")
