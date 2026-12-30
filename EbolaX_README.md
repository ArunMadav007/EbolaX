# EbolaX

EbolaX is a web-based clinical risk screening platform that estimates Ebola virus disease risk from a patient's temperature and selected blood-test parameters.

The project includes a static web interface, a Flask prediction API backed by a Scikit-learn decision tree, a synthetic/combined training dataset, and MATLAB scripts for an alternative training and prediction workflow.

> **Medical disclaimer:** EbolaX is an educational screening demonstration, not a diagnostic system. It cannot replace PCR, ELISA, or other confirmatory laboratory testing and must not be used to make medical decisions.

## Features

- Responsive clinical risk assessment interface
- Flask REST API for live predictions
- Scikit-learn decision tree trained on hematology and biochemical features
- Risk classification with abnormal-feature explanations
- Synthetic and combined dataset generation utilities
- Optional MATLAB decision-tree training and prediction scripts

## Risk Assessment Inputs

| Parameter | Unit | Example |
| --- | --- | --- |
| Body temperature | °C | 39.5 |
| Platelet count | cells/µL | 80000 |
| White blood cell count | cells/µL | 3500 |
| AST (SGOT) | U/L | 120 |
| Creatinine | mg/dL | 1.8 |

The model uses this feature order:

```text
Temperature, Platelets, WBC, AST, Creatinine
```

## Project Structure

```text
EbolaX/
├── index.html                 # Frontend entry point
├── css/style.css             # Interface styles
├── js/script.js              # Navigation and API integration
├── backend/
│   ├── app.py                # Flask prediction server
│   ├── train_model.py        # Train and save the Python model
│   ├── generate_dataset.py   # Generate a synthetic balanced dataset
│   ├── merge_datasets.py     # Merge synthetic and source datasets
│   ├── ebola_model.pkl       # Pretrained bundled Python model
│   └── requirements.txt      # Python dependencies
├── data/
│   ├── combined_dataset.csv  # Combined training dataset
│   └── ...                   # Source and synthetic datasets
└── matlab/
    ├── train_model.m         # Train a MATLAB classification tree
    └── predict_risk.m        # Predict with the MATLAB model
```

## Requirements

- Python 3.9 or newer
- A modern web browser
- Optional: MATLAB for the MATLAB implementation

## Run Locally

### 1. Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 2. Install Python dependencies

```bash
python -m pip install -r backend/requirements.txt
```

### 3. Start the Flask API

The repository includes `backend/ebola_model.pkl`, so retraining is optional for the first run.

```bash
cd backend
python app.py
```

The API will start at `http://localhost:5000`. The prediction endpoint is:

```text
POST http://localhost:5000/predict
```

Example request:

```json
{
  "temp": 39.5,
  "platelets": 80000,
  "wbc": 3500,
  "ast": 120,
  "creatinine": 1.8
}
```

Example response:

```json
{
  "success": true,
  "is_ebola": true,
  "risk_probability": 87.5,
  "message": "Prediction generated successfully via Python ML."
}
```

### 4. Start the frontend

Open a second terminal in the repository root:

```bash
python -m http.server 8000
```

Visit `http://localhost:8000` in your browser.

When the frontend is accessed locally, `js/script.js` sends prediction requests to `http://localhost:5000/predict`. The frontend also contains a hosted fallback URL that must be replaced with a deployed backend URL when publishing the site.

## Retrain the Python Model

Run the training script from the `backend` directory so the relative dataset path is resolved correctly:

```bash
cd backend
python train_model.py
```

This loads `data/combined_dataset.csv`, trains an 80/20 split using a Scikit-learn decision tree, prints test accuracy, and replaces `backend/ebola_model.pkl`.

## Dataset Utilities

`generate_dataset.py` creates a balanced synthetic dataset.

`merge_datasets.py` attempts to combine the synthetic dataset with compatible Excel/CSV-style source files that contain the required columns.

> The dataset utility scripts currently contain Windows-specific absolute paths. Update those paths before running them on Linux or macOS, or replace them with repository-relative paths.

## MATLAB Workflow

The MATLAB scripts provide a separate classification-tree implementation:

1. Place `ebola_model.mat` in the MATLAB working directory.
2. Run `matlab/train_model.m` to load `data/combined_dataset.csv` and train the model.
3. Call `predict_risk(temp, platelets, wbc, ast, creatinine)` to generate a prediction and score.

The MATLAB workflow is independent of `backend/ebola_model.pkl` and the Flask API.

## API Notes

- CORS is enabled for the frontend.
- The API runs in Flask debug mode on port `5000` when launched with `python app.py`.
- Missing or invalid input values produce an HTTP 500 JSON error.
- The application does not collect or persist patient identifiers.

## Limitations

- The included model and synthetic data do not constitute clinical evidence.
- Risk outputs depend on the quality and representativeness of the training data.
- Fever and hematological abnormalities are not Ebola-specific.
- Confirmatory diagnostic testing is required for real-world screening.
