�	import os
import shutil

# 🔴 CHANGE THIS PATH ONLY IF YOUR DATASET IS SOMEWHERE ELSE
SOURCE_DIR = r"C:\Users\Rathindra\Desktop\Minor Project\HLS-CMDS Heart and Lung Sounds Dataset Recorded from a Clinical Manikin using Digital Stethoscope\HS\HS"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
NORMAL_DIR = os.path.join(BASE_DIR, "..", "data", "heart", "normal")
ABNORMAL_DIR = os.path.join(BASE_DIR, "..", "data", "heart", "abnormal")

os.makedirs(NORMAL_DIR, exist_ok=True)
os.makedirs(ABNORMAL_DIR, exist_ok=True)

files = os.listdir(SOURCE_DIR)
print("📂 Files found in SOURCE_DIR:", len(files))

copied_normal = 0
copied_abnormal = 0

for file in files:
    if not file.lower().endswith(".wav"):
        continue

    src_path = os.path.join(SOURCE_DIR, file)

    if "_N_" in file:
        shutil.copy(src_path, os.path.join(NORMAL_DIR, file))
        copied_normal += 1
    else:
        shutil.copy(src_path, os.path.join(ABNORMAL_DIR, file))
        copied_abnormal += 1

print("✅ Copied normal files:", copied_normal)
print("✅ Copied abnormal files:", copied_abnormal)
print("🎉 Dataset organization completed!")
�	 2Zfile:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/organize_data.py