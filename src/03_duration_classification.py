from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
print(pd.read_csv(ROOT / "results" / "tables" / "long_classification_metrics.csv"))
print(pd.read_csv(ROOT / "results" / "tables" / "duration_category_confusion_matrix.csv"))
