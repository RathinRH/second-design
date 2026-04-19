# Road to 90% Accuracy: Heart and Lung Models

This plan outlines advanced technical strategies to push the classification accuracy from the current levels (~57% Heart, ~80% Lung) towards **90%+**.

## 🚀 Key Strategy: Data Multiplication via Segmentation

The primary bottleneck is the small number of unique audio files. Deep learning models require hundreds to thousands of samples to generalize well.

### 1. Windowed Segmentation (Windowing)
Instead of feeding one 10-second file as a single sample, we will split each file into multiple overlapping windows (e.g., 2-second windows with 1-second overlap).
*   **Heart Sounds**: A 5s clip will yield ~4 segments.
*   **Lung Sounds**: A 10s clip will yield ~9 segments.
*   **Result**: This increases our dataset size by **5x to 10x** without needing new raw data.

### 2. Implementation Details

#### [MODIFY] [dataset_loader.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/dataset_loader.py)
#### [MODIFY] [dataset_loader_lung.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/dataset_loader_lung.py)
*   Update `extract_features` to support a `window_size` and `stride`.
*   Implement a sliding window to generate multiple feature maps per audio file.

#### [MODIFY] [train_model.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/train_model.py)
#### [MODIFY] [train_lung_model.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/train_lung_model.py)
*   **K-Fold Cross Validation**: Implement 5-fold CV. This is critical for small datasets to ensure the "90%" accuracy is real and stable across different subsets of data.
*   **Learning Rate Scheduler**: Use `CosineDecay` or more aggressive `ReduceLROnPlateau`.

#### [MODIFY] [app.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/app.py)
*   **Ensemble Inference**: Predict on multiple segments of the uploaded file and average the probabilities (soft voting). This significanty reduces "noisy" false positives.

## 📊 Evaluation Goal

| Model | Current Accuracy | **Road to 90% Target** |
| :--- | :--- | :--- |
| **Heart** | ~57% | **>85%** |
| **Lung** | ~80% | **>90%** |

## Verification Plan

### Automated Tests
1.  **K-Fold Validation**: Log the average accuracy across 5 folds. We aiming for a mean accuracy > 85%.
2.  **Dataset Audit**: Confirm the loader is correctly generating multiple windows per file.

### Manual Verification
1.  **Stress Test**: Use files with varying background noise levels to verify robustness.
