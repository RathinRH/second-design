éimport os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

HEART_MIX_DIR = os.path.join(BASE_DIR, "..", "data", "mix", "heart")
LUNG_MIX_DIR  = os.path.join(BASE_DIR, "..", "data", "mix", "lung")

print("Heart mix path:", HEART_MIX_DIR)
print("Exists:", os.path.exists(HEART_MIX_DIR))
print("Files:", os.listdir(HEART_MIX_DIR)[:10])

print("\nLung mix path:", LUNG_MIX_DIR)
print("Exists:", os.path.exists(LUNG_MIX_DIR))
print("Files:", os.listdir(LUNG_MIX_DIR)[:10])
é2[file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/test_mix_paths.py