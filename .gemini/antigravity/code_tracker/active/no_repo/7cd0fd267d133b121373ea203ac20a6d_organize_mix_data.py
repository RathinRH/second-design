Çimport os
import shutil

# Base paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MIX_DIR = os.path.join(BASE_DIR, "..", "data", "mix")

HEART_DIR = os.path.join(MIX_DIR, "heart")
LUNG_DIR = os.path.join(MIX_DIR, "lung")
MIXED_DIR = os.path.join(MIX_DIR, "mixed")

# Create folders if not exist
os.makedirs(HEART_DIR, exist_ok=True)
os.makedirs(LUNG_DIR, exist_ok=True)
os.makedirs(MIXED_DIR, exist_ok=True)

count_h = count_l = count_m = 0

for file in os.listdir(MIX_DIR):
    if not file.lower().endswith(".wav"):
        continue

    src = os.path.join(MIX_DIR, file)

    if file.startswith("H"):
        shutil.move(src, os.path.join(HEART_DIR, file))
        count_h += 1

    elif file.startswith("L"):
        shutil.move(src, os.path.join(LUNG_DIR, file))
        count_l += 1

    elif file.startswith("M"):
        shutil.move(src, os.path.join(MIXED_DIR, file))
        count_m += 1

print("âœ… Mix data organized successfully")
print("Heart-only files:", count_h)
print("Lung-only files:", count_l)
print("Mixed files:", count_m)
Ç2^file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/organize_mix_data.py