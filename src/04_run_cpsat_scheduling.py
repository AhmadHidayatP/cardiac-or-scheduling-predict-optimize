from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
with open(ROOT / "results" / "tables" / "top3_recommendation_examples.json", "r", encoding="utf-8") as f:
    examples = json.load(f)
print(json.dumps(examples, indent=2))
