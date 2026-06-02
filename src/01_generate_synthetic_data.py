# Generate synthetic cardiac OR records.
# Run: python src/01_generate_synthetic_data.py
# Output: data/synthetic_cardiac_or_records.csv

from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
rng = np.random.default_rng(20260602)

# This compact script mirrors the full generator specification in configs/synthetic_generator_params.yaml.
# It intentionally contains no patient-level variables.
n = 50000
procedures = np.array(["isolated_CABG","valve_surgery","CABG_valve","aortic_root_arch","LVAD_VAD","transplant"])
probs = np.array([.30,.22,.18,.14,.10,.06])
base_map = {"isolated_CABG":205,"valve_surgery":220,"CABG_valve":290,"aortic_root_arch":340,"LVAD_VAD":370,"transplant":420}

rows = []
for i in range(n):
    p = rng.choice(procedures, p=probs)
    base = base_map[p]
    comp = 1 + rng.beta(2.1,2.6)*4
    speed = float(np.clip(rng.normal(1,.075),.85,1.20))
    fam = float(np.clip(rng.normal(.68,.18),.10,.98))
    equip = int(rng.random() < {"isolated_CABG":.15,"valve_surgery":.35,"CABG_valve":.55,"aortic_root_arch":.65,"LVAD_VAD":.85,"transplant":.90}[p])
    start = float(rng.choice([7.5,8.0,9.0,10.5,12.0,13.0]))
    emer = int(rng.poisson(.35))
    icu = rng.choice(["low","moderate","high"], p=[.2,.55,.25])
    noise = rng.normal(0,14) + (rng.lognormal(0,.16)-1)*22
    dur = base*(.72+.115*comp)*speed - 18*fam + 28*equip + 5.5*max(0,start-8) + 10*emer + (12 if icu=="low" else 0) + noise
    rows.append([f"SYN-{i+1:05d}", p, base, round(comp,3), f"surgeon_{rng.integers(1,19)}", round(speed,3), f"team_{rng.integers(1,13)}", round(fam,3), equip, start, emer, icu, round(max(60,dur),1)])

df = pd.DataFrame(rows, columns=["case_id","procedure","standard_duration","complexity_index","surgeon_profile","surgeon_speed_factor","anesthesia_team","team_familiarity","special_equipment","scheduled_start_hour","emergency_pressure","icu_state","actual_duration_min"])
df.to_csv(ROOT / "data" / "synthetic_cardiac_or_records.csv", index=False)
print(df.head())
print("Wrote", len(df), "synthetic records.")
