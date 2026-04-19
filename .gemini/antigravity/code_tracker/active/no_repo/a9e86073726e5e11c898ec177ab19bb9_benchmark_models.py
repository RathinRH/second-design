“"
import numpy as np
import os
import sys
import json
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import precision_recall_fscore_support, accuracy_score
from sklearn.preprocessing import StandardScaler

# Add src to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from dataset_loader import load_data

# Set seeds
SEED = 42
np.random.seed(SEED)

def get_metrics(y_true, y_pred, model_name):
    precision, recall, f1, _ = precision_recall_fscore_support(y_true, y_pred, average='weighted', zero_division=0)
    acc = accuracy_score(y_true, y_pred)
    return {
        "Model": model_name,
        "Accuracy": acc,
        "Precision": precision,
        "Recall": recall,
        "F1 Score": f1
    }

def run_benchmark():
    print("Loading Heart Data...")
    try:
        X, y = load_data()
    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"Error loading data: {e}")
        return
    
    if len(X) == 0:
        print("No data found.")
        return

    # Preprocessing
    # Flatten for ML models
    n_samples = X.shape[0]
    X_flat = X.reshape(n_samples, -1)
    
    # Scale for SVM and MLP (important)
    scaler = StandardScaler()
    X_flat_scaled = scaler.fit_transform(X_flat)
    
    # Split
    X_train, X_test, y_train, y_test = train_test_split(X_flat, y, test_size=0.2, random_state=SEED, stratify=y)
    X_train_scaled, X_test_scaled, y_train_scaled, y_test_scaled = train_test_split(X_flat_scaled, y, test_size=0.2, random_state=SEED, stratify=y)
    
    results = []

    # 1. SVM
    print("Training SVM...")
    svm = SVC(kernel='rbf', random_state=SEED)
    svm.fit(X_train_scaled, y_train_scaled)
    y_pred_svm = svm.predict(X_test_scaled)
    results.append(get_metrics(y_test_scaled, y_pred_svm, "SVM"))

    # 2. Random Forest (Current)
    print("Training Random Forest...")
    rf = RandomForestClassifier(n_estimators=100, random_state=SEED)
    rf.fit(X_train, y_train)
    y_pred_rf = rf.predict(X_test)
    results.append(get_metrics(y_test, y_pred_rf, "Random Forest"))


    # 3. CNN-BiLSTM (Deep Learning)
    print("Training CNN-BiLSTM...")
    
    # Reshape for CNN: (samples, 64, 128, 1)
    X_cnn = X.reshape(n_samples, 64, 128, 1)
    X_train_cnn, X_test_cnn, y_train_cnn, y_test_cnn = train_test_split(X_cnn, y, test_size=0.2, random_state=SEED, stratify=y)
    
    import tensorflow as tf
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout, BatchNormalization, Reshape, Bidirectional, LSTM
    from tensorflow.keras.optimizers import Adam

    input_shape = (64, 128, 1)
    
    model = Sequential([
        Conv2D(32, (3, 3), activation='relu', padding='same', input_shape=input_shape),
        BatchNormalization(),
        MaxPooling2D((2, 2)),
        Dropout(0.2),
        
        Conv2D(64, (3, 3), activation='relu', padding='same'),
        BatchNormalization(),
        MaxPooling2D((2, 2)),
        Dropout(0.2),
        
        Conv2D(128, (3, 3), activation='relu', padding='same'),
        BatchNormalization(),
        MaxPooling2D((2, 2)),
        Dropout(0.3),
        
        tf.keras.layers.Permute((2, 1, 3)),
        Reshape((16, 8 * 128)),
        
        Bidirectional(LSTM(64, return_sequences=True)),
        Dropout(0.3),
        Bidirectional(LSTM(32)),
        Dropout(0.3),
        
        Dense(64, activation='relu'),
        Dropout(0.3),
        Dense(2, activation='softmax')
    ])
    
    optimizer = Adam(learning_rate=0.0001)
    model.compile(optimizer=optimizer, loss='sparse_categorical_crossentropy', metrics=['accuracy'])
    
    # Train (verbose=0 to keep output clean)
    model.fit(X_train_cnn, y_train_cnn, epochs=30, batch_size=16, verbose=0)
    
    y_pred_prob = model.predict(X_test_cnn, verbose=0)
    y_pred_cnn = np.argmax(y_pred_prob, axis=1)
    
    results.append(get_metrics(y_test_cnn, y_pred_cnn, "CNN-BiLSTM (Deep Learning)"))

    # Output Results
    print("\nBENCHMARK_RESULTS_START")
    print(json.dumps(results, indent=2))
    print("BENCHMARK_RESULTS_END")

if __name__ == "__main__":
    run_benchmark()
¬ *cascade08¬— *cascade08—õ *cascade08õ¡*cascade08¡∆*cascade08∆» *cascade08»—*cascade08—“ *cascade08“‘*cascade08‘’ *cascade08’Ÿ*cascade08Ÿﬁ *cascade08ﬁ· *cascade08·‰*cascade08‰Â *cascade08ÂÍ*cascade08ÍÎ *cascade08ÎÓ*cascade08ÓÔ *cascade08ÔÒ*cascade08ÒÛ *cascade08Ûˆ*cascade08ˆ˙ *cascade08˙˛*cascade08˛Ä *cascade08ÄÇ*cascade08ÇÉ *cascade08ÉÖ*cascade08ÖÜ *cascade08Üá*cascade08áâ *cascade08âã*cascade08ãå *cascade08åê*cascade08êÀ *cascade08À™
 *cascade08™
≤
*cascade08≤
ÿ *cascade08ÿ⁄*cascade08⁄„ *cascade08„È*cascade08ÈÍ *cascade08ÍÌ*cascade08ÌÔ *cascade08ÔÒ*cascade08ÒÚ *cascade08ÚÛ*cascade08ÛÙ *cascade08Ùı*cascade08ıˆ *cascade08ˆ˜*cascade08˜¯ *cascade08¯¸*cascade08¸É *cascade08ÉÑ*cascade08Ñâ *cascade08âã*cascade08ãç *cascade08çé*cascade08éì *cascade08ìú*cascade08úù *cascade08ù¿*cascade08¿¡ *cascade08¡¬ *cascade08¬Á*cascade08ÁË *cascade08Ëç*cascade08çè *cascade08è *cascade08 À *cascade08À◊*cascade08◊ÿ *cascade08ÿŸ*cascade08Ÿ⁄ *cascade08⁄€*cascade08€‹ *cascade08‹°*cascade08°¢ *cascade08¢∑*cascade08∑π *cascade08πæ*cascade08æø *cascade08ø√*cascade08√ƒ *cascade08ƒÒ*cascade08ÒÚ*cascade08Ú˜*cascade08˜¯ *cascade08¯∏*cascade08∏π *cascade08πø *cascade08ø≈*cascade08≈∆ *cascade08∆…*cascade08…  *cascade08 â*cascade08âä *cascade08äò*cascade08òô *cascade08ô§*cascade08§• *cascade08•⁄*cascade08⁄€ *cascade08€‹*cascade08‹ﬁ*cascade08ﬁﬂ *cascade08ﬂõ*cascade08õú *cascade08úº*cascade08ºΩ *cascade08Ω¬*cascade08¬√ *cascade08√ *cascade08 À *cascade08ÀÍ*cascade08ÍÎ *cascade08ÎÜ*cascade08Üá *cascade08áä*cascade08äã *cascade08ãÊ*cascade08ÊÁ*cascade08ÁË *cascade08ËÒ*cascade08ÒÚ *cascade08Úä*cascade08äã*cascade08ã≥*cascade08≥¥ *cascade08¥µ *cascade08µ∑*cascade08∑∏ *cascade08∏º*cascade08ºΩ *cascade08Ωæ*cascade08æø *cascade08ø *cascade08 À *cascade08ÀÕ*cascade08ÕŒ *cascade08Œœ*cascade08œ– *cascade08–—*cascade08—◊*cascade08◊⁄ *cascade08⁄Ú*cascade08ÚÛ *cascade08ÛÙ *cascade08Ù¨*cascade08¨≠ *cascade08≠∞*cascade08∞± *cascade08±∑*cascade08∑∏ *cascade08∏Ù*cascade08Ùı *cascade08ı˜*cascade08˜˘ *cascade08˘Ä*cascade08ÄÅ *cascade08Åú*cascade08úù*cascade08ùü *cascade08ü∑*cascade08∑∏ *cascade08∏º*cascade08ºΩ *cascade08Ωæ*cascade08æø*cascade08ø¿ *cascade08¿÷*cascade08÷ÿ *cascade08ÿÇ*cascade08ÇÑ *cascade08Ñç*cascade08çé *cascade08éí*cascade08íì *cascade08ìñ*cascade08ñó *cascade08óú*cascade08úù *cascade08ù°*cascade08°¢*cascade08¢§*cascade08§• *cascade08•Æ*cascade08ÆØ *cascade08Ø‹*cascade08‹ﬁ *cascade08ﬁÙ*cascade08Ù¸ *cascade08¸ˇ*cascade08ˇÄ *cascade08Äç *cascade08çé *cascade08éê*cascade08êö *cascade08öõ *cascade08õ´*cascade08´¨ *cascade08¨≥*cascade08≥¥ *cascade08¥¬*cascade08¬… *cascade08…œ*cascade08œ÷ *cascade08÷◊ *cascade08◊⁄*cascade08⁄ﬁ *cascade08ﬁ·*cascade08·‚ *cascade08‚Ú *cascade08Ú¸*cascade08¸˝ *cascade08˝é *cascade08é è  *cascade08è ó *cascade08ó ò  *cascade08ò ¢ *cascade08¢ §  *cascade08§ ± *cascade08± ∏  *cascade08∏ æ *cascade08æ ‡  *cascade08‡ ·  *cascade08· „ *cascade08„ Ï  *cascade08Ï Ô *cascade08Ô Ú  *cascade08Ú ˜ *cascade08˜ ¯  *cascade08¯ ¸ *cascade08¸ ˝  *cascade08˝ ˇ *cascade08ˇ Ä! *cascade08Ä!Å! *cascade08Å!Ç!*cascade08Ç!Ñ! *cascade08Ñ!ã!*cascade08ã!å! *cascade08å!“" *cascade082]file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/benchmark_models.py