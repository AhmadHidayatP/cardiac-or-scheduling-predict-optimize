from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
print("Ablation results")
print(pd.read_csv(ROOT / "results" / "tables" / "scheduling_ablation_results.csv"))
print("\nBuffer sensitivity")
print(pd.read_csv(ROOT / "results" / "tables" / "buffer_sensitivity_results.csv"))
