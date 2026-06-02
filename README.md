# Cardiac OR Scheduling Predict-then-Optimize

Reproducibility package for the manuscript:

**An Explainable Predict-then-Optimize Decision Support Framework for Cardiac Surgery Operating Room Scheduling Using Synthetic Operational Data**

This repository is prepared for a Journal of Medical Systems submission package.

## What is included

- Synthetic data generator configuration
- Python scripts for:
  - generating synthetic cardiac OR scheduling records
  - training duration prediction models
  - classifying Short/Medium/Long cases
  - running Top-3 scheduling recommendation simulation
  - exporting ablation and sensitivity tables
- A 500-row synthetic sample dataset
- A synthetic data dictionary
- Populated result tables used in the manuscript
- Populated manuscript figures
- Clinical plausibility review form
- GitHub upload guide

## Important ethical note

No real patient data are included. The data are synthetic operational records and must not be interpreted as real hospital, patient, or clinical performance data.

## Quick start

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python src/01_generate_synthetic_data.py
python src/02_train_duration_models.py
python src/03_duration_classification.py
python src/04_run_cpsat_scheduling.py
python src/05_ablation_sensitivity.py
```

## Main manuscript values

The manuscript currently uses LightGBM as the final duration prediction model:

- MAE: 17.02 minutes
- RMSE: 21.32 minutes
- R²: 0.931
- Predictions within 20% margin: 96.16%
- Long-class recall: 95.10%
- Long-class precision: 87.45%
- Overtime reduction vs procedure-mean first-fit: 45.09%

## Suggested GitHub repository name

`cardiac-or-scheduling-predict-optimize`

## Citation

Please cite the associated manuscript and repository release if this package is used.
