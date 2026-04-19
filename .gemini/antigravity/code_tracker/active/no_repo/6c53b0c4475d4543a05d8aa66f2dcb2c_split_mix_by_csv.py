‚
import os
import shutil
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

CSV_PATH = os.path.join(BASE_DIR, "..", "data", "mix_labels.csv")
SOURCE_DIR = os.path.join(BASE_DIR, "..", "data", "mix", "all")

NORMAL_DIR = os.path.join(BASE_DIR, "..", "data", "mix", "normal")
ABNORMAL_DIR = os.path.join(BASE_DIR, "..", "data", "mix", "abnormal")

os.makedirs(NORMAL_DIR, exist_ok=True)
os.makedirs(ABNORMAL_DIR, exist_ok=True)

# Load CSV
df = pd.read_csv(CSV_PATH)

normal_count = 0
abnormal_count = 0

for _, row in df.iterrows():
    heart_type = str(row["Heart Sound Type"]).strip().lower()
    lung_type = str(row["Lung Sound Type"]).strip().lower()
    mix_id = str(row["Mixed Sound ID"]).strip()

    filename = f"{mix_id}.wav"
    src_path = os.path.join(SOURCE_DIR, filename)

    if not os.path.exists(src_path):
        print(f"‚ö†Ô∏è File not found: {filename}")
        continue

    # Rule: both must be normal
    if heart_type == "normal" and lung_type == "normal":
        shutil.move(src_path, os.path.join(NORMAL_DIR, filename))
        normal_count += 1
    else:
        shutil.move(src_path, os.path.join(ABNORMAL_DIR, filename))
        abnormal_count += 1

print("\n‚úÖ MIX FILE SPLITTING COMPLETED")
print("Normal MIX files:", normal_count)
print("Abnormal MIX files:", abnormal_count)
‚
2]file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/split_mix_by_csv.py