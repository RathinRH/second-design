# Implementation Plan - Revert to Random Forest Models

The user requested to "go back", likely due to the significant drop in Heart Model accuracy (30%) with the deep learning model compared to the previous Random Forest model (80%).

## Goal
Restore the Random Forest implementation for robust performance on the current small dataset.

## Proposed Changes

### Source Code (`src/`)

#### [MODIFY] [train_model.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/train_model.py)
- Revert to `RandomForestClassifier`.
- Remove TensorFlow dependencies.
- Ensure input flattening (no channel dimension).

#### [MODIFY] [train_lung_model.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/train_lung_model.py)
- Revert to `RandomForestClassifier`.

#### [MODIFY] [train_type_classifier.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/train_type_classifier.py)
- Revert to `RandomForestClassifier`.

#### [MODIFY] [evaluate_all.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/evaluate_all.py)
- Prioritize `.pkl` files or remove `.h5` logic to ensure we are evaluating the Random Forest models.

## Verification
- Retrain all models (`python src/rebuild_models.py` or individually).
- Verify metrics return to ~80% range for Heart.
