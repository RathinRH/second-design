# Augment Heart Dataset

The goal is to increase the size of the heart dataset (currently 9 normal, 41 abnormal) using data augmentation techniques. This will improve model robustness and address the user's concern about the small dataset size.

## Proposed Changes

### [Component] Data Augmentation Script

#### [NEW] [augment_data.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/augment_data.py)
Create a new script that will:
1.  Iterate through `data/heart/normal` and `data/lung/normal`.
2.  Apply random augmentations (noise, time shift, pitch shift, speed change) using the existing `audio_augmentor.py`.
3.  For heart: Save 20 augmented files to `data/heart/normal` with prefix `aug_`.
4.  For lung: Save 10 augmented files to `data/lung/normal` with prefix `aug_`.
5.  This will bring heart normal total to 29 and lung normal total to 22.

### [Component] Dataset Loader

#### [MODIFY] [dataset_loader.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/dataset_loader.py)
Small adjustments to ensure it handles the increased number of files gracefully (though it should already work as it lists files in the directory).

## Verification Plan

### Automated Tests
1.  **File Count Verification**: Run a script to count the number of files in `data/heart/normal` and `data/heart/abnormal` before and after running the augmentation script.
2.  **Training Verification**: Run `src/train_model.py` to ensure the model trains correctly with the larger dataset and observe the "Total Segments" output.

### Manual Verification
1.  Listen to a few `aug_*.wav` files to ensure they sound like valid heart sounds and are not overly distorted.
