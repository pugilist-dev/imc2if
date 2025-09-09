from pathlib import Path
import sys

from loguru import logger

sys.path.append(str(Path(__file__).resolve().parents[1]))
from imc2if.config import (
    RAW_DATA_DIR, PROCESSED_DATA_DIR, INTERIM_DATA_DIR, PROJ_ROOT
)
from imc2if.dataset import (
    process_imc_data
)

def main(
    raw_data_dir: Path = RAW_DATA_DIR,
    processed_data_dir: Path = PROCESSED_DATA_DIR,
    interim_data_dir: Path = INTERIM_DATA_DIR,
):
    process_imc_data(raw_data_dir, processed_data_dir, interim_data_dir)


if __name__ == "__main__":
    main()