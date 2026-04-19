³import os
import librosa
import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "..", "data", "mix")
MIXED_DIR = os.path.join(DATA_DIR, "mixed")
CSV_PATH = os.path.join(DATA_DIR, "..", "mix_labels.csv")

SAMPLE_RATE = 22050
N_MELS = 128
MAX_LEN = 128

def extract_features(file_path):
    try:
        y, sr = librosa.load(file_path, sr=SAMPLE_RATE)
        mel = librosa.feature.melspectrogram(
            y=y, sr=sr, n_mels=N_MELS, n_fft=1024, hop_length=512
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
        print(f"Error processing {file_path}: {e}")
        return None


def load_mix_data(verbose=True):
    X, y = [], []

    if os.path.exists(CSV_PATH):
        if verbose: print(f"Loading labels from {CSV_PATH}...")
        df = pd.read_csv(CSV_PATH)
        
        for _, row in df.iterrows():
            file_id = str(row["Mixed Sound ID"]).strip()
            heart_type = str(row["Heart Sound Type"]).strip()
            lung_type = str(row["Lung Sound Type"]).strip()
            
            file_name = f"{file_id}.wav"
            file_path = os.path.join(MIXED_DIR, file_name)
            
            if os.path.exists(file_path):
                features = extract_features(file_path)
                if features is not None:
                    X.append(features)
                    # 0 = Normal (Both must be normal), 1 = Abnormal
                    if heart_type.lower() == "normal" and lung_type.lower() == "normal":
                        label = 0
                    else:
                        label = 1
                    y.append(label)
    else:
        if verbose: print(f"ERROR: Labels file not found at {CSV_PATH}")

    X = np.array(X)
    y = np.array(y)

    if verbose:
        print("âœ… Mix dataset loaded")
        # print("X shape:", X.shape)
        # print("y shape:", y.shape)
        # print("Normal samples:", np.sum(y == 0))
        # print("Abnormal samples:", np.sum(y == 1))
    
    return X, y

if __name__ == "__main__":
    X, y = load_mix_data()


__all__ = ["X", "y"]
/ /2*cascade0823 34*cascade0848 8D*cascade08	Dµ µ¸*cascade08
¸¹ ¹º*cascade08
ºÙ ÙÜ*cascade08
ÜÝ ÝÞ*cascade08
Þâ âå*cascade08
åæ æê*cascade08
ê… …*cascade08
 ™*cascade08
™½ ½À*cascade08
Àù ù‡*cascade08
‡¸ ¸¼*cascade08
¼ç çè*cascade08
èð ðó*cascade08
óª ª¬*cascade08
¬° °²*cascade08
²µ µ¹*cascade08
¹ó ó÷*cascade08÷«*cascade08
«¬ ¬²*cascade08
²³ ³Î*cascade08
ÎÏ Ïñ*cascade08
ñø øý*cascade08
ý“ “—*cascade08
—¯ ¯°*cascade08
°± ±·*cascade08
·Â ÂÅ*cascade08
ÅÍ ÍÎ*cascade08ÎÏ*cascade08
ÏÐ ÐÖ*cascade08
Öà àæ*cascade08
æç çè*cascade08
è÷ ÷þ*cascade08
þƒ ƒ†*cascade08
†Š Š‹*cascade08
‹’ ’–*cascade08
–ž ž¤*cascade08
¤¥ ¥¦*cascade08
¦© ©ª*cascade08
ª« «±*cascade08
±½ ½À*cascade08
ÀÃ ÃÏ*cascade08
ÏÑ ÑÕ*cascade08
Õà àæ*cascade08
æç çè*cascade08
èê êÐ	*cascade08
Ð	Ò	 Ò	æ	 *cascade08æ	ò	*cascade08ò	ú	 *cascade08
ú	‹
 ‹

*cascade08
‘
*cascade08
‘
’
 ’
–
*cascade08
–
—
 —
š
*cascade08
š
›
 ›
ª
*cascade08
ª
«
 «
­
*cascade08­
±
*cascade08
±
´
 ´
À
*cascade08À
Â
*cascade08
Â
Ã
 Ã
Å
*cascade08
Å
Æ
 Æ
É
*cascade08
É
Ê
 Ê
Î
*cascade08
Î
Ö
 Ö
×
*cascade08
×
Ù
 Ù
Ú
*cascade08
Ú
Û
 Û
î
 *cascade08î
ð
*cascade08ð
ô
 *cascade08ô
ö
*cascade08
ö
÷
 ÷
ø
*cascade08
ø
ù
 ù
ú
*cascade08
ú
û
 û
ÿ
*cascade08
ÿ
 †*cascade08
†‡ ‡Œ*cascade08
ŒŽ Ž– *cascade08–š*cascade08šœ *cascade08œ*cascade08¡ *cascade08¡¤*cascade08¤¨ *cascade08
¨« «¾*cascade08
¾Â ÂÆ*cascade08
ÆÊ ÊÍ*cascade08
ÍÒ ÒÕ*cascade08
ÕÖ Öâ*cascade08
âã ãê*cascade08
êë ëì*cascade08
ìí íó*cascade08
óô ôö*cascade08
ö÷ ÷„ *cascade08„ˆ*cascade08ˆ• *cascade08
•™ ™š*cascade08
š› ›¨*cascade08
¨© ©­*cascade08
­® ®´*cascade08
´µ µ¸*cascade08
¸» »¾*cascade08
¾Æ ÆÇ*cascade08
ÇÈ ÈÏ*cascade08
ÏÐ ÐØ*cascade08
ØÚ Úê*cascade08
êë ëí*cascade08
íñ ñô*cascade08
ôõ õ€ *cascade08€„*cascade08„† *cascade08†‰*cascade08‰‘ *cascade08‘’*cascade08’Ÿ *cascade08
Ÿ   ©*cascade08
©° °´*cascade08
´Õ Õà*cascade08
àá áâ*cascade08
âã ãè*cascade08
èé éì *cascade08ìî*cascade08îö *cascade08öø*cascade08øú *cascade08úþ*cascade08þ„ *cascade08
„… …˜*cascade08
˜œ œ¡*cascade08
¡¢ ¢£*cascade08
£¥ ¥§*cascade08
§³ ³µ*cascade08
µé éí*cascade08í‡ *cascade08‡ˆ*cascade08ˆ˜ *cascade08˜›*cascade08
›¯ ¯³*cascade08
³¿ ¿õ *cascade08õö*cascade08ö† *cascade08†‰*cascade08‰Ï *cascade08ÏÓ*cascade08Ó‚ *cascade08‚†*cascade08† *cascade08‘*cascade08‘À *cascade08ÀÄ*cascade08
ÄÒ ÒÕ *cascade08ÕÙ*cascade08Ùà *cascade08àä*cascade08äè *cascade08èô*cascade08ô§ *cascade08
§¬ ¬°*cascade08
°Á ÁÅ*cascade08
ÅØ ØÜ*cascade08Üñ*cascade08
ñ’ ’–*cascade08–š*cascade08šœ*cascade08
œ¸ ¸¼*cascade08¼¿ *cascade08¿Á*cascade08ÁÂ *cascade08
ÂÞ Þâ*cascade08âæ*cascade08æè*cascade08
èï ïó*cascade08
óô ôõ*cascade08
õ’ ’–*cascade08–™ *cascade08™›*cascade08›œ *cascade08
œ£ £¥*cascade08
¥¦ ¦«*cascade08
«Æ Æ™*cascade08
™³ 2_file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/dataset_loader_mix.py