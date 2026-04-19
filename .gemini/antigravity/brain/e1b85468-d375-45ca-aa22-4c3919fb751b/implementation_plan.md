# Separate Evaluation Plots

The goal is to modify the evaluation script to save individual images for the Heart, Lung, and Type classifier models, in addition to (or instead of) the combined result. The user specifically asked for separate images.

## Proposed Changes

### [cardiopulmonary_ai](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai)

#### [MODIFY] [evaluate_model_performance.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/evaluate_model_performance.py)

- Add new configuration constants for individual image output paths.
- Modify the `main` function to:
    - Create and save individual plots for the Heart model.
    - Create and save individual plots for the Lung model.
    - Create and save individual plots for the Type Classifier model.
- Keep the combined `evaluation_results.png` as well, or just provide the individuals as requested. I'll provide both for completeness.

## Verification Plan

### Automated Tests
- Run `python src/evaluate_model_performance.py` and verify that the following files are created in the project root:
    - `heart_evaluation.png`
    - `lung_evaluation.png`
    - `type_evaluation.png`
    - `evaluation_results.png` (combined)

### Manual Verification
- View the generated images to ensure they contain the correct confusion matrices and accuracy metrics.
