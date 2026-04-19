Ú import os
import librosa
import numpy as np
import pandas as pd
import sys

# Add src to path for augmentation
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
try:
    from audio_augmentor import apply_random_augmentations
except ImportError:
    def apply_random_augmentations(data, sr, p=0.5): return data

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "..", "data", "mix")
LUNG_DIR = os.path.join(DATA_DIR, "lung")
CSV_PATH = os.path.join(DATA_DIR, "..", "mix_labels.csv")

SAMPLE_RATE = 22050
N_MELS = 128
MAX_LEN = 128

def extract_features(file_path, augment=False, window_size_sec=2.0, stride_sec=1.0):
    """
    Extracts multiple Mel Spectrogram segments using a sliding window.
    Returns a list of feature maps, each (128, MAX_LEN, 3).
    """
    try:
        y, sr = librosa.load(file_path, sr=SAMPLE_RATE)
        
        # Calculate window and stride in samples
        win_len = int(window_size_sec * sr)
        stride = int(stride_sec * sr)
        
        # If file is shorter than window, pad it
        if len(y) < win_len:
            y = np.pad(y, (0, win_len - len(y)))
            
        segments = []
        for start in range(0, len(y) - win_len + 1, stride):
            y_seg = y[start:start + win_len]
            
            if augment:
                y_seg = apply_random_augmentations(y_seg, sr, p=0.6)
                
            mel = librosa.feature.melspectrogram(
                y=y_seg, sr=sr, n_mels=N_MELS, n_fft=1024, hop_length=512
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
                
            segments.append(features)

        return segments
    except Exception as e:
        print(f"Error processing {file_path}: {e}")
        return []


def load_lung_data(verbose=True, augment_normal_factor=1):
    """
    Loads lung data using windowed segmentation.
    """
    X, y = [], []

    if os.path.exists(CSV_PATH):
        if verbose: print(f"Loading lung labels from {CSV_PATH} with windowing...")
        df = pd.read_csv(CSV_PATH)
        
        for _, row in df.iterrows():
            file_id = str(row["Lung Sound ID"]).strip()
            label_text = str(row["Lung Sound Type"]).strip()
            
            file_name = f"{file_id}.wav"
            file_path = os.path.join(LUNG_DIR, file_name)
            
            if os.path.exists(file_path):
                label = 0 if label_text.lower() == "normal" else 1
                
                # Extract multiple segments (2s windows, 1s stride)
                segments = extract_features(file_path, augment=False)
                
                for seg in segments:
                    X.append(seg)
                    y.append(label)
                    
                # Augment normal class if needed
                if label == 0:
                    for _ in range(augment_normal_factor):
                        aug_segments = extract_features(file_path, augment=True)
                        for seg in aug_segments:
                            X.append(seg)
                            y.append(label)
    else:
        if verbose: print(f"ERROR: Labels file not found at {CSV_PATH}")

    X = np.array(X)
    y = np.array(y)

    if verbose:
        print(f"âœ… Lung Dataset Loaded. Total Segments: {len(X)}")
        unique, counts = np.unique(y, return_counts=True)
        print(f"   Distribution (0=Normal, 1=Abnormal): {dict(zip(unique, counts))}")
    
    return X, y

if __name__ == "__main__":
    X, y = load_lung_data()
/ /D*cascade08DÌ*cascade08
Ì½ ½Á*cascade08
Áà àä*cascade08
äè èë*cascade08
ëì ìð*cascade08
ð‹ ‹•*cascade08
•– –Ÿ*cascade08
ŸÃ ÃÆ*cascade08
Æ÷ ÷†*cascade08†«*cascade08
«³ ³Å *cascade08ÅÎ*cascade08ÎÞ *cascade08Þß*cascade08ßà *cascade08àä*cascade08äå *cascade08åæ*cascade08æç *cascade08çì*cascade08ìî *cascade08îð*cascade08ðñ *cascade08ñö*cascade08ö÷ *cascade08÷ý*cascade08ý„ *cascade08„…*cascade08…† *cascade08†‹*cascade08‹Œ *cascade08Œ*cascade08Ž *cascade08Ž’*cascade08’“ *cascade08“•*cascade08•– *cascade08–—*cascade08—˜ *cascade08˜›*cascade08›ž *cascade08žŸ*cascade08Ÿ  *cascade08 ¡*cascade08¡¢ *cascade08¢£*cascade08£¤ *cascade08¤¥*cascade08¥¦ *cascade08¦¨*cascade08¨ª *cascade08ª­*cascade08­¯ *cascade08¯¶*cascade08¶¸ *cascade08¸¹*cascade08¹º *cascade08º»*cascade08»Ê *cascade08ÊØ*cascade08
Ø‰ ‰*cascade08
‘ ‘› *cascade08›Ð
*cascade08Ð
é
 *cascade08é
í
*cascade08í
î
 *cascade08î
ò
*cascade08ò
‘ *cascade08‘•*cascade08•¯ *cascade08¯³*cascade08³µ *cascade08µ¹*cascade08¹Á *cascade08
Áè èê*cascade08
êö öø*cascade08øû *cascade08ûÿ*cascade08ÿ€ *cascade08
€· ·»*cascade08»¿*cascade08
¿Â ÂÄ*cascade08
ÄÈ ÈÌ*cascade08ÌÎ*cascade08
Î€ €„*cascade08„ˆ*cascade08
ˆŒ Œ· *cascade08·»*cascade08»Ä *cascade08
ÄÅ ÅË*cascade08
ËÌ Ìã*cascade08ãä*cascade08
äå åì *cascade08ìï*cascade08ïŽ *cascade08
Ž• •« *cascade08«¯*cascade08¯Â *cascade08ÂÃ*cascade08ÃÉ *cascade08ÉÍ*cascade08Í *cascade08“*cascade08“¦ *cascade08
¦Ä ÄÈ*cascade08ÈÌ*cascade08
ÌÜ ÜÝ*cascade08
ÝÞ Þä*cascade08
äï ïó*cascade08ó÷*cascade08
÷ÿ ÿ€*cascade08
€ ‡*cascade08
‡‘ ‘—*cascade08
—˜ ˜™*cascade08
™¨ ¨¯*cascade08
¯´ ´¸*cascade08
¸¼ ¼À*cascade08
ÀÇ ÇË*cascade08
ËÓ Ó×*cascade08×Ý*cascade08
ÝÞ Þß*cascade08
ßâ âã*cascade08
ãä äê*cascade08
êö öù*cascade08
ùü üˆ*cascade08ˆŒ*cascade08
ŒŽ Ž’*cascade08
’– –ž*cascade08
žŸ Ÿ *cascade08
 ¡ ¡§*cascade08
§¨ ¨ª*cascade08ª°*cascade08
°± ±Í*cascade08ÍÎ*cascade08
ÎÐ Ð° *cascade08°²*cascade08²´ *cascade08
´¶ ¶Ë *cascade08Ë×*cascade08×ð*cascade08ðò *cascade08ò’ *cascade08’”*cascade08”• *cascade08•–*cascade08–— *cascade08—™*cascade08™š *cascade08š*cascade08ž *cascade08žŸ*cascade08Ÿ¢ *cascade08¢¥*cascade08¥© *cascade08©¬*cascade08¬¶ *cascade08¶¼ *cascade08
¼Í ÍÑ*cascade08ÑÓ*cascade08
ÓÔ Ôê*cascade08
êë ëï *cascade08ïñ*cascade08ñõ *cascade08õö *cascade08ö‚*cascade08‚ƒ *cascade08ƒ” *cascade08”™*cascade08™› *cascade08
›œ œ *cascade08
 ¡ ¡® *cascade08®½*cascade08½È *cascade08ÈÌ*cascade08ÌÎ *cascade08
ÎÑ Ñæ*cascade08
æè èé*cascade08éí *cascade08íð*cascade08ðò *cascade08òö*cascade08öú *cascade08
úþ þ„*cascade08
„ˆ ˆŠ*cascade08
Š *cascade08
 “*cascade08
“˜ ˜œ*cascade08
œ   £*cascade08
£¥ ¥¦*cascade08
¦¨ ¨°*cascade08
°² ²¿*cascade08
¿Á ÁÈ*cascade08
ÈÉ ÉË*cascade08
ËÌ ÌÍ*cascade08
ÍÑ ÑÔ*cascade08
ÔÜ ÜÝ*cascade08ÝÞ*cascade08
Þß ßà*cascade08
àá áû*cascade08
ûý ý*cascade08
‚ ‚‡*cascade08
‡‰ ‰— *cascade08—›*cascade08› *cascade08Ÿ*cascade08Ÿ§ *cascade08§©*cascade08©¯ *cascade08
¯° °¼*cascade08
¼½ ½Ç *cascade08ÇË*cascade08ËÓ *cascade08
ÓÔ ÔÖ*cascade08
Ö× ×Ù*cascade08
ÙÛ Ûß*cascade08
ßì ìð*cascade08
ð÷ ÷ÿ*cascade08
ÿ‚ ‚ƒ*cascade08
ƒ‹ ‹Ž*cascade08
Ž ”*cascade08
”— —š*cascade08
š ž*cascade08
ž¢ ¢©*cascade08
©¬ ¬¯*cascade08
¯° °²*cascade08
²³ ³·*cascade08
·» »¾*cascade08
¾Â ÂÇ*cascade08ÇË*cascade08Ë×*cascade08×Ø *cascade08Øç*cascade08çè *cascade08èï*cascade08ïð *cascade08ðó*cascade08óõ *cascade08õö*cascade08ö÷ *cascade08÷ù*cascade08ùú *cascade08ú§*cascade08§¨ *cascade08¨«*cascade08«¬ *cascade08¬°*cascade08°³ *cascade08³Ô*cascade08Ôæ *cascade08æç*cascade08çè *cascade08èê*cascade08êë *cascade08ëí*cascade08íî *cascade08
îï ïù*cascade08
ùû ûþ*cascade08
þ ƒ*cascade08
ƒ„ „‰*cascade08
‰‹ ‹š*cascade08
š› › *cascade08 *cascade08 ¬ *cascade08¬­*cascade08
­¯ ¯·*cascade08
·¿ ¿Â*cascade08ÂÃ *cascade08ÃÄ*cascade08ÄÅ *cascade08ÅÆ*cascade08ÆÈ *cascade08ÈÉ*cascade08ÉÊ *cascade08ÊË*cascade08ËÌ *cascade08ÌÍ*cascade08ÍÏ *cascade08ÏÑ*cascade08ÑÒ *cascade08ÒÓ*cascade08Óé *cascade08
éò òó*cascade08
óô ôõ*cascade08õø *cascade08øú*cascade08úŠ *cascade08ŠŒ*cascade08Œ¹*cascade08¹¼ *cascade08¼¾ *cascade08¾Ä *cascade08ÄÆ *cascade08ÆÍ*cascade08ÍÓ *cascade08Óã*cascade08ãå *cascade08åè *cascade08èõ *cascade08õø*cascade08øþ *cascade08þÿ*cascade08ÿ‚ *cascade08‚…*cascade08…™ *cascade08™š *cascade08šœ*cascade08œ *cascade08£*cascade08£¤ *cascade08¤¬*cascade08¬­ *cascade08­µ*cascade08µ· *cascade08·º*cascade08
º» »Ý *cascade08ÝÞ*cascade08Þß *cascade08ßã*cascade08ãä *cascade08äå *cascade08åè *cascade08èë*cascade08ëì *cascade08ìò*cascade08òó *cascade08óû*cascade08ûü *cascade08üƒ*cascade08ƒ„ *cascade08„ˆ*cascade08ˆ‰ *cascade08‰« *cascade08«®*cascade08®¯ *cascade08¯²*cascade08²´ *cascade08´µ*cascade08µº *cascade08º»*cascade08»¼ *cascade08¼¾*cascade08¾¿ *cascade08¿Á *cascade08ÁÂ*cascade08ÂÅ*cascade08Åê *cascade08êì*cascade08ìî *cascade08
îð ðø *cascade08øù*cascade08ùý*cascade08
ý… …‰*cascade08‰Œ*cascade08
Œ• • *cascade08¡*cascade08¡¨ *cascade08¨¬*cascade08¬° *cascade08°¼*cascade08¼ï *cascade08
ïô ôø*cascade08
ø‰ ‰*cascade08
   ¤*cascade08¤¹*cascade08
¹¿ ¿À*cascade08
ÀÅ ÅÉ*cascade08
ÉÊ ÊË*cascade08
ËÒ ÒÓ*cascade08
ÓØ ØÚ *cascade08Úà*cascade08àâ *cascade08âè*cascade08èë *cascade08ëï*cascade08ïð *cascade08ðñ*cascade08ñò *cascade08
òö öú*cascade08úþ*cascade08þ€*cascade08
€ ‰*cascade08
‰Œ Œ*cascade08
‘ ‘—*cascade08
—˜ ˜š*cascade08
šœ œ¨*cascade08
¨© ©­*cascade08
­± ±µ*cascade08µ¸ *cascade08¸¹ *cascade08
¹¿ ¿À*cascade08
ÀÁ ÁÊ*cascade08ÊË *cascade08ËÏ*cascade08
ÏÐ ÐÕ*cascade08ÕÚ*cascade08ÚÛ*cascade08
ÛÜ Üä*cascade08
äæ æç*cascade08
çé éñ*cascade08
ñó óú*cascade08
úû û *cascade08
 ‚  ‚ … *cascade08
… †  † Ú *cascade082`file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/dataset_loader_lung.py