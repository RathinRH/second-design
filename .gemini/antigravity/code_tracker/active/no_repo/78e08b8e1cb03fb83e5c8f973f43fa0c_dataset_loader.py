—#import os
import librosa
import numpy as np
import sys

# Add src to path for augmentation
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
try:
    from audio_augmentor import apply_random_augmentations
except ImportError:
    # Fallback if audio_augmentor.py is not yet available or in path
    def apply_random_augmentations(data, sr, p=0.5): return data

# ðŸ”’ Absolute path handling
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "..", "data", "heart")

SAMPLE_RATE = 22050
N_MELS = 128  # Increased from 64
MAX_LEN = 128


def extract_features(file_path, augment=False, window_size_sec=2.0, stride_sec=1.0):
    """
    Extracts multiple Mel Spectrogram segments using a sliding window.
    Returns a list of feature maps, each (128, MAX_LEN, 3).
    """
    try:
        # Load audio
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
            
            # Apply augmentation if requested (Training only)
            if augment:
                y_seg = apply_random_augmentations(y_seg, sr, p=0.6)

            # Mel spectrogram
            mel = librosa.feature.melspectrogram(
                y=y_seg,
                sr=sr,
                n_mels=N_MELS,
                n_fft=1024,
                hop_length=512
            )

            # Convert to log scale
            log_mel = librosa.power_to_db(mel, ref=np.max)

            # Calculate Delta and Delta-Delta
            delta = librosa.feature.delta(log_mel)
            delta2 = librosa.feature.delta(log_mel, order=2)

            # Stack into (128, T, 3)
            features = np.stack([log_mel, delta, delta2], axis=-1)

            # Pad or truncate to fixed MAX_LEN (128)
            # Current T will be ~87 for 2s window (22050*2 / 512)
            if features.shape[1] < MAX_LEN:
                pad_width = MAX_LEN - features.shape[1]
                features = np.pad(features, ((0, 0), (0, pad_width), (0, 0)))
            else:
                features = features[:, :MAX_LEN, :]
                
            segments.append(features)

        return segments
    except Exception as e:
        print(f"Error extracting features from {file_path}: {e}")
        return []

def load_data(verbose=True, augment_normal_factor=1):
    """
    Loads heart data using windowed segmentation.
    This effectively multiplies the dataset size.
    """
    X = []
    y = []

    if verbose:
        print("ðŸ“ Loading heart database with windowing (Road to 90%)...")

    # Load data
    for label, class_name in enumerate(["normal", "abnormal"]):
        class_path = os.path.join(DATA_DIR, class_name)
        
        if not os.path.exists(class_path):
             if verbose: print(f"Warning: {class_path} does not exist.")
             continue

        files = [f for f in os.listdir(class_path) if f.lower().endswith(".wav")]
        
        for file in files:
            file_path = os.path.join(class_path, file)
            
            # Extract multiple segments (2s windows, 1s stride)
            segments = extract_features(file_path, augment=False)
            
            for seg in segments:
                X.append(seg)
                y.append(label)
                
            # Additional augmentation for 'normal' to balance
            if label == 0: # normal
                for _ in range(augment_normal_factor):
                    aug_segments = extract_features(file_path, augment=True)
                    for seg in aug_segments:
                        X.append(seg)
                        y.append(label)

    # Convert to NumPy arrays
    X = np.array(X)
    y = np.array(y)

    if verbose:
        print(f"âœ… Heart Dataset Loaded. Total Segments: {len(X)}")
        unique, counts = np.unique(y, return_counts=True)
        print(f"   Distribution: {dict(zip(['normal', 'abnormal'], counts))}")
    
    return X, y

if __name__ == "__main__":
    X, y = load_data()

/ /ý*cascade08
ý¯ ¯Å*cascade08
ÅÚ Úà *cascade08àú *cascade08ú‰*cascade08‰®*cascade08®¶ *cascade08¶È *cascade08ÈÑ*cascade08Ñá *cascade08áâ*cascade08âã *cascade08ãç*cascade08çè *cascade08èé*cascade08éê *cascade08êï*cascade08ïó *cascade08ó€*cascade08€‡ *cascade08‡ˆ*cascade08ˆ‰ *cascade08‰Ž*cascade08Ž *cascade08*cascade08‘ *cascade08‘•*cascade08•– *cascade08–˜*cascade08˜™ *cascade08™š*cascade08š› *cascade08›ž*cascade08ž¡ *cascade08¡¢*cascade08¢£ *cascade08£¤*cascade08¤¥ *cascade08¥¦*cascade08¦§ *cascade08§¨*cascade08¨© *cascade08©«*cascade08«­ *cascade08­°*cascade08°² *cascade08²¹*cascade08¹» *cascade08»¼*cascade08¼½ *cascade08½¾*cascade08¾Û *cascade08Ûí *cascade08íñ*cascade08ñ¢ *cascade08¢ª*cascade08ª° *cascade08°¶ *cascade08¶ë
*cascade08ë
¤ *cascade08¤¨*cascade08¨Á *cascade08ÁÅ*cascade08ÅÆ *cascade08ÆÊ*cascade08Êé *cascade08éí*cascade08íý *cascade08ýÿ*cascade08ÿ‡ *cascade08‡‰*cascade08‰œ *cascade08œ *cascade08 ¤ *cascade08¤¨*cascade08¨Ï *cascade08ÏÓ*cascade08ÓÛ *cascade08Ûß*cascade08ßâ *cascade08âæ*cascade08æé *cascade08éí*cascade08íï*cascade08ï÷ *cascade08÷ù*cascade08ù *cascade08ƒ*cascade08ƒ‡*cascade08‡ *cascade08‘*cascade08‘¡ *cascade08¡¤*cascade08¤¬ *cascade08¬­*cascade08­±*cascade08±¾ *cascade08¾Â*cascade08ÂÆ*cascade08ÆÞ *cascade08Þâ*cascade08âæ *cascade08æê*cascade08êï *cascade08ïó*cascade08ó÷ *cascade08÷û*cascade08û“ *cascade08“•*cascade08•™*cascade08™ *cascade08Ÿ*cascade08ŸÑ *cascade08ÑÙ *cascade08ÙÝ*cascade08Ý€ *cascade08€„*cascade08„¼ *cascade08¼À*cascade08Àü *cascade08ü€*cascade08€“ *cascade08“”*cascade08”š *cascade08šž*cascade08žä *cascade08äè *cascade08èì*cascade08ì‡ *cascade08‡¨*cascade08¨« *cascade08«×*cascade08×Ù *cascade08ÙÝ*cascade08Ýá *cascade08áå*cascade08åè *cascade08èî*cascade08îï *cascade08ïð*cascade08ð† *cascade08†‡*cascade08‡ *cascade08’*cascade08’–*cascade08–¬ *cascade08¬­*cascade08­® *cascade08®´*cascade08´¿ *cascade08¿Ã*cascade08ÃË *cascade08ËÕ*cascade08ÕÖ *cascade08Ö×*cascade08×á *cascade08áç*cascade08çè *cascade08èé*cascade08é‚ *cascade08‚Š*cascade08ŠŽ *cascade08Ž*cascade08‘*cascade08‘• *cascade08•˜*cascade08˜š*cascade08š¡ *cascade08¡¥*cascade08¥­ *cascade08­²*cascade08²³ *cascade08³¹*cascade08¹¼ *cascade08¼½*cascade08½¾ *cascade08¾Ä*cascade08ÄÐ *cascade08ÐÓ*cascade08ÓÖ *cascade08Öæ*cascade08æè *cascade08èé*cascade08éí *cascade08íð*cascade08ðø*cascade08øù *cascade08ùú*cascade08úû *cascade08û*cascade08‚ *cascade08‚„*cascade08„Š*cascade08Š‹ *cascade08‹Œ*cascade08Œ¨*cascade08¨ª *cascade08ª­*cascade08­® *cascade08®³*cascade08³´ *cascade08´¸*cascade08¸¹ *cascade08¹¼*cascade08¼½ *cascade08½À*cascade08ÀÁ *cascade08ÁÂ*cascade08ÂÃ *cascade08ÃÊ *cascade08ÊÍ*cascade08ÍÎ *cascade08ÎÑ*cascade08ÑÓ *cascade08Óà*cascade08àá *cascade08áã*cascade08ãå *cascade08åè*cascade08èé *cascade08éì*cascade08ìí *cascade08íî*cascade08îð *cascade08ðô*cascade08ôõ *cascade08õ*cascade08‚ *cascade08‚‰*cascade08‰‘ *cascade08‘—*cascade08—˜ *cascade08˜š*cascade08šž *cascade08ž *cascade08 ¢ *cascade08¢¬*cascade08¬³ *cascade08³Ð *cascade08ÐÑ*cascade08ÑÒ *cascade08ÒÙ *cascade08ÙÞ*cascade08Þá *cascade08
áæ æí*cascade08
íó óø*cascade08øù *cascade08ù*cascade08‚ *cascade08‚„*cascade08„‡ *cascade08
‡Š Š‹ *cascade08‹Œ*cascade08
Œ Ž *cascade08Ž‘*cascade08‘’ *cascade08’“ *cascade08“˜*cascade08
˜™ ™š*cascade08š› *cascade08›Ÿ*cascade08
Ÿ   ¥*cascade08
¥¦ ¦¨*cascade08¨© *cascade08©®*cascade08®¯ *cascade08¯°*cascade08°± *cascade08
±´ ´·*cascade08
·¸ ¸¹*cascade08
¹º º½ *cascade08½¾*cascade08
¾¿ ¿À*cascade08ÀÁ *cascade08ÁÈ *cascade08
ÈÉ Éö*cascade08
öø øü*cascade08ü€*cascade08
€Œ Œ*cascade08
‘ ‘” *cascade08”š*cascade08šœ *cascade08
œ ž *cascade08ž¢*cascade08¢£ *cascade08£¬*cascade08¬­ *cascade08­±*cascade08
±² ²³*cascade08
³´ ´Ã*cascade08
ÃÓ ÓÔ*cascade08
ÔÕ Õ×*cascade08
×Ý Ýß*cascade08
ßã ãä*cascade08
äå åæ*cascade08
æè èë*cascade08
ëì ìí*cascade08
íî îï*cascade08
ïô ôö*cascade08
ö÷ ÷ø*cascade08
øý ýÿ*cascade08
ÿ€ €„*cascade08
„† †‡*cascade08
‡ˆ ˆ‰*cascade08
‰‹ ‹Ž*cascade08
Ž “*cascade08
“” ”–*cascade08
–— —˜*cascade08
˜¤ ¤§*cascade08
§¨ ¨¬*cascade08
¬³ ³´*cascade08
´µ µ¸*cascade08
¸¹ ¹À*cascade08
ÀÁ ÁÄ*cascade08
ÄÆ ÆÌ*cascade08
ÌÍ ÍÎ*cascade08
ÎÏ ÏÐ*cascade08
Ðå åç*cascade08
çè èë*cascade08
ëì ìï*cascade08
ïõ õü*cascade08
üþ þ€*cascade08
€– –¢*cascade08¢£*cascade08
£¤ ¤¦*cascade08
¦§ §¬*cascade08
¬° °²*cascade08
²³ ³´*cascade08
´º º»*cascade08
»¼ ¼Â*cascade08
ÂÃ ÃÄ*cascade08
ÄÆ ÆÈ*cascade08
ÈÊ ÊÍ*cascade08
ÍÎ ÎÏ*cascade08
Ï× ×Þ*cascade08
Þà àá*cascade08
áâ âã*cascade08
ãæ æç*cascade08
çì ìð*cascade08
ðõ õ€*cascade08
€ž žŸ *cascade08
Ÿ¼ ¼½*cascade08
½¿ ¿Ã*cascade08
ÃÇ Çé*cascade08
é ž*cascade08
ž© ©¹ *cascade08¹¼*cascade08¼½ *cascade08½Å*cascade08ÅÆ *cascade08ÆÌ*cascade08ÌÍ *cascade08ÍØ*cascade08ØÚ *cascade08Úß*cascade08ßà *cascade08àá*cascade08áâ *cascade08âè*cascade08èé *cascade08éê*cascade08êô *cascade08
ôõ õø*cascade08øù*cascade08
ùú úü*cascade08
üý ýÿ*cascade08
ÿ ¬*cascade08
¬¯ ¯³*cascade08
³» »È*cascade08ÈÊ *cascade08ÊË*cascade08ËÌ *cascade08ÌÎ*cascade08ÎÏ *cascade08ÏÐ*cascade08ÐÒ *cascade08ÒÔ*cascade08ÔÕ *cascade08ÕÙ*cascade08ÙÛ *cascade08ÛÜ*cascade08Üë *cascade08
ëø øù*cascade08
ùú úû*cascade08
ûŠ ŠŽ*cascade08
ŽŸ Ÿ¯*cascade08
¯± ±µ*cascade08µ½*cascade08
½¿ ¿À *cascade08ÀË*cascade08ËÏ *cascade08
ÏÑ ÑÚ*cascade08
ÚÛ ÛÝ*cascade08
ÝÞ Þß*cascade08
ßà àã*cascade08
ãä äê *cascade08
êë ëî *cascade08
îð ðô*cascade08ô„*cascade08
„† †Œ*cascade08
ŒŽ Ž*cascade08
 ‘*cascade08
‘’ ’“*cascade08
“• •™*cascade08™£*cascade08
£¥ ¥§*cascade08
§¨ ¨®*cascade08
®° °³*cascade08
³´ ´É*cascade08
ÉÊ ÊË*cascade08
ËÍ ÍÑ*cascade08
ÑÒ Òå *cascade08åæ*cascade08æç *cascade08çé*cascade08éê *cascade08êì*cascade08ìí *cascade08
íî îô*cascade08
ôõ õö*cascade08
ö÷ ÷ú*cascade08
úû ûÿ*cascade08
ÿ€ €„*cascade08
„… …ˆ*cascade08
ˆ‰ ‰‹*cascade08
‹Œ Œ‘*cascade08
‘’ ’™*cascade08
™› ›Ÿ *cascade08Ÿ¯*cascade08¯° *cascade08°¹*cascade08¹º *cascade08º¾ *cascade08¾¿*cascade08¿À *cascade08ÀÂ*cascade08ÂÅ *cascade08ÅÆ*cascade08ÆÍ *cascade08ÍÑ*cascade08Ñå*cascade08
åæ æç*cascade08
çè èé*cascade08
éê êì*cascade08ìí *cascade08
íð ðó*cascade08ó÷*cascade08÷ø*cascade08ø‡ *cascade08‡ ˆ  *cascade08ˆ ‹ *cascade08
‹ Œ  Œ Ž *cascade08
Ž     *cascade08
 ‘  ‘ ’ *cascade08
’ “  “ ¥ *cascade08
¥ ¦  ¦ § *cascade08
§ ©  © ² *cascade08
² ³  ³ Á *cascade08
Á Â  Â Ê *cascade08
Ê Í  Í Ò *cascade08
Ò Ó  Ó Ù *cascade08
Ù Û  Û á *cascade08
á â  â ä *cascade08
ä æ  æ é *cascade08é ê  *cascade08ê ú *cascade08ú ý  *cascade08ý þ  *cascade08þ ÿ *cascade08
ÿ …! …!†!*cascade08
†!‡! ‡!‹! *cascade08‹!‘!*cascade08‘!’! *cascade08
’!“! “!–!*cascade08
–!—! —!™!*cascade08™!š!*cascade08š! !*cascade08
 !¡! ¡!¤!*cascade08
¤!¥! ¥!¨!*cascade08
¨!©! ©!¯!*cascade08
¯!±! ±!²! *cascade08²!¶!*cascade08¶!·! *cascade08·!¸!*cascade08¸!º!*cascade08
º!½! ½!Á!*cascade08Á!Å!*cascade08Å!Ç!*cascade08
Ç!È! È!Ð!*cascade08
Ð!Ó! Ó!Õ!*cascade08
Õ!Ù! Ù!Ý!*cascade08
Ý!Þ! Þ!ß!*cascade08
ß!á! á!â!*cascade08
â!ã! ã!ð!*cascade08
ð!ñ! ñ!õ!*cascade08
õ!ø! ø!ü!*cascade08ü!ÿ! *cascade08ÿ!€" *cascade08
€"†" †"‡"*cascade08
‡"ˆ" ˆ"‘"*cascade08
‘"’" ’"¥"*cascade08
¥"«" «"­"*cascade08
­"®" ®"¯"*cascade08
¯"°" °"´"*cascade08
´"µ" µ"¶"*cascade08
¶"·" ·"¹"*cascade08
¹"»" »"¾"*cascade08
¾"¿" ¿"À"*cascade08
À"Á" Á"Â"*cascade08
Â"Ã" Ã"Å"*cascade08
Å"É" É"Ò"*cascade08
Ò"Ó" Ó"Ô"*cascade08
Ô"Õ" Õ"Ö"*cascade08
Ö"×" ×"Ø"*cascade08
Ø"Ù" Ù"Û"*cascade08
Û"Ü" Ü"ß"*cascade08
ß"á" á"ä"*cascade08
ä"æ" æ"ç"*cascade08
ç"è" è"ê"*cascade08
ê"î" î"ï"*cascade08
ï"ð" ð"ù"*cascade08
ù"ú" ú"#*cascade08
#…# …#•#*cascade08
•#—# 2[file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/dataset_loader.py