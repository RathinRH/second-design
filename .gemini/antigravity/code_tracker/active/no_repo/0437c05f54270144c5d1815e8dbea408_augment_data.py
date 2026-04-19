�import os
import librosa
import numpy as np
import soundfile as sf
import sys

# Add src to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from audio_augmentor import apply_random_augmentations

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "..", "data")

def augment_class(organ, class_name, target_count):
    class_path = os.path.join(DATA_DIR, organ, class_name)
    if not os.path.exists(class_path):
        print(f"❌ Path not found: {class_path}")
        return

    files = [f for f in os.listdir(class_path) if f.lower().endswith(".wav") and not f.startswith("aug_")]
    if not files:
        print(f"❌ No source files found in: {class_path}")
        return

    print(f"🚀 Augmenting {organ} {class_name}: adding {target_count} files...")
    
    count = 0
    while count < target_count:
        for file in files:
            if count >= target_count:
                break
            
            file_path = os.path.join(class_path, file)
            try:
                y, sr = librosa.load(file_path, sr=None)
                # Apply random augmentations
                y_aug = apply_random_augmentations(y, sr, p=0.7)
                
                # Save augmented file
                out_name = f"aug_{count}_{file}"
                out_path = os.path.join(class_path, out_name)
                sf.write(out_path, y_aug, sr)
                
                count += 1
                if count % 5 == 0:
                    print(f"   Created {count}/{target_count} files...")
            except Exception as e:
                print(f"   Error processing {file}: {e}")

    print(f"✅ Finished augmenting {organ} {class_name}.\n")

if __name__ == "__main__":
    # Augment Heart Normal: Add 20
    augment_class("heart", "normal", 20)
    
    # Augment Lung Normal: Add 10
    augment_class("lung", "normal", 10)
�*cascade082Yfile:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/augment_data.py