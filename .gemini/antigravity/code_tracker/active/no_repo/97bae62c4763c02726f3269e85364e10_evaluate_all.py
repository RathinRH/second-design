è
import os
import sys
import joblib
import json
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model
from sklearn.metrics import classification_report, accuracy_score, precision_recall_fscore_support

# Add src to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import loaders
from dataset_loader import load_data
from dataset_loader_lung import load_lung_data
from dataset_loader_type import load_type_data

def evaluate_model(name, load_func, model_path_pkl, model_path_h5):
    print(f"Evaluating {name}...")
    try:
        X, y = load_func()
        if len(X) == 0:
            return {"error": "No data"}
        
        model = None
        is_keras = False

        # Try loading Keras model first
        if os.path.exists(model_path_h5):
            print(f"Loading Keras model: {model_path_h5}")
            model = load_model(model_path_h5)
            is_keras = True
        elif os.path.exists(model_path_pkl):
            print(f"Loading PKL model: {model_path_pkl}")
            model = joblib.load(model_path_pkl)
        else:
            return {"error": "Model not found"}
        
        # No extra dimension needed, features are already (TotalSegments, 128, 128, 3)
        X_processed = X
        
        # RF expects (Batch, Flattened) - keeping as fallback for type_classifier if pkl
        if not is_keras:
            n_samples = X_processed.shape[0]
            X_processed = X_processed.reshape(n_samples, -1)

        # Same split as training
        from sklearn.model_selection import train_test_split
        X_train, X_test, y_train, y_test = train_test_split(X_processed, y, test_size=0.2, random_state=42, stratify=y)
        
        # Predict
        if is_keras:
            y_pred_prob = model.predict(X_test, verbose=0)
            y_pred = np.argmax(y_pred_prob, axis=1)
        else:
            y_pred = model.predict(X_test)
        
        report = classification_report(y_test, y_pred, output_dict=True)
        return report
    except Exception as e:
        import traceback
        traceback.print_exc()
        return {"error": str(e)}

results = {}
results["heart"] = evaluate_model("Heart", load_data, "models/heart_model.pkl", "models/heart_model.h5")
results["lung"] = evaluate_model("Lung", load_lung_data, "models/lung_model.pkl", "models/lung_model.h5")
results["type"] = evaluate_model("Type", load_type_data, "models/type_classifier.pkl", "models/type_classifier.h5")


# Save to file
with open("metrics.json", "w") as f:
    json.dump(results, f, indent=2)

print("‚úÖ Metrics saved to metrics.json")
*cascade08 *cascade08*cascade08  *cascade08 !*cascade08!" *cascade08"#*cascade08#$ *cascade08$&*cascade08&( *cascade08()*cascade08)* *cascade08*+*cascade08+, *cascade08,-*cascade08-. *cascade08.1*cascade0813 *cascade0835*cascade085< *cascade08<= *cascade08=C*cascade08CD *cascade08DF*cascade08FG *cascade08GI *cascade08Ií*cascade08íñ*cascade08ñó *cascade08óû*cascade08ûü *cascade08ü¶*cascade08¶ß *cascade08ß™*cascade08™´ *cascade08´≠*cascade08≠Æ *cascade08Æ≈*cascade08≈∆ *cascade08∆ *cascade08 À *cascade08À” *cascade08”‘*cascade08‘’ *cascade08’÷ *cascade08÷‹*cascade08‹› *cascade08›ﬂ*cascade08ﬂ‡ *cascade08‡‰*cascade08‰Â *cascade08ÂÈ*cascade08ÈÎ *cascade08ÎÌ*cascade08ÌÓ *cascade08Ó*cascade08Ò *cascade08ÒÚ *cascade08ÚÛ*cascade08ÛÙ *cascade08Ù˘*cascade08˘˙ *cascade08˙˚*cascade08˚¸ *cascade08¸˛*cascade08˛ˇ *cascade08ˇÇ*cascade08ÇÉ *cascade08ÉÑ *cascade08ÑÖ *cascade08ÖÜ*cascade08Üá *cascade08áà*cascade08àâ*cascade08âê*cascade08êë *cascade08ëí *cascade08íõ*cascade08õú*cascade08úü*cascade08ü† *cascade08†£*cascade08£§ *cascade08§•*cascade08•¶ *cascade08¶®*cascade08®© *cascade08©´*cascade08´¨ *cascade08¨Ø*cascade08Ø± *cascade08±≥*cascade08≥¥ *cascade08¥µ*cascade08µ∂ *cascade08∂∏*cascade08∏π *cascade08πª*cascade08ªº *cascade08ºø*cascade08ø¿ *cascade08¿¡ *cascade08¡¬*cascade08¬√ *cascade08√À*cascade08ÀÃ *cascade08Ã“*cascade08“‘ *cascade08‘Ÿ *cascade08Ÿ⁄*cascade08⁄‹ *cascade08‹ﬂ*cascade08ﬂ‡ *cascade08‡· *cascade08·‰*cascade08‰Ê *cascade08ÊÁ*cascade08ÁË *cascade08ËÎ*cascade08ÎÏ *cascade08ÏÌ*cascade08ÌÔ *cascade08ÔÒ*cascade08ÒÚ *cascade08Úˆ*cascade08ˆ˜ *cascade08˜¯ *cascade08¯˘*cascade08˘˙ *cascade08˙˚*cascade08˚Ä*cascade08ÄÇ *cascade08ÇÑ*cascade08ÑÖ *cascade08ÖÜ*cascade08Üé *cascade08éê*cascade08êë *cascade08ëî*cascade08îï *cascade08ïñ *cascade08ñö*cascade08öõ *cascade08õù*cascade08ùû *cascade08û† *cascade08†° *cascade08°¢ *cascade08¢£ *cascade08£§*cascade08§• *cascade08•¶ *cascade08¶ß *cascade08ß® *cascade08®©*cascade08©™ *cascade08™¨*cascade08¨≠ *cascade08≠∞*cascade08∞≤ *cascade08≤∂*cascade08∂∏ *cascade08∏ª*cascade08ªº *cascade08ºæ*cascade08æø *cascade08ø¿*cascade08¿¡ *cascade08¡¬*cascade08¬ƒ *cascade08ƒ≈*cascade08≈∆ *cascade08∆ *cascade08 À *cascade08À—*cascade08—“ *cascade08“”*cascade08”‘ *cascade08‘’*cascade08’÷*cascade08÷◊*cascade08◊ÿ *cascade08ÿ€*cascade08€‹ *cascade08‹ﬂ*cascade08ﬂ‡ *cascade08‡Ç *cascade08ÇÉ*cascade08ÉÑ *cascade08ÑÜ*cascade08Üí *cascade08í•*cascade08•∆ *cascade08∆…*cascade08…— *cascade08—’*cascade08’ﬂ *cascade08ﬂ·*cascade08·‚ *cascade08‚„*cascade08„‰ *cascade08‰Â*cascade08ÂÊ *cascade08ÊÁ*cascade08ÁÎ *cascade08Î*cascade08ˇ *cascade08ˇÄ*cascade08ÄÅ *cascade08ÅÑ*cascade08ÑÖ *cascade08Öá*cascade08áà *cascade08àä*cascade08äå *cascade08åê*cascade08êü *cascade08ü®*cascade08®© *cascade08©´*cascade08´≠ *cascade08≠Æ*cascade08Æ± *cascade08±≥*cascade08≥π *cascade08πΩ*cascade08Ω« *cascade08«Ã*cascade08ÃÕ *cascade08Õ“*cascade08“› *cascade08›ﬂ*cascade08ﬂ‡ *cascade08‡„*cascade08„‰ *cascade08‰Â*cascade08ÂÊ *cascade08ÊË *cascade08ËÈ*cascade08ÈÍ *cascade08ÍÏ*cascade08ÏÌ *cascade08ÌÔ*cascade08Ô˘ *cascade08˘ˇ*cascade08ˇÄ *cascade08ÄÅ*cascade08ÅÇ *cascade08ÇÜ*cascade08Üá *cascade08áâ*cascade08âä *cascade08äã *cascade08ãå *cascade08åç*cascade08çé *cascade08éê*cascade08êë *cascade08ëí*cascade08íì *cascade08ìò*cascade08òö *cascade08öù*cascade08ù¢ *cascade08¢√*cascade08√≈*cascade08≈» *cascade08»  *cascade08 Ã *cascade08ÃÕ *cascade08Õ–*cascade08–— *cascade08—Ÿ*cascade08Ÿ⁄ *cascade08⁄› *cascade08›Ê*cascade08ÊÁ*cascade08ÁÎ *cascade08ÎÏ *cascade08Ïˇ*cascade08ˇÅ *cascade08ÅÇ*cascade08ÇÜ *cascade08Üä*cascade08äã *cascade08ãé*cascade08éè *cascade08è®*cascade08®© *cascade08©Ÿ*cascade08Ÿ€ *cascade08€‹ *cascade08‹ﬁ*cascade08ﬁﬂ *cascade08ﬂ‡ *cascade08‡Ê*cascade08ÊÁ *cascade08ÁË*cascade08ËÔ *cascade08Ô*cascade08Ò *cascade08ÒÚ *cascade08ÚÛ*cascade08Û˜*cascade08
˜á áà*cascade08àâ *cascade08âã*cascade08ãå *cascade08åî*cascade08îï *cascade08ïñ*cascade08
ñó óû*cascade08ûü *cascade08ü†*cascade08†¢ *cascade08¢§*cascade08§• *cascade08
•® ®´*cascade08´¨ *cascade08¨≤*cascade08≤≥ *cascade08≥¥*cascade08
¥∂ ∂ø *cascade08ø¡*cascade08¡¬ *cascade08¬«*cascade08«  *cascade08 —*cascade08—’ *cascade08’÷*cascade08÷ﬂ *cascade08ﬂ‡*cascade08‡‰*cascade08‰Á *cascade08
ÁÔ ÔÙ*cascade08Ùˆ *cascade08ˆ˙*cascade08˙˛ *cascade08˛ˇ *cascade08ˇÇ	*cascade08Ç	É	 *cascade08É	Ñ	 *cascade08Ñ	Ö	 *cascade08Ö	Ü	 *cascade08Ü	á	*cascade08á	à	 *cascade08à	í	*cascade08í	ì	 *cascade08ì	ò	*cascade08ò	ô	 *cascade08ô	ö	*cascade08ö	ú	*cascade08ú	ù	 *cascade08ù	û	 *cascade08û	ü	*cascade08ü	†	 *cascade08†	°	*cascade08°	¢	*cascade08¢	´	*cascade08´	¨	 *cascade08¨	µ	*cascade08µ	∂	 *cascade08∂	∫	*cascade08∫	ª	 *cascade08ª	æ	*cascade08æ	ø	 *cascade08ø	¡	*cascade08¡	¬	 *cascade08¬	«	*cascade08«	»	*cascade08»	…	*cascade08…	 	 *cascade08 	À	 *cascade08À	Ã	*cascade08Ã	Œ	 *cascade08Œ	’	*cascade08’	÷	 *cascade08÷	Ÿ	*cascade08Ÿ	⁄	 *cascade08⁄	ﬁ	*cascade08ﬁ	ﬂ	 *cascade08ﬂ	‚	*cascade08‚	„	 *cascade08„	Í	*cascade08Í	Î	 *cascade08Î	Ô	*cascade08Ô		 *cascade08	Ò	*cascade08Ò	Ú	*cascade08Ú	Û	*cascade08Û	¯	*cascade08¯	˘	*cascade08˘	˙	*cascade08˙	˚	 *cascade08˚	ˇ	*cascade08
ˇ	Ä
 Ä
á
*cascade08á
é
 *cascade08
é
è
 è
ë
 *cascade08ë
†
*cascade08†
™
 *cascade08
™
¥
 ¥
µ
*cascade08µ
∂
 *cascade08∂
∏
*cascade08∏
π
 *cascade08π
∫
*cascade08∫
º
*cascade08º
Ω
 *cascade08Ω
¿
*cascade08¿
¡
 *cascade08¡
∆
*cascade08∆
«
 *cascade08«
»
*cascade08»
…
 *cascade08…
Ã
*cascade08Ã
Õ
 *cascade08Õ
Œ
 *cascade08Œ
œ
*cascade08œ
–
 *cascade08–
—
 *cascade08—
“
*cascade08“
‘
 *cascade08‘
’
*cascade08’
÷
 *cascade08÷
›
*cascade08›
ﬁ
 *cascade08ﬁ
‡
*cascade08‡
·
 *cascade08·
È
*cascade08È
Í
 *cascade08Í
Ì
*cascade08Ì
Ó
 *cascade08Ó
Ú
*cascade08Ú
Û
 *cascade08Û
Ù
 *cascade08Ù
ˆ
*cascade08ˆ
˜
 *cascade08˜
¯
*cascade08¯
˚
*cascade08˚
¸
 *cascade08¸
˝
*cascade08˝
˛
 *cascade08˛
Ä*cascade08ÄÅ *cascade08ÅÇ *cascade08ÇÑ*cascade08Ñç *cascade08çé *cascade08éô*cascade08ôö *cascade08öú*cascade08úù *cascade08ùû *cascade08û† *cascade08†§*cascade08§® *cascade08®© *cascade08©¨ *cascade08¨µ*cascade08µ∂ *cascade08∂∑*cascade08∑∏ *cascade08∏æ*cascade08æø *cascade08ø¡*cascade08¡¬ *cascade08¬ƒ*cascade08ƒ≈ *cascade08≈∆ *cascade08∆« *cascade08«»*cascade08»… *cascade08…Ã*cascade08ÃŒ *cascade08Œœ*cascade08œ– *cascade08–◊ *cascade08◊Ÿ*cascade08Ÿ⁄ *cascade08⁄‡*cascade08‡· *cascade08·‚ *cascade08‚‰ *cascade08‰Â*cascade08ÂÊ *cascade08ÊÈ *cascade08ÈÛ*cascade08Û˜ *cascade08˜¯ *cascade08¯É*cascade08ÉÑ *cascade08Ñï*cascade08ïñ *cascade08ñô*cascade08ôõ *cascade08õú *cascade08úù *cascade08ùü *cascade08ü¢*cascade08¢£ *cascade08£•*cascade08•¶ *cascade08¶ß *cascade08ß© *cascade08©™*cascade08™´ *cascade08´¨ *cascade08¨Æ*cascade08Æ¥ *cascade08¥º*cascade08ºΩ *cascade08Ωø*cascade08ø¿ *cascade08¿¡*cascade08¡¬ *cascade08¬≈*cascade08≈∆ *cascade08∆»*cascade08»… *cascade08…À*cascade08ÀÕ *cascade08ÕŒ*cascade08Œœ *cascade08œ–*cascade08–“ *cascade08“”*cascade08”’ *cascade08’ÿ*cascade08ÿŸ *cascade08Ÿ⁄*cascade08⁄› *cascade08›‚*cascade08‚Ê *cascade08ÊÁ*cascade08ÁË *cascade08ËÎ*cascade08ÎÚ *cascade08Ú˜*cascade08˜¯ *cascade08¯˝*cascade08˝á *cascade08áà*cascade08àâ *cascade08âé*cascade08é´ *cascade08´¨ *cascade08¨µ*cascade08µ‰ *cascade08‰Â*cascade08Â˘ *cascade08˘¶*cascade08¶¨*cascade08¨≠ *cascade08≠Æ*cascade08Æ¥ *cascade08¥µ *cascade08µ∏*cascade08∏π *cascade08πº*cascade08ºΩ *cascade08Ωæ*cascade08æ¿ *cascade08¿√*cascade08√  *cascade08 À*cascade08Àÿ *cascade08ÿ⁄*cascade08⁄€ *cascade08€‹*cascade08‹› *cascade08›Ê*cascade08ÊÁ *cascade08ÁÓ*cascade08ÓÔ *cascade08Ôı*cascade08ı˜ *cascade08˜˛*cascade08˛ˇ *cascade08ˇÇ*cascade08ÇÉ *cascade08ÉÜ*cascade08Üà *cascade08àé*cascade08éê *cascade08êñ*cascade08ñ© *cascade08©Æ*cascade08Æµ *cascade08µπ*cascade08π∫ *cascade08∫ª*cascade08ªº *cascade08ºø*cascade08ø¿ *cascade08¿¡ *cascade08¡¬*cascade08¬√ *cascade08√…*cascade08…  *cascade08 À*cascade08ÀÕ *cascade08ÕŒ *cascade08Œ— *cascade08—”*cascade08”’ *cascade08’é*cascade08éë*cascade08ëì *cascade08ìö*cascade08öú *cascade08úü*cascade08ü° *cascade08°¢ *cascade08¢£*cascade08£§ *cascade08§• *cascade08•¶*cascade08¶® *cascade08®™*cascade08™≠ *cascade08≠Ø*cascade08Ø∞ *cascade08∞±*cascade08±≤ *cascade08≤≥*cascade08≥∏ *cascade08∏ª*cascade08ªΩ *cascade08Ω√*cascade08√ƒ *cascade08ƒ≈*cascade08≈∆ *cascade08∆À*cascade08À„ *cascade08„ˆ*cascade08ˆ¸ *cascade08¸˝*cascade08˝Ä *cascade08ÄÜ*cascade08Üü*cascade08ü¢ *cascade08¢¥*cascade08¥Ã *cascade08Ã—*cascade08—’ *cascade08’‡*cascade08‡· *cascade08·È*cascade08ÈÏ *cascade08ÏÚ*cascade08Úä*cascade08äç *cascade08çü*cascade08üØ *cascade08Ø≥*cascade08≥∫ *cascade08∫ª *cascade08ªæ*cascade08æø *cascade08ø¡*cascade08¡¬ *cascade08¬√*cascade08√ƒ *cascade08ƒ«*cascade08«Ã *cascade08Ãœ*cascade08œ“ *cascade08“‘*cascade08‘› *cascade08›·*cascade08·˛*cascade08˛ˇ *cascade08ˇÑ*cascade08Ñú*cascade08úù *cascade08ù§*cascade08§¶ *cascade08¶¨*cascade08¨≠ *cascade08≠∞*cascade08∞± *cascade08±≤*cascade08≤¥ *cascade08¥∫*cascade08∫º *cascade08º¿*cascade08¿¬ *cascade08¬√ *cascade08√≈*cascade08≈∆ *cascade08∆  *cascade08 À *cascade08À—*cascade08—‘*cascade08‘÷ *cascade08÷ﬂ *cascade08ﬂ·*cascade08·Í *cascade08Íã*cascade08ãå *cascade08åè *cascade082Yfile:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/evaluate_all.py