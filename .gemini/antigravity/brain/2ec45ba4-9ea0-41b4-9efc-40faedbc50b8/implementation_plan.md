# Migrate All Models to CNN-BiLSTM

This plan outlines the steps to migrate the remaining `mix_model` from Random Forest to a CNN-BiLSTM architecture, ensuring consistency across all diagnostic models (Heart, Lung, Mix) and the Type Classifier. It also includes updating the web application (`app.py`) and evaluation scripts to support the new deep learning-based models.

## Proposed Changes

### [Model Training]

#### [MODIFY] [train_mix_model.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/train_mix_model.py)
- Port the CNN-BiLSTM architecture from `train_model.py`.
- Update the script to use TensorFlow/Keras instead of Scikit-Learn.
- Save the model as `mix_model.h5`.

#### [MODIFY] [rebuild_models.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/rebuild_models.py)
- Update headers and logs to reflect the change to CNN-BiLSTM.
- Ensure all four training scripts are executed.

---

### [Web Application]

#### [MODIFY] [app.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/app.py)
- Update `get_model` to load `.h5` files using `tf.keras.models.load_model`.
- Update `preprocess_audio` to return a 4D tensor `(1, 64, 128, 1)` instead of a flattened vector.
- Update the `predict` route to handle Keras model output (probabilities) instead of Random Forest labels.
- Remove `joblib` dependencies where they are no longer needed.

---

### [Evaluation & Testing]

#### [MODIFY] [evaluate_model_performance.py](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/evaluate_model_performance.py)
- Update the evaluation logic to support Keras models.
- Handle 4D input shapes for CNN-BiLSTM.

## Verification Plan

### Automated Tests
1. **Retraining Pipeline**:
   - Run `python src/rebuild_models.py`.
   - Verify that `models/heart_model.h5`, `models/lung_model.h5`, `models/mix_model.h5`, and `models/type_classifier.h5` are updated.
2. **Performance Benchmarking**:
   - Run `python src/evaluate_model_performance.py`.
   - Inspect `evaluation_results.png` to ensure accuracies are reasonable.

### Manual Verification
1. **Web App Testing**:
   - Start the server: `python src/app.py`.
   - Verify that all models load successfully on startup.
   - Use the web interface (or `curl`) to upload a sample heart and lung audio file.
   - Confirm that the analysis results are returned correctly for Heart, Lung, and Smart Mix modes.
