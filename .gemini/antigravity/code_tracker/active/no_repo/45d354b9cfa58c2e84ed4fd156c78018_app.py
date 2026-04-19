»Aimport os
import numpy as np
import librosa
import tensorflow as tf
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# Configuration
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODELS_DIR = os.path.join(BASE_DIR, "..", "models")
UPLOAD_FOLDER = os.path.join(BASE_DIR, "..", "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Audio Parameters
SAMPLE_RATE = 22050
N_MELS = 128
MAX_LEN = 128

# Global model cache
models = {}

def get_model(model_name):
    """Load model from .h5 file using tensorflow"""
    if model_name not in models:
        model_path = os.path.join(MODELS_DIR, f"{model_name}.h5")
        if os.path.exists(model_path):
            print(f"Loading {model_name} from {model_path}...")
            try:
                models[model_name] = tf.keras.models.load_model(model_path)
            except Exception as e:
                print(f"‚ùå Error loading {model_name}: {e}")
                return None
        else:
            print(f"Warning: {model_name} not found at {model_path}")
            return None
    return models[model_name]

# Pre-load models if possible
try:
    print("‚è≥ Loading models...")
    get_model("type_classifier")
    get_model("heart_model")
    get_model("lung_model")
    get_model("mix_model")
    print("‚úÖ Model loading complete.")
except Exception as e:
    print(f"‚ö†Ô∏è Error during initial model loading: {e}")


def preprocess_audio(file_path):
    """
    Extracts multiple overlapping segments from audio.
    Returns shape: (N, 128, 128, 3) where N is number of segments.
    """
    try:
        y, sr = librosa.load(file_path, sr=SAMPLE_RATE)
        
        # Window Parameters (Matches training)
        window_size_sec = 2.0
        stride_sec = 1.0
        win_len = int(window_size_sec * sr)
        stride = int(stride_sec * sr)
        
        # Pad if too short
        if len(y) < win_len:
            y = np.pad(y, (0, win_len - len(y)))
            
        segments = []
        for start in range(0, len(y) - win_len + 1, stride):
            y_seg = y[start:start + win_len]
            
            mel = librosa.feature.melspectrogram(
                y=y_seg, sr=sr, n_mels=N_MELS, n_fft=1024, hop_length=512
            )
            log_mel = librosa.power_to_db(mel, ref=np.max)
            
            delta = librosa.feature.delta(log_mel)
            delta2 = librosa.feature.delta(log_mel, order=2)
            
            features = np.stack([log_mel, delta, delta2], axis=-1)
            
            if features.shape[1] < MAX_LEN:
                pad_width = MAX_LEN - features.shape[1]
                features = np.pad(features, ((0, 0), (0, pad_width), (0, 0)))
            else:
                features = features[:, :MAX_LEN, :]
                
            segments.append(features)
            
        return np.array(segments) # (N, 128, 128, 3)
    except Exception as e:
        print(f"Error processing audio: {e}")
        return None

def get_recommendation(sound_type, condition):
    if sound_type == "Heart":
        if condition == "Normal":
            return "Your heart sounds appear consistent with a healthy heart rhythm. Maintain a heart-healthy lifestyle with regular exercise, a balanced diet low in saturated fats, and stress management."
        else:
            return "Potential abnormalities detected in your heart sounds. This could indicate a murmur or arrhythmia. We strongly recommend consulting a cardiologist for a thorough physical examination and potential ECG/Echocardiogram."
    elif sound_type == "Lung":
        if condition == "Normal":
            return "Your lung sounds appear clear and normal. To maintain lung health, avoid smoking, minimize exposure to pollutants, and practice deep breathing exercises."
        else:
            return "Potential abnormalities detected in your lung sounds (e.g., crackles or wheezing). This could be a sign of respiratory issues such as asthma, bronchitis, or infection. Please consult a pulmonologist or general physician for further evaluation."
    return "Please consult a healthcare professional for advice."

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
    
    file = request.files['file']
    model_type = request.form.get('model_type', 'mix') # Default to mix (smart) if not specified
    
    if file.filename == '':
        return jsonify({"error": "No file selected"}), 400
        
    if file:
        file_path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(file_path)
        
        try:
            # 1. Preprocess
            features = preprocess_audio(file_path)
            if features is None:
                return jsonify({"error": "Could not process audio file"}), 500
            
            diag_model = None
            sound_type = "Unknown"
            type_confidence = 1.0 # Default confidence for manual selection
            
            # Hybrid Logic
            if model_type == 'heart':
                sound_type = "Heart"
                diag_model = get_model("heart_model")
                type_confidence = 1.0
                
            elif model_type == 'lung':
                sound_type = "Lung"
                diag_model = get_model("lung_model")
                type_confidence = 1.0
                
            elif model_type == 'mix':
                # Smart 2-Stage Pipeline (Type -> Diagnosis)
                type_model = get_model("type_classifier")
                if not type_model:
                     return jsonify({"error": "Type classifier model not found."}), 500
                
                # Predict Type on all segments and average
                type_probs = type_model.predict(features) # (N, 2)
                avg_type_probs = np.mean(type_probs, axis=0) # (2,)
                lung_prob = avg_type_probs[1]
                
                if lung_prob < 0.5:
                    sound_type = "Heart"
                    diag_model = get_model("heart_model")
                    type_confidence = float(1 - lung_prob)
                else:
                    sound_type = "Lung"
                    diag_model = get_model("lung_model")
                    type_confidence = float(lung_prob)
            
            else:
                return jsonify({"error": "Invalid model type selected."}), 400

            # Fallback if mix model requested specifically but logic decided otherwise?
            # Actually, user might want "mix_model" (General Anomaly Detection)
            # The original logic used Type -> Specific Model. Keeping that logic.
            
            if not diag_model:
                return jsonify({"error": f"Model for {sound_type} not found."}), 500

            # 3. Diagnose (Normal vs Abnormal)
            # Predict on all segments and average
            diag_probs = diag_model.predict(features) # (N, 2)
            avg_diag_probs = np.mean(diag_probs, axis=0) # (2,)
            res_idx = np.argmax(avg_diag_probs)
            confidence = float(avg_diag_probs[res_idx])
            
            condition = "Abnormal" if res_idx == 1 else "Normal"
                
            # 4. Recommendation
            rec = get_recommendation(sound_type, condition)
            
            result_data = {
                "type": sound_type,
                "type_confidence": type_confidence,
                "condition": condition,
                "confidence": confidence,
                "recommendation": rec,
                "input_mode": model_type 
            }
            
            print(f"Ensemble Analysis ({model_type}, {len(features)} segments): {result_data}")
            return jsonify(result_data)

        except Exception as e:
            print(f"Prediction Error: {e}")
            return jsonify({"error": str(e)}), 500
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

if __name__ == '__main__':
    app.run(debug=True, port=5000, use_reloader=False)
*cascade08& *cascade08&**cascade08*, *cascade08,-*cascade08-6 *cascade0868*cascade088< *cascade08<=*cascade08=? *cascade08?A*cascade08AB *cascade08BD*cascade08DE *cascade08EF*cascade08FH *cascade08HÑ *cascade08Ñ¥ *cascade08¥∑*cascade08∑Ì *cascade08ÌÉ *cascade08Éè *cascade08èñ*cascade08ñö *cascade08öõ *cascade08õú *cascade08úü*cascade08ü† *cascade08†£ *cascade08£•*cascade08•¶ *cascade08¶™*cascade08™´ *cascade08´∞*cascade08∞± *cascade08±µ*cascade08µ∂ *cascade08∂∏*cascade08∏π *cascade08πª*cascade08ª¿ *cascade08¿√ *cascade08√ƒ*cascade08ƒÕ *cascade08Õ–*cascade08–‚ *cascade08‚„ *cascade08„ô *cascade08ôú*cascade08úü *cascade08ü°*cascade08°´ *cascade08´≠ *cascade08≠’ *cascade08’⁄*cascade08⁄€ *cascade08€›*cascade08›ﬁ *cascade08ﬁÊ*cascade08ÊÁ *cascade08ÁË*cascade08ËÈ *cascade08ÈÎ*cascade08ÎÏ *cascade08Ï*cascade08Ò *cascade08ÒÛ*cascade08ÛÙ *cascade08Ùå*cascade08åé *cascade08éî*cascade08îö *cascade08ö¨*cascade08¨Æ *cascade08Æ∞*cascade08∞Ω *cascade08Ω¿*cascade08¿≈ *cascade08≈œ*cascade08œ– *cascade08–“*cascade08“” *cascade08”‘*cascade08‘’ *cascade08’Ÿ *cascade08Ÿﬂ*cascade08ﬂ‡*cascade08‡Â *cascade08Â¶*cascade08¶ß *cascade08ßº*cascade08º¬ *cascade08¬√*cascade08√ƒ *cascade08ƒÕ*cascade08Õ– *cascade08–‘*cascade08‘ÿ *cascade08ÿ‡ *cascade08‡·*cascade08·‚ *cascade08‚Í*cascade08ÍÒ *cascade08Ò¸*cascade08¸‡ *cascade08‡Ù *cascade08Ù˝ *cascade08˝ 	*cascade08 	’	 *cascade08’	Ÿ	 *cascade08Ÿ	Ë	 *cascade08Ë	Ï	*cascade08Ï	Ü
 *cascade08Ü
ä
*cascade08ä
°
 *cascade08°
£
 *cascade08£
ø
*cascade08ø
ø *cascade08øÂ *cascade08Â˘ *cascade08˘˙*cascade08˙˚ *cascade08˚˝*cascade08˝˛ *cascade08˛Ä*cascade08ÄÅ *cascade08ÅÇ*cascade08ÇÉ *cascade08ÉÑ*cascade08ÑÖ *cascade08Öá*cascade08áà *cascade08àä *cascade08äè*cascade08èê *cascade08êë*cascade08ëí *cascade08íî*cascade08îï *cascade08ïñ*cascade08ñó *cascade08óò*cascade08òô *cascade08ôö *cascade08öõ*cascade08õú *cascade08úù*cascade08ùû *cascade08û°*cascade08°¢ *cascade08¢§*cascade08§™ *cascade08™¨*cascade08¨Æ *cascade08Æ±*cascade08±∫ *cascade08∫ª*cascade08ªΩ *cascade08Ω¿*cascade08¿¬ *cascade08¬ƒ *cascade08ƒ« *cascade08«»*cascade08»… *cascade08…Ë*cascade08ËÛ *cascade08Û  *cascade08 ◊*cascade08◊ÿ *cascade08ÿŸ*cascade08Ÿ⁄ *cascade08⁄ﬁ*cascade08ﬁﬂ *cascade08ﬂ‡*cascade08‡· *cascade08·Â*cascade08ÂÊ *cascade08Ê*cascade08Ò *cascade08Òü*cascade08ü† *cascade08†µ*cascade08µ∂ *cascade08∂∏*cascade08∏π *cascade08πÃ*cascade08ÃŒ *cascade08Œﬂ*cascade08ﬂ· *cascade08·ô*cascade08ôö *cascade08öã*cascade08ãå *cascade08å¢*cascade08¢£ *cascade08£¶*cascade08¶ß *cascade08ß‘*cascade08‘÷ *cascade08÷ñ*cascade08ñ≈ *cascade08≈»*cascade08»‘ *cascade08‘’*cascade08’ÿ *cascade08ÿ‹*cascade08‹ú *cascade08úù*cascade08ùß *cascade08ß€ *cascade08€È *cascade08ÈÏ*cascade08ÏÙ *cascade08Ùı*cascade08ıù *cascade08ù°*cascade08°È *cascade08ÈÌ*cascade08Ì≠ *cascade08≠π *cascade08πª*cascade08ªø *cascade08ø  *cascade08 –*cascade08–— *cascade08—“*cascade08“Ë *cascade08ËÏ*cascade08Ïé *cascade08éî*cascade08îï *cascade08ïñ*cascade08ñ° *cascade08°•*cascade08•± *cascade08±∑*cascade08∑∏ *cascade08∏π*cascade08π√ *cascade08√ƒ*cascade08ƒ≈ *cascade08≈À*cascade08À‰ *cascade08‰Ï*cascade08Ï¯ *cascade08¯¸*cascade08¸É *cascade08Éá*cascade08áì *cascade08ìô*cascade08ôö *cascade08öõ*cascade08õû *cascade08û§*cascade08§• *cascade08•¶*cascade08¶≤ *cascade08≤µ*cascade08µƒ *cascade08ƒ»*cascade08»  *cascade08 À*cascade08À‘ *cascade08‘’ *cascade08’÷ *cascade08÷Ÿ*cascade08Ÿ⁄ *cascade08⁄‹ *cascade08‹›*cascade08›ﬁ *cascade08ﬁ„*cascade08„‰ *cascade08‰Â*cascade08ÂÊ *cascade08ÊÏ*cascade08ÏÌ *cascade08ÌÓ*cascade08ÓÒ*cascade08ÒÛ *cascade08ÛÙ *cascade08Ùı*cascade08ıé *cascade08éë*cascade08ëí *cascade08íì*cascade08ìî *cascade08îò*cascade08òô *cascade08ôû*cascade08ûü*cascade08ü≥*cascade08≥ó *cascade08óß!*cascade08ß!π# *cascade08π#õ$*cascade08õ$˛% *cascade08˛%ê&*cascade08ê&í& *cascade08í&î&*cascade08î&ï& *cascade08ï&ö&*cascade08ö&õ& *cascade08õ&ú&*cascade08ú&ù& *cascade08ù&ü&*cascade08ü&©& *cascade08©&≥&*cascade08≥&¥& *cascade08¥&µ&*cascade08µ&∏& *cascade08∏&ø&*cascade08ø&¿& *cascade08¿&¬&*cascade08¬&√& *cascade08√&«&*cascade08«&»& *cascade08»&À&*cascade08À&œ& *cascade08œ&“&*cascade08“&’& *cascade08’&Ÿ&*cascade08Ÿ&‰& *cascade08‰&Á&*cascade08Á&Ë& *cascade08Ë&Ô&*cascade08Ô&& *cascade08&Ò&*cascade08Ò&Ú& *cascade08Ú&Û&*cascade08Û&˜& *cascade08˜&˚&*cascade08˚&°' *cascade08°'¢'*cascade08¢'£' *cascade08£'§'*cascade08§'´' *cascade08´'≠'*cascade08≠'Æ' *cascade08Æ'Ø'*cascade08Ø'∞' *cascade08∞'±'*cascade08±'¥' *cascade08¥'∂'*cascade08∂'∑' *cascade08∑'∏'*cascade08∏'ª' *cascade08ª'Ω'*cascade08Ω'’' *cascade08’'◊'*cascade08◊'ﬂ' *cascade08ﬂ'·'*cascade08·'˝'*cascade08˝'˛' *cascade08˛'ˇ'*cascade08ˇ'Ä( *cascade08Ä(Ü(*cascade08Ü(á( *cascade08á(â(*cascade08â(ä( *cascade08ä(ã( *cascade08ã(å(*cascade08å(ç( *cascade08ç(¡(*cascade08¡(¬( *cascade08¬(‘(*cascade08‘(’( *cascade08’(⁄(*cascade08⁄(€( *cascade08€(õ)*cascade08õ)ù) *cascade08ù)•)*cascade08•)¶) *cascade08¶)ø)*cascade08ø)¿) *cascade08¿)Õ)*cascade08Õ)Œ) *cascade08Œ)œ) *cascade08œ)—) *cascade08—)‘)*cascade08‘)◊) *cascade08◊)ÿ) *cascade08ÿ)Ÿ) *cascade08Ÿ)„)*cascade08„)‰) *cascade08‰)Ñ+*cascade08Ñ+Ö+ *cascade08Ö+é+*cascade08é+è+ *cascade08è+í+*cascade08í+ñ+ *cascade08ñ+Ã+*cascade08Ã+Õ+ *cascade08Õ+œ+ *cascade08œ+◊, *cascade08◊,Î,*cascade08Î,Ò, *cascade08Ò,Û,*cascade08Û,˚, *cascade08˚,Ä-*cascade08Ä-Å- *cascade08Å-Ö-*cascade08Ö-Ü- *cascade08Ü-á-*cascade08á-ä- *cascade08ä-ó-*cascade08ó-ô- *cascade08ô-ö-*cascade08ö-õ- *cascade08õ-ù-*cascade08ù-£- *cascade08£-•-*cascade08•-®- *cascade08®-¨-*cascade08¨-¥- *cascade08¥-∏-*cascade08∏-ª- *cascade08ª-Ω-*cascade08Ω-ø- *cascade08ø-≈-*cascade08≈-∆- *cascade08∆-«-*cascade08«-»- *cascade08»-…-*cascade08…-Ã- *cascade08Ã-–-*cascade08–-’-*cascade08’-˚- *cascade08˚-Å.*cascade08Å.Ç. *cascade08Ç.ç.*cascade08ç.é. *cascade08é.ê.*cascade08ê.ï. *cascade08ï.ñ.*cascade08ñ.ò. *cascade08ò.ô.*cascade08ô.ö. *cascade08ö.õ.*cascade08õ.±. *cascade08±.µ.*cascade08µ.∑. *cascade08∑.∫.*cascade08∫.∆. *cascade08∆.«.*cascade08«.œ.*cascade08œ.–. *cascade08–.“.*cascade08“.’. *cascade08’.÷. *cascade08÷.·.*cascade08·.‚. *cascade08‚.„.*cascade08„.‰. *cascade08‰.Â.*cascade08Â.Ê. *cascade08Ê.Á.*cascade08Á.Ë. *cascade08Ë.Ô.*cascade08Ô.. *cascade08.Ò.*cascade08Ò.É/ *cascade08É/Ü/*cascade08Ü/á/ *cascade08á/â/*cascade08â/ä/ *cascade08ä/å/*cascade08å/é/ *cascade08é/ï/*cascade08ï/õ/ *cascade08õ/¢/ *cascade08¢/§/*cascade08§/•/ *cascade08•/¶/*cascade08¶/©/ *cascade08©/™/*cascade08™/´/ *cascade08´/¨/*cascade08¨/≠/ *cascade08≠/±/*cascade08±/≥/ *cascade08≥/µ/*cascade08µ/«/ *cascade08«/À/*cascade08À/’/ *cascade08’/ÿ/ *cascade08ÿ/‡/*cascade08‡/Â/*cascade08Â/Á/ *cascade08Á/Ï/*cascade08Ï/Ì/ *cascade08Ì/Ô/*cascade08Ô// *cascade08/Ò/*cascade08Ò/Ú/ *cascade08Ú/˙/*cascade08˙/Ñ0 *cascade08Ñ0Ü0*cascade08Ü0à0 *cascade08à0å0*cascade08å0ï0*cascade08ï0ñ0 *cascade08ñ0ó0 *cascade08ó0ò0 *cascade08ò0ú0*cascade08ú0ü0 *cascade08ü0†0 *cascade08†0¢0*cascade08¢0£0 *cascade08£0ß0*cascade08ß0®0 *cascade08®0ª0*cascade08ª0Ω0 *cascade08Ω0ø0*cascade08ø0¡0*cascade08¡0…0 *cascade08…0À0 *cascade08À0Õ0*cascade08Õ0–0 *cascade08–0‘0*cascade08‘0◊0 *cascade08◊0Ÿ0*cascade08Ÿ0‡0 *cascade08‡0‚0 *cascade08‚0Ê0*cascade08Ê0Ó0 *cascade08Ó00*cascade080Ò0 *cascade08Ò0ˆ0*cascade08ˆ0˜0 *cascade08˜0¯0*cascade08¯0˘0 *cascade08˘0¸0*cascade08¸0˝0 *cascade08˝0Ä1*cascade08Ä1Å1 *cascade08Å1Ü1*cascade08Ü1á1 *cascade08á1å1 *cascade08å1ç1*cascade08ç1ú1 *cascade08ú1ù1 *cascade08ù1†1*cascade08†1°1*cascade08°1¢1 *cascade08¢1£1*cascade08£1§1 *cascade08§1•1*cascade08•1®1 *cascade08®1™1*cascade08™1´1 *cascade08´1Ø1*cascade08Ø1∞1 *cascade08∞1≤1*cascade08≤1≥1 *cascade08≥1∫1*cascade08∫1º1 *cascade08º1æ1*cascade08æ1ø1 *cascade08ø1¬1*cascade08¬1√1 *cascade08√1ƒ1*cascade08ƒ1œ1 *cascade08œ1—1*cascade08—1“1 *cascade08“1”1 *cascade08”1˜1 *cascade08˜1˚1*cascade08˚1˛1 *cascade08˛1Ä2*cascade08Ä2ì2 *cascade08ì2ñ2 *cascade08ñ2ó2 *cascade08ó2ö2 *cascade08ö2õ2*cascade08õ2§2 *cascade08§2•2 *cascade08•2´2 *cascade08´2Æ2*cascade08Æ2±2 *cascade08±2≥2 *cascade08≥2¥2*cascade08¥2µ2 *cascade08µ2∑2*cascade08∑2π2 *cascade08π2∫2*cascade08∫2ª2 *cascade08ª2√2*cascade08√2«2*cascade08«2…2 *cascade08…2Ÿ2*cascade08Ÿ2⁄2 *cascade08⁄2‡2*cascade08‡2‚2 *cascade08‚2È2*cascade08È2Í2 *cascade08Í2Ï2*cascade08Ï2Ì2 *cascade08Ì2Ô2*cascade08Ô22 *cascade082Ù2*cascade08Ù2˘2 *cascade08˘2˚2*cascade08˚2â3 *cascade08â3©3 *cascade08©3≠3*cascade08≠3∞3 *cascade08∞3≤3*cascade08≤3¶4 *cascade08¶4®4 *cascade08®4©4*cascade08©4≤4 *cascade08≤4≥4*cascade08≥4¥4 *cascade08¥4ø6*cascade08ø6¡6*cascade08¡6ƒ6 *cascade08ƒ6≈6*cascade08≈6«6 *cascade08«6»6*cascade08»6…6 *cascade08…6Õ6*cascade08Õ6Œ6 *cascade08Œ6—6*cascade08—6€6 *cascade08€6›6*cascade08›6ﬁ6 *cascade08ﬁ6Ê6*cascade08Ê6Á6 *cascade08Á6Ë6*cascade08Ë6Í6 *cascade08Í6Ò6*cascade08Ò6Ú6 *cascade08Ú6Ù6*cascade08Ù6ı6 *cascade08ı6˙6*cascade08˙6¸6 *cascade08¸6ˇ6*cascade08ˇ6Ä7 *cascade08Ä7Ç7*cascade08Ç7Ñ7 *cascade08Ñ7Ö7*cascade08Ö7á7 *cascade08á7©7*cascade08©7´7 *cascade08´7Æ7*cascade08Æ7∂7 *cascade08∂7∑7*cascade08∑7π7 *cascade08π7ª7*cascade08ª7º7 *cascade08º7º7*cascade08º7∆7*cascade08∆7Õ7 *cascade08Õ7–7*cascade08–7ÿ7 *cascade08ÿ7Ÿ7*cascade08Ÿ7Á7 *cascade08Á7È7 *cascade08È7Í7*cascade08Í7Î7 *cascade08Î7Ï7*cascade08Ï7Ì7 *cascade08Ì77*cascade087Ú7 *cascade08Ú7Û7*cascade08Û7ˆ7 *cascade08ˆ7˜7*cascade08˜7¯7 *cascade08¯7˘7*cascade08˘7˙7 *cascade08˙7˚7*cascade08˚7˝7 *cascade08˝7˛7*cascade08˛7Ç8 *cascade08Ç8Ñ8*cascade08Ñ8Ö8 *cascade08Ö8à8*cascade08à8ä8 *cascade08ä8å8*cascade08å8ö8 *cascade08ö8†8*cascade08†8°8 *cascade08°8§8*cascade08§8ß8 *cascade08ß8≠8*cascade08≠8Æ8 *cascade08Æ8≤8*cascade08≤8π8 *cascade08π8√8*cascade08√8Ã8*cascade08Ã8÷8 *cascade08÷8⁄8*cascade08⁄8€8 *cascade08€8‡8*cascade08‡8·8 *cascade08·8‚8*cascade08‚8Á8 *cascade08Á8Ë8*cascade08Ë8Î8 *cascade08Î8Û8*cascade08Û8˝8 *cascade08˝8˛8*cascade08˛8ˇ8 *cascade08ˇ8Ü9*cascade08Ü9á9 *cascade08á9à9*cascade08à9â9 *cascade08â9â9*cascade08â9ç9*cascade08ç9è9 *cascade08è9ì9*cascade08ì9õ9 *cascade08õ9ü9*cascade08ü9†9 *cascade08†9¢9*cascade08¢9£9 *cascade08£9•9*cascade08•9¶9 *cascade08¶9©9*cascade08©9™9 *cascade08™9´9*cascade08´9≠9 *cascade08≠9≤9*cascade08≤9≥9 *cascade08≥9µ9 *cascade08µ9∫9*cascade08∫9ª9 *cascade08ª9º9 *cascade08º9æ9*cascade08æ9¿9 *cascade08¿9…9 *cascade08…9Ã9*cascade08Ã9Ÿ9 *cascade08Ÿ9€9*cascade08€9‹9 *cascade08‹9‡9 *cascade08‡9Â9*cascade08Â9Ê9 *cascade08Ê9Á9*cascade08Á9È9 *cascade08È9Í9 *cascade08Í9Ï9*cascade08Ï9ˆ9*cascade08ˆ9˜9 *cascade08˜9˘9 *cascade08˘9˝9*cascade08˝9è: *cascade08è:ò:*cascade08ò:ô: *cascade08ô:ú:*cascade08ú:†: *cascade08†:£:*cascade08£:©: *cascade08©:™: *cascade08™:¨:*cascade08¨:≠: *cascade08≠:±:*cascade08±:≥: *cascade08≥:¥:*cascade08¥:µ: *cascade08µ:∂:*cascade08∂:∏: *cascade08∏:∫: *cascade08∫:æ:*cascade08æ:ø: *cascade08ø:¡:*cascade08¡:∆: *cascade08∆:«:*cascade08«:…: *cascade08…:Õ:*cascade08Õ:€: *cascade08€:Ä;*cascade08Ä;ä; *cascade08ä;ê;*cascade08ê;ë; *cascade08ë;í;*cascade08í;ì; *cascade08ì;ô;*cascade08ô;ö; *cascade08ö;°;*cascade08°;£; *cascade08£;§;*cascade08§;•; *cascade08•;®;*cascade08®;©; *cascade08©;∑;*cascade08∑;≈; *cascade08≈;”;*cascade08”;Ÿ; *cascade08Ÿ;˘;*cascade08˘;¸; *cascade08¸;±< *cascade08±<≤<*cascade08≤<≥<*cascade08≥<µ< *cascade08µ<∑<*cascade08∑<∏< *cascade08∏<∫<*cascade08∫<ª< *cascade08ª< < *cascade08 <˜<*cascade08˜<í= *cascade08í=ì=*cascade08ì=ü= *cascade08ü=¢=*cascade08¢=£= *cascade08£=≠=*cascade08≠=Æ= *cascade08Æ=µ=*cascade08µ=∂= *cascade08∂=∑= *cascade08∑=„= *cascade08„=ï> *cascade08ï>ñ> *cascade08ñ>ü>*cascade08ü>ß>*cascade08ß>µ> *cascade08µ>œ>*cascade08œ>–> *cascade08–>“> *cascade08“>‘>*cascade08‘>’> *cascade08’>◊>*cascade08◊>ÿ> *cascade08ÿ>Ÿ>*cascade08Ÿ>⁄> *cascade08⁄>‹>*cascade08‹>›> *cascade08›>¸>*cascade08¸>˝> *cascade08˝>ö?*cascade08ö?õ? *cascade08õ?†?*cascade08†?°? *cascade08°?¨?*cascade08¨?∂? *cascade08∂?÷?*cascade08÷?◊? *cascade08◊?Ô@*cascade08Ô@±A *cascade08±A≈A*cascade08≈A»A *cascade082Pfile:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/app.py