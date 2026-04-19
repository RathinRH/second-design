# Implementation Plan - Improving Heart Model Accuracy

## Goal
Improve the accuracy of the Heart Sound Classification model (`heart_model.h5`).

## User Review Required
> [!IMPORTANT]
> **Data Augmentation Strategy**: I will be implementing **Spectrogram Augmentation** (Gaussian Noise, Frequency Masking, Time Masking) applied *after* the train/test split. This ensures no data leakage and is more efficient than re-loading raw audio.

## Proposed Changes

### 1. Fix Reproducibility
#### [MODIFY] [dataset_loader.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/dataset_loader.py)
-   Sort `os.listdir()` to ensure deterministic data loading.

### 2. Implement Data Augmentation
#### [MODIFY] [train_model.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/train_model.py)
-   Implement `augment_spectrogram(spectrogram)` function:
    -   **Gaussian Noise**: Add random noise to robustness.
    -   **Frequency Masking**: Randomly mask horizontal bands.
    -   **Time Masking**: Randomly mask vertical bands.
-   Apply augmentation to `X_train` data *after* splitting.
    -   Double the training set size by appending an augmented version of each training sample.

## Verification Plan

### Automated Tests
-   Run `train_model.py` and observe:
    1.  The training starts successfully.
    2.  The `Class weights` are printed.
    3.  Messages indicating "Augmenting data..." appear.
    4.  Final accuracy is printed.

### Manual Verification
-   Compare the new `Test Accuracy` with previous runs (typically around ~90-95%, aiming for higher stability or improvement).
