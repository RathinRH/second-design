�import os
import pandas as pd
import numpy as np
import librosa
import soundfile as sf
from itertools import product

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "..", "data")
MIX_LABELS_PATH = os.path.join(DATA_DIR, "mix_labels.csv")
HEART_NORMAL_DIR = os.path.join(DATA_DIR, "heart", "normal")
LUNG_NORMAL_DIR = os.path.join(DATA_DIR, "lung", "normal")
MIX_OUTPUT_DIR = os.path.join(DATA_DIR, "mix", "mixed")

SAMPLE_RATE = 22050

def generate_data():
    print("🚀 Starting synthetic data generation...")

    # 1. Load existing CSV to find next ID
    if not os.path.exists(MIX_LABELS_PATH):
        print("❌ Error: mix_labels.csv not found.")
        return

    df = pd.read_csv(MIX_LABELS_PATH)
    
    # Get last M-ID
    last_id_str = df["Mixed Sound ID"].iloc[-1]
    last_id_num = int(last_id_str[1:]) # e.g. M0145 -> 145
    next_id_num = last_id_num + 1

    print(f"ℹ️ Last ID: {last_id_num}, Starting generation from: M{next_id_num:04d}")

    # 2. Get Source Files
    heart_files = [f for f in os.listdir(HEART_NORMAL_DIR) if f.endswith('.wav')]
    lung_files = [f for f in os.listdir(LUNG_NORMAL_DIR) if f.endswith('.wav')]

    print(f"❤️ Found {len(heart_files)} Normal Heart files")
    print(f"🫁 Found {len(lung_files)} Normal Lung files")

    # 3. Generate Combinations (up to ~50)
    combinations = list(product(heart_files, lung_files))
    # Let's take first 60 combinations to be safe and cover enough ground
    combinations = combinations[:60] 

    print(f"🎯 Generating {len(combinations)} new mix files...")

    new_rows = []

    for h_file, l_file in combinations:
        h_path = os.path.join(HEART_NORMAL_DIR, h_file)
        l_path = os.path.join(LUNG_NORMAL_DIR, l_file)
        
        # Load audio
        y_h, _ = librosa.load(h_path, sr=SAMPLE_RATE)
        y_l, _ = librosa.load(l_path, sr=SAMPLE_RATE)

        # Pad/Trim to match lengths (align to longer one or specific length)
        # Strategy: Trim to shorter length to avoid silence, or pad to longer. 
        # Let's pad to longer for safety.
        max_len = max(len(y_h), len(y_l))
        y_h = librosa.util.fix_length(y_h, size=max_len)
        y_l = librosa.util.fix_length(y_l, size=max_len)

        # Mix (Average)
        y_mix = (y_h + y_l) / 2.0

        # Generate ID
        mix_id = f"M{next_id_num:04d}"
        filename = f"{mix_id}.wav"
        output_path = os.path.join(MIX_OUTPUT_DIR, filename)

        # Save Audio
        sf.write(output_path, y_mix, SAMPLE_RATE)

        # Create Metadata Entry
        # Extract ID from filename if possible, otherwise use filename as ID for source
        h_id = h_file.replace(".wav", "") # Assuming filename is ID-ish or we just use filename
        l_id = l_file.replace(".wav", "") # Same

        # We need to match columns: 
        # Gender,Heart Sound Type,Lung Sound Type,Location,Heart Sound ID,Lung Sound ID,Mixed Sound ID
        # defaults: Gender='Unknown', Location='Unknown' (or inherit from heart file if parsed)
        
        row = {
            "Gender": "Unknown", # We could verify from filename but let's keep simple
            "Heart Sound Type": "Normal",
            "Lung Sound Type": "Normal",
            "Location": "Unknown", 
            "Heart Sound ID": h_id,
            "Lung Sound ID": l_id,
            "Mixed Sound ID": mix_id
        }
        new_rows.append(row)
        
        print(f"✅ Generated {mix_id}: {h_id} + {l_id}")

        next_id_num += 1

    # 4. Update CSV
    new_df = pd.DataFrame(new_rows)
    # Reorder columns to match existing
    new_df = new_df[df.columns]
    
    # Append
    updated_df = pd.concat([df, new_df], ignore_index=True)
    updated_df.to_csv(MIX_LABELS_PATH, index=False)

    print(f"\n🎉 Successfully added {len(new_rows)} new Normal samples!")
    print(f"📄 CSV updated at {MIX_LABELS_PATH}")

if __name__ == "__main__":
    generate_data()
�*cascade082efile:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/generate_normal_mix_data.py