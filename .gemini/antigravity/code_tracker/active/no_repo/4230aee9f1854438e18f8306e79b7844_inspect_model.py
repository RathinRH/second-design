Ò
import os
import tensorflow as tf
from tensorflow.keras.models import load_model

model_path = os.path.join("models", "heart_model.h5")

try:
    model = load_model(model_path)
    print("‚úÖ Model loaded successfully!")
    model.summary()
    print("\nInput Shape:", model.input_shape)
except Exception as e:
    print(f"‚ùå Error loading model: {e}")
Ò*cascade082Zfile:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/inspect_model.py