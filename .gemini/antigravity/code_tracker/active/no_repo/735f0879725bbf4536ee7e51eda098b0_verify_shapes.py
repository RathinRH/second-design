�import tensorflow as tf
import os

models_to_check = ["type_classifier", "mix_model", "heart_model", "lung_model"]
models_dir = "models"

for m_name in models_to_check:
    path = os.path.join(models_dir, f"{m_name}.h5")
    if os.path.exists(path):
        try:
            model = tf.keras.models.load_model(path)
            print(f"✅ {m_name} input shape: {model.input_shape}")
        except Exception as e:
            print(f"❌ Error loading {m_name}: {e}")
    else:
        print(f"⚠️ {m_name} not found at {path}")
�*cascade082Zfile:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/verify_shapes.py