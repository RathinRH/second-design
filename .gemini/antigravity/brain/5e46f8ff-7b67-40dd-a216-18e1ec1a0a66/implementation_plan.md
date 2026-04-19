# IMPLEMENATION PLAN - Model Performance Evaluation

## User Review Required
> [!NOTE]
> This plan creates a new script `src/evaluate_model_performance.py` to evaluate the trained models. It does not modify existing training scripts.

## Proposed Changes

### New Script: `src/evaluate_model_performance.py`
This script will:
1.  Import data loaders (`dataset_loader`, `dataset_loader_lung`, `dataset_loader_mix`).
2.  Load the trained models (`heart_model.h5`, `lung_model.h5`, `mix_model.h5`).
3.  Evaluate each model on its respective dataset.
4.  Calculate **Accuracy**.
5.  Generate and print a **Confusion Matrix**.
6.  Save the Confusion Matrix as an image (`evaluation_results.png`) using `matplotlib`.

## Verification Plan

### Automated Tests
- Run the new script: `python src/evaluate_model_performance.py`
- Verify that it runs without errors.
- Verify that `evaluation_results.png` is created.

### Manual Verification
- Check the console output for accuracy percentages.
- Open the generated image to visually inspect the confusion matrices.
