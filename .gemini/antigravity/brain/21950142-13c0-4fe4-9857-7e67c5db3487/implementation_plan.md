# Project Synchronization and Documentation Update Plan

## Goal
Synchronize the project's evaluation logic with its active application logic (Random Forest) and update the documentation to accurately reflect the system architecture.

## User Review Required
> [!IMPORTANT]
> The project currently uses **Random Forest** for the application and training, but the notes and evaluation script reference **Deep Learning (CRNN)**. I will standardize on Random Forest as this appears to be the active and working implementation.

## Proposed Changes

### Codebase
#### [MODIFY] [evaluate_model_performance.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/evaluate_model_performance.py)
- Update to load `.pkl` models (Random Forest) instead of `.h5` models.
- Update prediction logic to use `model.predict` (scikit-learn) instead of `model.predict` (Keras) which might differ in output shape/prob.
- Ensure feature flattening matches `app.py`.

### Documentation
#### [NEW] [Project_Notes.md](file:///C:/Users/Rathindra/.gemini/antigravity/brain/21950142-13c0-4fe4-9857-7e67c5db3487/Project_Notes.md)
- Create a new, corrected version of the notes.
- **Architecture**: detailed explanation of Random Forest, Feature Extraction (Flattened Mel Spectrogram).
- **Tech Stack**: Update to Scikit-Learn, remove heavy emphasis on CRNN/Keras.
- **Workflow**: Update to match the actual routing logic (which is generally correct in flow, but implementation details vary).

## Verification Plan
### Automated Tests
- Run `python src/evaluate_model_performance.py` to verify it generates the accuracy plots using the correct models.
- Run `python src/app.py` (manual start/stop) to ensure it still works (no changes planned for app.py, just verification).

### Manual Verification
- Review the generated notes for accuracy.
