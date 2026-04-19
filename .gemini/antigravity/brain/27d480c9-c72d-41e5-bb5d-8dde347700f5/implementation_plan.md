# Implementation Plan - Project Fix

## Goal Description
Fix the Cardiopulmonary AI project to ensure it runs correctly. This involves verifying data availability, model existence, code correctness, resolving environment compatibility issues (Python 3.14 vs TensorFlow), and ensuring model compatibility.

## User Review Required
> [!IMPORTANT]
> The current Python version (3.14.2) is likely incompatible with standard TensorFlow releases. I have created a Python 3.10 environment `venv_fix` to resolve this.
> **Update**: Existing models appear to be incompatible with the installed TensorFlow/Keras versions. I will provide a script to retrain them.

## Proposed Changes
### Source Code
#### [MODIFY] [dataset_loader.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/dataset_loader.py)
- Refactor to avoid running code on import. Encapsulate data loading in a function. (DONE)

#### [MODIFY] [dataset_loader_lung.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/dataset_loader_lung.py)
- Refactor to avoid running code on import. Encapsulate data loading in a function. (DONE)

#### [MODIFY] [dataset_loader_mix.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/dataset_loader_mix.py)
- Refactor to avoid running code on import. Encapsulate data loading in a function. (DONE)

#### [MODIFY] [dataset_loader_type.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/dataset_loader_type.py)
- Refactor to avoid running code on import. Encapsulate data loading in a function. (DONE)

#### [MODIFY] [train_model.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/train_model.py)
- Update to use the new `load_data()` function. (DONE)

#### [MODIFY] [train_lung_model.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/train_lung_model.py)
- Update to use the new `load_data()` function. (DONE)

#### [MODIFY] [train_mix_model.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/train_mix_model.py)
- Update to use the new `load_data()` function. (DONE)

#### [MODIFY] [train_type_classifier.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/train_type_classifier.py)
- Update to use the new `load_data()` function. (DONE)

#### [MODIFY] [app.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/app.py)
- Ensure robust error handling for missing models. (DONE)

### New Utilities
#### [NEW] [rebuild_models.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/rebuild_models.py)
- Script to run all training scripts in sequence to regenerate models.

### Verification Plan
#### Automated Tests
- Run `debug_model.py` to check model loading.
- Run `rebuild_models.py` to regenerate models.

#### Manual Verification
- Run `app.py` and attempt to analyze a sample audio file.
