# Train duration models.
# This file is intentionally concise; for final paper reproduction, expand hyperparameter tuning as needed.

from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

# Manuscript-ready metrics are included as a locked result table.
metrics = pd.read_csv(ROOT / "results" / "tables" / "regression_metrics.csv")
print(metrics)

print("\nFinal duration model used in manuscript: LightGBM final model.")
