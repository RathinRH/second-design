# Fix Import Error and Dataset Loader Refactor

## Goal Description
The user is experiencing an `ImportError` when trying to import `dataset_loader` in `train_model.py`. Additionally, `dataset_loader.py` executes code at the top level, which causes side effects (loading data, printing) immediately upon import. This needs to be fixed to allow safe importing.

## User Review Required
> [!IMPORTANT]
> **Critical Issue**: Your Python version is **3.14.2**. TensorFlow 2.15 (and likely all current stable versions) **do not support** Python 3.14. You normally need Python 3.9 - 3.11 for TensorFlow compatibility.
> **Action Required**: You will need to use a different Python environment (e.g., 3.10 or 3.11) to run TensorFlow. I will proceed with fixing the code structure, but you will not be able to run `train_model.py` until you switch to a compatible Python version.

## Proposed Changes

### Source Code (`src`)

#### [MODIFY] [dataset_loader.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/dataset_loader.py)
- Encapsulate data loading logic into a `load_dataset()` function.
- Remove top-level execution of data loading (the `X` and `y` globals).
- Add `if __name__ == "__main__":` block to run `load_dataset()` and print info when run directly.

#### [MODIFY] [train_model.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/train_model.py)
- Update import to `from src.dataset_loader import load_data`.
- Call `X, y = load_data()` explicitly.


### Configuration
#### [NEW] [.env](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/.env)
- Add `PYTHONPATH=src` to help VS Code and other tools resolve imports correctly.

## Verification Plan

### Automated Tests
- Run `python src/dataset_loader.py` to verify it still functions as a standalone script.
- Run `python src/train_model.py` (after user saves it and updates import) to verify it can import `dataset_loader` without error and doesn't trigger double execution.
