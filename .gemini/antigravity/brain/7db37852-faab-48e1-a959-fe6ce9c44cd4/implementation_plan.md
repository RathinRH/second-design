# Plan to Fix 'Mix' Model Issues

The 'Mix (Both)' mode and 'Smart Mix' logic in the web application are currently failing because the `type_classifier` and `mix_model` were trained with a different feature extraction format (64 Mels, 1 channel) than what the application provides (128 Mels, 3 channels). This causes a Keras input shape mismatch error during prediction.

## Proposed Changes

### Configuration and Data Loading
Standardize the feature extraction logic across all models to use 128 Mel bands and 3 channels (Log-Mel, Delta, and Delta-Delta).

#### [MODIFY] [dataset_loader_type.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/dataset_loader_type.py)
- Change `N_MELS` to 128.
- Update `extract_features` to stack Delta and Delta-Delta features.
- Return features in `(128, 128, 3)` format.

#### [MODIFY] [dataset_loader_mix.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/dataset_loader_mix.py)
- Change `N_MELS` to 128.
- Update `extract_features` to stack Delta and Delta-Delta features.
- Return features in `(128, 128, 3)` format.

### Model Training
Update training scripts to accept the new input shape and adjust the CNN-RNN bridge (Reshape layer).

#### [MODIFY] [train_type_classifier.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/train_type_classifier.py)
- Update `input_shape` to `(128, 128, 3)`.
- Adjust `Reshape` layer to `(16, 16 * 128)`.
- Remove manual channel expansion (`np.newaxis`).

#### [MODIFY] [train_mix_model.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/train_mix_model.py)
- Update `input_shape` to `(128, 128, 3)`.
- Adjust `Reshape` layer to `(16, 16 * 128)`.
- Remove manual channel expansion (`np.newaxis`).

## Execution Steps
1. Apply the code changes above.
2. Run `src/train_type_classifier.py` to retrain the type classifier.
3. Run `src/train_mix_model.py` to retrain the general mix model.
4. Verify the fix by running `src/app.py` and testing the 'Mix (Both)' mode in the browser.

## Verification Plan

### Automated Verification
- Run a simple script to verify `type_classifier.h5` can now accept `(1, 128, 128, 3)` input.
- Run `src/evaluate_all.py` to ensure overall metrics are still healthy.

### Manual Verification
- Start the Flask app: `python src/app.py`.
- Open `http://127.0.0.1:5000`.
- Upload a sample `.wav` file.
- Select **MIX (BOTH)**.
- Click **Analyze Audio**.
- Confirm that the analysis completes without error and shows results for both Type and Diagnosis.
