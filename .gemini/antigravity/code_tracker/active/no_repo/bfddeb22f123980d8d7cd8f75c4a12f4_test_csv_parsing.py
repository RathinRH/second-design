Âimport csv
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "..", "data", "mix_labels.csv")

print(f"Reading {CSV_PATH}")

lung_normal = 0
lung_abnormal = 0
mix_normal = 0
mix_abnormal = 0

try:
    with open(CSV_PATH, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Lung Logic
            lung_type = row["Lung Sound Type"].strip()
            if lung_type.lower() == "normal":
                lung_normal += 1
            else:
                lung_abnormal += 1
            
            # Mix Logic
            heart_type = row["Heart Sound Type"].strip()
            if lung_type.lower() == "normal" and heart_type.lower() == "normal":
                mix_normal += 1
            else:
                mix_abnormal += 1

    print("âœ… CSV Logic Verification:")
    print(f"Lung: Normal={lung_normal}, Abnormal={lung_abnormal}")
    print(f"Mix: Normal={mix_normal}, Abnormal={mix_abnormal}")

except Exception as e:
    print(f"Error: {e}")
Â*cascade082]file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/test_csv_parsing.py