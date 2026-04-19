É
import os
import tensorflow as tf
from tensorflow.keras.models import load_model

print(f"TensorFlow Version: {tf.__version__}")
print(f"Keras Version: {tf.keras.__version__}")

MODELS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "models")
model_path = os.path.join(MODELS_DIR, "heart_model.h5")

if os.path.exists(model_path):
    print(f"Attempting to load {model_path}...")
    try:
        model = load_model(model_path)
        print("‚úÖ Model loaded successfully!")
    except Exception as e:
        print(f"‚ùå Error loading model: {e}")
else:
    print(f"Model file not found at {model_path}")
É*cascade082Xfile:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/debug_model.py