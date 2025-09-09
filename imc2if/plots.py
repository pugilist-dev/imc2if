import matplotlib.pyplot as plt
import pandas as pd

import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))

from imc2if.config import (PROJ_ROOT)

def plot_roi_for_slide(slide_id, imc_if_scale_factor = 0.591, save=False):
    try:
        slide_acq_meta = pd.read_csv(f"/mnt/IMC/IMC/{slide_id}/IMC_analysis/cpout/acquisition_metadata.csv")

        start_x =  slide_acq_meta["ROIStartXPosUm"]*imc_if_scale_factor
        end_x = slide_acq_meta["ROIEndXPosUm"]*1000*imc_if_scale_factor
        start_y = slide_acq_meta["ROIStartYPosUm"]*imc_if_scale_factor
        end_y = slide_acq_meta["ROIEndYPosUm"]*1000*imc_if_scale_factor    
        # Plot the ROIs
        plt.figure(figsize=(10, 10))
        for i in range(len(start_x)):
            # Plot the ROI as a rectangle
            plt.plot([start_x[i], end_x[i]], [start_y[i], start_y[i]], 'b-')  # Top edge
            plt.plot([start_x[i], end_x[i]], [end_y[i], end_y[i]], 'b-')      # Bottom edge
            plt.plot([start_x[i], start_x[i]], [start_y[i], end_y[i]], 'b-')  # Left edge
            plt.plot([end_x[i], end_x[i]], [start_y[i], end_y[i]], 'b-')      # Right edge

        # Highlight the ROIs
        for i in range(len(start_x)):
            plt.fill_between([start_x[i], end_x[i]], start_y[i], end_y[i], color='red', alpha=0.3)

        # Set plot labels and title
        plt.xlabel('IMC X Position (in um)')
        plt.ylabel('IMC Y Position (in um)')
        plt.title(f'Region of Interests (ROIs) for {slide_id}')
        plt.grid(True)
        if save:
            plt.savefig(f"{PROJ_ROOT}/reports/figures/rois/{slide_id}.png")
        else:
            plt.show()
    except:
        print("No ROIs found")
        pass