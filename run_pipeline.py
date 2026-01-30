import subprocess
import logging
import os

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def run_step(script_name):
    logging.info(f"--- Running {script_name} ---")
    result = subprocess.run(["python", script_name], capture_output=True, text=True)
    if result.returncode == 0:
        logging.info(f"Success: {script_name}")
        print(result.stdout)
    else:
        logging.error(f"Error in {script_name}:")
        print(result.stderr)
        return False
    return True

def main():
    steps = [
        "scripts/ingest.py",
        "scripts/harmonize.py",
        "scripts/qc.py"
    ]
    
    for step in steps:
        if not run_step(step):
            logging.error("Pipeline failed.")
            break
    else:
        logging.info("Pipeline completed successfully.")

if __name__ == "__main__":
    main()
