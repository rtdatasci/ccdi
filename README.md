# CCDI Data Curation Demo

This repository demonstrates a transparent, reproducible data curation workflow for childhood cancer data, inspired by the **Childhood Cancer Data Initiative (CCDI)**.

## Purpose
To demonstrate the ingestion, harmonization, and quality control of heterogeneous clinical, biospecimen, and assay metadata.

## Workflow
```ascii
[Raw CSVs] --> (Ingest) --> [Normalized CSVs] --> (Harmonize) --> [Harmonized CSVs] --> (QC) --> [Final Outputs & QC Report]
     |              |                 |                   |                |               |
  Mixed Case    Col Name Norm     Value Mapping       Permissible Values  Referential   Submission-Ready
  Messy Cols    Sanity Checks     Controlled Vocab    Missing Data Res.   Integrity     Audit Trail
```

## How to Run
1. Ensure you have `pandas` installed:
   ```bash
   pip install pandas
   ```
2. Run the full pipeline:
   ```bash
   python run_pipeline.py
   ```

## QC Philosophy
- **Automated QC**: Clear, logic-based checks for duplication, referential integrity, and controlled vocabulary.
- **Transparent Logging**: Every step produces logs and the final output includes a `qc_report.json` for audit.
- **Manual Review**: High-level summaries (like the QC report) are designed to be reviewed by data stewards to resolve "FAIL" flags.

## Data Model
Defined in `model/ccdi_model.json`. 
- **Clinical**: subject_id, diagnosis, age, sex
- **Biospecimen**: specimen_id, subject_id, specimen_type
- **Assay**: assay_id, specimen_id, assay_type

## Example Output
After running the pipeline, check the `output/` directory for harmonized CSVs and the QC report.
