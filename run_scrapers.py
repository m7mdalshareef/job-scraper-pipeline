import subprocess
import sys
from pathlib import Path

RAW_DATA_DIR = Path("raw_data")

def run_script(script_name):
    result = subprocess.run(
        [sys.executable, script_name],
        check=True
    )


if __name__ == "__main__":
    RAW_DATA_DIR.mkdir(exist_ok=True)

    run_script("scraper_static.py")
    run_script("scraper_dynamic.py")

