Èimport librosa
import librosa.display
import matplotlib.pyplot as plt
import numpy as np
import os
import pandas as pd

# ===================== INTERACTIVE CONFIG =====================
print("--- Audio Visualization Tool ---")
print("1. Heart Sound")
print("2. Lung Sound")
print("3. Mix (Smart Mix)")
choice = input("Select Dataset (1-3): ").strip()

dataset_map = {"1": "heart", "2": "lung", "3": "mix"}
DATASET = dataset_map.get(choice, "heart")

print(f"\nSelected: {DATASET.upper()}")
print("1. Normal")
print("2. Abnormal")
class_choice = input("Select Class (1-2): ").strip()

class_map = {"1": "normal", "2": "abnormal"}
CLASS = class_map.get(class_choice, "normal")

SAMPLE_RATE = 22050
N_MELS = 128
N_FFT = 2048
HOP_LENGTH = 512
# =================================================

# Absolute path handling
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
AUDIO_PATH = os.path.join(BASE_DIR, "..", "data", DATASET, CLASS)

print(f"\nüîç Testing dataset: {DATASET.upper()}")
print(f"üìÇ Class: {CLASS}")
print("üìÅ Audio path:", AUDIO_PATH)

# List files safely
if DATASET == "mix":
    CSV_PATH = os.path.join(BASE_DIR, "..", "data", "mix_labels.csv")
    if os.path.exists(CSV_PATH):
        df = pd.read_csv(CSV_PATH)
        # Normal means both Heart and Lung are Normal
        is_normal = (df["Heart Sound Type"].str.strip().str.lower() == "normal") & \
                    (df["Lung Sound Type"].str.strip().str.lower() == "normal")
        
        target = (CLASS == "normal")
        filtered = df[is_normal == target]
        
        files = (filtered["Mixed Sound ID"].astype(str).str.strip() + ".wav").tolist()
        # Filter for existing files only? Or let it fail later? 
        # Better to check if they exist briefly, but listing dir is faster.
        # Let's just trust CSV for now, but verify path exists.
        AUDIO_PATH = os.path.join(BASE_DIR, "..", "data", "mix", "mixed")
        # Ensure we only list files that actually exist in folder to be safe
        if os.path.exists(AUDIO_PATH):
            existing_files = set(os.listdir(AUDIO_PATH))
            files = [f for f in files if f in existing_files]
    else:
        files = []
        AUDIO_PATH = "UNKNOWN"
else:
    AUDIO_PATH = os.path.join(BASE_DIR, "..", "data", DATASET, CLASS)
    if os.path.exists(AUDIO_PATH):
        files = [
            f for f in os.listdir(AUDIO_PATH)
            if f.lower().endswith(".wav")
        ]
    else:
        files = []

if len(files) == 0:
    raise ValueError("‚ùå No audio files found in the selected folder.")

print("üéµ Files found:", files)

# Pick first audio file
file_name = files[0]
file_path = os.path.join(AUDIO_PATH, file_name)

print("\n‚ñ∂ Loading file:", file_name)

# Load audio
y, sr = librosa.load(file_path, sr=SAMPLE_RATE)

print("üî¢ Audio length:", len(y))
print("üéö Sampling rate:", sr)

# Create Mel Spectrogram
mel_spec = librosa.feature.melspectrogram(
    y=y,
    sr=sr,
    n_mels=N_MELS,
    n_fft=N_FFT,
    hop_length=HOP_LENGTH
)

# Convert to log scale
log_mel_spec = librosa.power_to_db(mel_spec, ref=np.max)

print("üìê Spectrogram shape:", log_mel_spec.shape)

# Plot
plt.figure(figsize=(10, 4))
librosa.display.specshow(
    log_mel_spec,
    sr=sr,
    hop_length=HOP_LENGTH,
    x_axis="time",
    y_axis="mel"
)
plt.colorbar(format="%+2.0f dB")
plt.title(f"Log-Mel Spectrogram ({DATASET.capitalize()} - {CLASS})")
plt.tight_layout()
plt.show()
h h}*cascade08	}ó ó£*cascade08
£¡ ¡Ã*cascade08
ÃÕ Õ‡*cascade08
‡· ·¨*cascade08
¨≠ ≠¿*cascade08
¿√ √…*cascade08
…   Õ*cascade08
ÕŒ Œ“*cascade08
“” ”◊*cascade08
◊Ÿ Ÿﬂ*cascade08
ﬂ‡ ‡˘*cascade08
˘˙ ˙˚*cascade08
˚¸ ¸Ä*cascade08
Äå åë*cascade08
ëô ôû*cascade08
û¢ ¢£*cascade08
£• •®*cascade08
®™ ™›*cascade08
›ﬁ ﬁÊ*cascade08
ÊÁ ÁÖ*cascade08
ÖÜ Üå*cascade08
åç çú*cascade08
ú£ £≤*cascade08
≤≥ ≥¥*cascade08
¥µ µ¬*cascade08
¬√ √»*cascade08
»… …È*cascade08
ÈÍ ÍÓ*cascade08
Ó˘ ˘˛*cascade08
˛â âª*cascade08
ª€ €ﬁ*cascade08
ﬁÈ ÈÍ*cascade08
ÍÎ ÎÏ*cascade08
Ïﬂ ﬂ‡*cascade08
‡· ·Ô*cascade08
Ô Æ	*cascade08
Æ	Ø	 Ø	±	*cascade08
±	≤	 ≤	≥	*cascade08
≥	¥	 ¥	Ë	*cascade08
Ë	Î	 Î	–
*cascade08
–
—
 —
ç*cascade08
çè èê*cascade08
êî î•*cascade08
•¶ ¶ó*cascade08
óô ô™*cascade08
™¨ ¨Õ*cascade08
Õœ œ”*cascade08
”‘ ‘ÿ*cascade08
ÿŸ ŸÍ*cascade08
ÍÎ ÎÏ*cascade08
ÏÌ Ì–*cascade08
–Ê ÊÁ*cascade08
ÁÌ Ìß*cascade08
ß∆ ∆Ì*cascade08
ÌÈ 2`file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/test_audio_features.py