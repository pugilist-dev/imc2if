import os
import sys
import platform
from pathlib import Path
import pytest
from loguru import logger

# Ensure the config module is imported correctly
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from imc2if import config

def test_proj_root():
    expected_proj_root = Path(__file__).resolve().parents[1]
    assert config.PROJ_ROOT == expected_proj_root, f"PROJ_ROOT path is incorrect: {config.PROJ_ROOT} != {expected_proj_root}"

def test_data_dir():
    assert config.DATA_DIR.exists(), "DATA_DIR does not exist"
    assert config.DATA_DIR.is_dir(), "DATA_DIR is not a directory"

def test_raw_data_dir():
    assert config.RAW_DATA_DIR.exists(), "RAW_DATA_DIR does not exist"
    assert config.RAW_DATA_DIR.is_dir(), "RAW_DATA_DIR is not a directory"

def test_processed_data_dir():
    assert config.PROCESSED_DATA_DIR.exists(), "PROCESSED_DATA_DIR does not exist"
    assert config.PROCESSED_DATA_DIR.is_dir(), "PROCESSED_DATA_DIR is not a directory"

def test_models_dir():
    assert config.MODELS_DIR.exists(), "MODELS_DIR does not exist"
    assert config.MODELS_DIR.is_dir(), "MODELS_DIR is not a directory"


if __name__ == "__main__":
    pytest.main()