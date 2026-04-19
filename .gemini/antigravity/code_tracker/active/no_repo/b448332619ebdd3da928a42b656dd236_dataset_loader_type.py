Õimport os
import librosa
import numpy as np

# Absolute path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# Go up one level from 'src' to project root, then into 'data/mix'
DATA_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "data", "mix"))

HEART_DIR = os.path.join(DATA_DIR, "heart")
LUNG_DIR = os.path.join(DATA_DIR, "lung")

# print(f"DEBUG: Type Loader looking in:\n  HEART_DIR: {HEART_DIR}\n  LUNG_DIR: {LUNG_DIR}")

SAMPLE_RATE = 22050
N_MELS = 128
MAX_LEN = 128

def extract_features(file_path):
    try:
        y, sr = librosa.load(file_path, sr=SAMPLE_RATE)
        
        mel = librosa.feature.melspectrogram(
            y=y,
            sr=sr,
            n_mels=N_MELS,
            n_fft=1024,
            hop_length=512
        )
        
        log_mel = librosa.power_to_db(mel, ref=np.max)
        
        # Calculate Delta and Delta-Delta
        delta = librosa.feature.delta(log_mel)
        delta2 = librosa.feature.delta(log_mel, order=2)

        # Stack into (128, T, 3)
        features = np.stack([log_mel, delta, delta2], axis=-1)

        if features.shape[1] < MAX_LEN:
            pad = MAX_LEN - features.shape[1]
            features = np.pad(features, ((0,0),(0,pad), (0,0)))
        else:
            features = features[:, :MAX_LEN, :]
            
        return features
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return None


def load_type_data():
    X, y = [], []

    # 0 = Heart
    if os.path.exists(HEART_DIR):
        for f in os.listdir(HEART_DIR):
            if f.lower().endswith(".wav"):
                feat = extract_features(os.path.join(HEART_DIR, f))
                if feat is not None:
                    X.append(feat)
                    y.append(0)

    # 1 = Lung
    if os.path.exists(LUNG_DIR):
        for f in os.listdir(LUNG_DIR):
            if f.lower().endswith(".wav"):
                feat = extract_features(os.path.join(LUNG_DIR, f))
                if feat is not None:
                    X.append(feat)
                    y.append(1)

    X = np.array(X)
    y = np.array(y)

    print("âœ… Type Classification Data Loaded")
    # print("X shape:", X.shape)
    # print("y shape:", y.shape)
    # print("Heart samples (0):", np.sum(y == 0))
    # print("Lung samples (1):", np.sum(y == 1))
    
    return X, y

if __name__ == "__main__":
    X, y = load_type_data()


__all__ = ["X", "y"]
y *cascade08y½*cascade08½Ð *cascade08Ðà*cascade08à‚ *cascade08‚ƒ*cascade08ƒÜ *cascade08Üâ *cascade08âä*cascade08ä¼ *cascade08¼à *cascade08àã*cascade08ãê *cascade08êž*cascade08žŸ *cascade08Ÿ¥*cascade08¥¦ *cascade08¦Á*cascade08ÁÂ *cascade08Âä*cascade08äë *cascade08ëð*cascade08ð¢	 *cascade08¢	£	*cascade08£	¤	 *cascade08¤	ª	*cascade08ª	Á	 *cascade08Á	Â	*cascade08Â	Ã	 *cascade08Ã	É	*cascade08É	Ó	 *cascade08Ó	Ù	*cascade08Ù	Ú	 *cascade08Ú	Û	*cascade08Û	ê	 *cascade08ê	ñ	*cascade08ñ	‘
 *cascade08‘
—
*cascade08—
˜
 *cascade08˜
™
*cascade08™
œ
 *cascade08œ

*cascade08
ž
 *cascade08ž
¤
*cascade08¤
°
 *cascade08°
³
*cascade08³
Ó
 *cascade08Ó
Ù
*cascade08Ù
Ú
 *cascade08Ú
Û
*cascade08Û
Â *cascade08Âß*cascade08ßð *cascade08ðô*cascade08ô *cascade08…*cascade08…¤ *cascade08¤¦*cascade08¦ª *cascade08ª¬*cascade08¬Õ *cascade08ÕÙ*cascade08Ùù *cascade08ùú*cascade08ú† *cascade08†‰*cascade08‰¾ *cascade08¾Á*cascade08ÁÍ *cascade08ÍÎ*cascade08Îô *cascade08ôø*cascade08øˆ *cascade08ˆŠ*cascade08Šš *cascade08šœ*cascade08œ« *cascade08«¯*cascade08¯» *cascade08»¿*cascade08¿Ý *cascade08Ýà*cascade08àä *cascade08äå*cascade08å… *cascade08…‰*cascade08‰± *cascade08±²*cascade08²¾ *cascade08¾Á*cascade08Áõ *cascade08õù*cascade08ù« *cascade08«¯*cascade08¯¿ *cascade08¿Á*cascade08ÁÑ *cascade08ÑÓ*cascade08Óâ *cascade08âæ*cascade08æ÷ *cascade08÷û*cascade08ûŽ *cascade08Ž’*cascade08’À *cascade08ÀÄ*cascade08ÄÆ*cascade08Æâ *cascade08âå *cascade08åç*cascade08çè *cascade08è„ *cascade08„ˆ*cascade08ˆŠ*cascade08Š· *cascade08·º *cascade08º¼*cascade08¼½ *cascade08½ç *cascade08ç»*cascade08»Õ *cascade082`file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/dataset_loader_type.py