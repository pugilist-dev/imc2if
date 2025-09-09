# IMC2IF: Imaging Mass Cytometry to Immunofluorescence Pipeline

A Python pipeline for processing Imaging Mass Cytometry (IMC) data and generating Region of Interest (ROI) visualizations for immunofluorescence analysis.

## Overview

This project provides tools to process IMC data and create visualizations of Regions of Interest (ROIs) for slide analysis. It includes functionality to:

- Process IMC data from raw to processed formats
- Generate ROI plots for individual slides
- Visualize spatial distribution of ROIs with scaling factors
- Manage data pipeline with configurable directory structures

## Features

- **Data Processing**: Automated processing of IMC data through configurable pipelines
- **ROI Visualization**: Generate detailed plots showing regions of interest on slides
- **Scalable Architecture**: Modular design with separate configuration, dataset, and plotting modules
- **Integration Ready**: Built to work with CSI Cancer research tools and workflows
- **Jupyter Notebook Support**: Includes exploratory notebooks for data analysis

## Installation

### Prerequisites

- Python 3.11+
- Poetry (for dependency management)
- Access to IMC data storage (mounted at `/mnt/IMC/`)

### Using Poetry (Recommended)

```bash
# Clone the repository
git clone <repository-url>
cd imc2if

# Install Poetry if not already installed
make install-poetry

# Install dependencies
make install

# For development dependencies
make install-dev
```

### Using pip

```bash
# Clone the repository
git clone <repository-url>
cd imc2if

# Create virtual environment
make create-venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Project Structure

```
imc2if/
├── data/
│   ├── raw/           # Raw data files (slides.csv)
│   ├── interim/       # Intermediate processing files
│   └── processed/     # Final processed data
├── imc2if/
│   ├── __init__.py
│   ├── config.py      # Configuration and directory setup
│   ├── dataset.py     # Data processing functions
│   ├── main.py        # Main entry point
│   └── plots.py       # ROI plotting functions
├── notebooks/         # Jupyter notebooks for exploration
├── models/           # Model storage
├── reports/
│   └── figures/
│       └── rois/     # Generated ROI plots
├── tests/            # Unit tests
├── pyproject.toml    # Poetry configuration
├── requirements.txt  # Pip requirements
└── Makefile         # Build automation
```

## Usage

### Basic Usage

Run the main pipeline to process all slides:

```bash
# Using Poetry
make run

# Or directly with Python
poetry run python imc2if/main.py
```

### Processing Individual Slides

```python
from imc2if.plots import plot_roi_for_slide

# Generate ROI plot for a specific slide
plot_roi_for_slide("0AB0008", save=True)
```

### Configuration

The pipeline uses configurable directory paths defined in `imc2if/config.py`:

- `RAW_DATA_DIR`: Location of raw data files
- `PROCESSED_DATA_DIR`: Output location for processed data
- `INTERIM_DATA_DIR`: Temporary processing files
- `MODELS_DIR`: Model storage location

### Data Format

The pipeline expects:

1. A `slides.csv` file in the raw data directory containing slide IDs
2. IMC acquisition metadata files located at `/mnt/IMC/IMC/{slide_id}/IMC_analysis/cpout/acquisition_metadata.csv`

## Dependencies

### Core Dependencies
- **Scientific Computing**: NumPy, SciPy, Pandas
- **Image Processing**: Pillow, OpenCV, scikit-image, tifffile
- **Machine Learning**: scikit-learn, PyTorch, Cellpose
- **Visualization**: Matplotlib
- **Data Processing**: H5py, NetworkX

### CSI Cancer Tools
- `csi_utils`: Utility functions for CSI Cancer research
- `csi_images`: Image processing tools
- `csi_analysis`: Analysis pipeline tools

## Development

### Running Tests

```bash
make test
```

### Linting

```bash
make lint
```

### Code Formatting

The project uses Black for code formatting and Flake8 for linting.

### Jupyter Notebooks

Explore the data using the provided notebooks:

- `1.0-rmn-explore-mcd.ipynb`: MCD data exploration
- `2.0-rmn-metadata-explore.ipynb`: Metadata analysis and visualization

## API Reference

### Main Functions

#### `process_imc_data(raw_data_dir, processed_data_dir, interim_data_dir)`
Processes IMC data from raw to processed format.

**Parameters:**
- `raw_data_dir` (Path): Directory containing raw data
- `processed_data_dir` (Path): Output directory for processed data
- `interim_data_dir` (Path): Directory for intermediate files

#### `plot_roi_for_slide(slide_id, imc_if_scale_factor=0.591, save=False)`
Generates ROI visualization for a specific slide.

**Parameters:**
- `slide_id` (str): Identifier for the slide
- `imc_if_scale_factor` (float): Scaling factor for coordinate conversion
- `save` (bool): Whether to save the plot to file

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run tests (`make test`)
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

## License

This project is part of the HDSCA Pipeline for cancer research. Please contact the maintainers for licensing information.

## Contact

**Author**: Rajiv Mandya Nagaraju  
**Email**: mandyana@usc.edu  
**Institution**: University of Southern California

## Acknowledgments

- CSI Cancer research group for the foundational tools and libraries
- Contributors to the open-source scientific Python ecosystem
- IMC data providers and collaborators

## Troubleshooting

### Common Issues

1. **Missing IMC data**: Ensure the IMC data is mounted at `/mnt/IMC/`
2. **Permission errors**: Check file permissions for data directories
3. **Memory issues**: Large datasets may require increased memory allocation
4. **Missing dependencies**: Run `make install` to ensure all dependencies are installed

### Support

For technical support or questions about the pipeline, please contact the maintainer or open an issue in the repository.
