import numpy as np
import pandas as pd

import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))

from imc2if.plots import plot_roi_for_slide

def process_imc_data(RAW_DATA_DIR, PROCESSED_DATA_DIR, INTERIM_DATA_DIR):
    slides = pd.read_csv(RAW_DATA_DIR / "slides.csv")
    for index, row in slides.iterrows():
        slide_id = str(row['slide_id'])
        print(f"Creating roi plot for : {slide_id}")
        # Adjust this to match the column name in your CSV
        plot_roi_for_slide(slide_id, save=True)