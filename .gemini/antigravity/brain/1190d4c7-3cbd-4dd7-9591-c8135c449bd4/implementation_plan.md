# [COMPLETED] Migrate to Scikit-Learn for Python 3.14 Compatibility

## Goal Description
The project currently relies on TensorFlow 2.15.0, which is incompatible with the installed Python version (3.14.2). This prevents both model training and the running of the web application (`app.py`), as TensorFlow cannot be installed.

To make the project functional immediately without requiring complex environment downgrades, I will migrate the machine learning backend from TensorFlow (Deep Learning) to Scikit-Learn (Machine Learning - Random Forest).

## User Review Required
> [!IMPORTANT]
> **This is a change in model architecture.**
> - **Old**: CNN + LSTM (Deep Learning)
> - **New**: Random Forest Classifier (Ensemble Learning)
> 
> **Why?** Deep Learning libraries (TensorFlow/PyTorch) often lag in supporting the very latest Python versions (3.14). Scikit-Learn supports it fully. Given the small dataset size (approx 200 samples per category), Random Forest is likely to perform just as well, if not better, due to being less prone to overfitting.

## Proposed Changes

### Training Scripts
I will modify the following scripts to train and save `RandomForestClassifier` models using `joblib` (saved as `.pkl`) instead of Keras models (`.h5`):

#### [MODIFY] [train_mix_model.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/train_mix_model.py)
#### [MODIFY] [train_lung_model.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/train_lung_model.py)
#### [MODIFY] [train_model.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/train_model.py) (Heart Model)
#### [MODIFY] [train_type_classifier.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/train_type_classifier.py)

### Application Logic
#### [MODIFY] [app.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/app.py)
- Remove `tensorflow` imports.
- Import `joblib`.
- Update `get_model` to load `.pkl` files.
- Update `preprocess_audio` to flatten features (from `(1, 64, 128, 1)` to `(1, 8192)`).
- Update `predict` to use standard sklearn `predict_proba`.

### New Utilities
#### [NEW] [rebuild_models.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/rebuild_models.py)
- A script to run all training scripts in sequence to regenerate all models compatible with the new system.

## Verification Plan

### Automated Verification
1.  **Retraining**: Run `python src/rebuild_models.py` and verify all models are saved successfully.
2.  **Inference**: Create a test script `verify_inference.py` that loads the new models and predicts on a sample audio file to ensure the shapes and logic are correct.

### Manual Verification
- User can start the app (`python src/app.py`) and upload an audio file to verify the full flow.
