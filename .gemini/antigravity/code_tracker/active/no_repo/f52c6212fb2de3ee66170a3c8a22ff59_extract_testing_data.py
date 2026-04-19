à
import os
import shutil
import random
from pathlib import Path

def create_testing_dataset():
    # Configuration
    project_root = Path(r"C:\Users\Rathindra\Desktop\Minor Project\cardiopulmonary_ai")
    data_dir = project_root / "data"
    output_base = Path(r"C:\Users\Rathindra\Desktop\Minor Project\Testing_Dataset")
    
    test_size = 0.20  # 20% for testing
    seed = 42
    random.seed(seed)

    print(f"Creating external testing dataset at: {output_base}")

    # Define source to destination mapping
    # format: (source_rel_path, dest_rel_name)
    tasks = [
        ("heart/abnormal", "Heart/Abnormal"),
        ("heart/normal", "Heart/Normal"),
        ("lung/abnormal", "Lung/Abnormal"),
        ("lung/normal", "Lung/Normal"),
        ("mix/mixed", "Mixed")
    ]

    for src_rel, dest_rel in tasks:
        src_path = data_dir / src_rel
        dest_path = output_base / dest_rel
        
        if not src_path.exists():
            print(f"Skipping missing source: {src_path}")
            continue

        # Create destination directory
        dest_path.mkdir(parents=True, exist_ok=True)

        # Get all audio files
        files = [f for f in os.listdir(src_path) if f.endswith(('.wav', '.mp3'))]
        
        if not files:
            print(f"No audio files found in: {src_path}")
            continue

        # Sample files
        num_to_copy = max(1, int(len(files) * test_size))
        sampled_files = random.sample(files, num_to_copy)

        print(f"Copying {num_to_copy} files from {src_rel} to {dest_rel}...")

        for file_name in sampled_files:
            shutil.copy2(src_path / file_name, dest_path / file_name)

    print("\nâœ… Extraction complete!")
    print(f"Testing dataset available at: {output_base}")

if __name__ == "__main__":
    create_testing_dataset()
“ *cascade08“™*cascade08™à *cascade082afile:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/extract_testing_data.py