◊
import numpy as np
import os
import sys
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout, BatchNormalization, Reshape, Bidirectional, LSTM, SpatialDropout2D, GlobalAveragePooling2D
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from sklearn.utils import class_weight

# Add src to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from dataset_loader_lung import load_lung_data

# Set Seeds
SEED = 42
np.random.seed(SEED)
tf.random.set_seed(SEED)

from sklearn.model_selection import StratifiedKFold

def train():
    print("üöÄ Training Lung Model (Road to 90% - K-Fold)...")
    
    # Load Data (with windowing)
    X, y = load_lung_data(augment_normal_factor=1)
    
    if len(X) == 0:
        print("‚ùå No data loaded.")
        return

    # K-Fold Configuration
    kf = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)
    fold = 1
    accuracies = []

    for train_index, val_index in kf.split(X, y):
        print(f"\nüåÄ Training Fold {fold}/5...")
        X_train, X_val = X[train_index], X[val_index]
        y_train, y_val = y[train_index], y[val_index]
        
        # Compute Class Weights
        class_weights = class_weight.compute_class_weight('balanced', classes=np.unique(y_train), y=y_train)
        weights_dict = dict(enumerate(class_weights))
        
        # Build Model
        model = Sequential([
            Conv2D(32, (3, 3), activation='relu', padding='same', input_shape=(128, 128, 3)),
            BatchNormalization(),
            MaxPooling2D((2, 2)),
            SpatialDropout2D(0.2),
            
            Conv2D(64, (3, 3), activation='relu', padding='same'),
            BatchNormalization(),
            MaxPooling2D((2, 2)),
            SpatialDropout2D(0.2),
            
            Conv2D(128, (3, 3), activation='relu', padding='same'),
            BatchNormalization(),
            MaxPooling2D((2, 2)),
            SpatialDropout2D(0.3),
            
            Reshape((16, 16 * 128)),
            
            Bidirectional(LSTM(64, return_sequences=True)),
            Dropout(0.3),
            Bidirectional(LSTM(32)),
            Dropout(0.3),
            
            Dense(64, activation='relu'),
            BatchNormalization(),
            Dropout(0.4),
            Dense(2, activation='softmax')
        ])
        
        model.compile(optimizer=Adam(learning_rate=0.0005), loss='sparse_categorical_crossentropy', metrics=['accuracy'])
        
        early_stop = EarlyStopping(monitor='val_loss', patience=10, restore_best_weights=True)
        reduce_lr = ReduceLROnPlateau(monitor='val_loss', factor=0.5, patience=5, min_lr=1e-6)
        
        model.fit(
            X_train, y_train,
            epochs=50,
            batch_size=16,
            validation_data=(X_val, y_val),
            class_weight=weights_dict,
            callbacks=[early_stop, reduce_lr],
            verbose=0
        )
        
        loss, acc = model.evaluate(X_val, y_val, verbose=0)
        accuracies.append(acc)
        print(f"‚úÖ Fold {fold} Accuracy: {acc*100:.2f}%")
        
        # Save best fold model
        if acc == max(accuracies):
            model.save("models/lung_model.h5")
            print(f"‚≠ê Fold {fold} is currently the best. Model saved.")
            
        fold += 1

    print(f"\nüìä Average K-Fold Accuracy: {np.mean(accuracies)*100:.2f}% (+/- {np.std(accuracies)*100:.2f}%)")
    
    # Save
    os.makedirs("models", exist_ok=True)
    model_path = "models/lung_model.h5"
    model.save(model_path)
    print(f"üíæ Model saved to {model_path}")

if __name__ == "__main__":
    train()

if __name__ == "__main__":
    train()
*cascade08 4 *cascade0848*cascade0889 *cascade089;*cascade08;< *cascade08<D*cascade08DF *cascade08FK KN*cascade08NO OR*cascade08RS SW*cascade08WY Y[*cascade08[b bk*cascade08kl ln*cascade08no op*cascade08pr rx*cascade08xy y}*cascade08}~ ~í*cascade08
íö ö£*cascade08
£§ §©*cascade08
©´ ´≥*cascade08
≥¥ ¥∫*cascade08
∫ª ªº*cascade08
ºΩ Ω∆*cascade08
∆« «ﬂ*cascade08
ﬂ‡ ‡‚*cascade08
‚„ „Ú*cascade08
ÚÛ Û˘ *cascade08˘£*cascade08£æ *cascade08
æø øÀ*cascade08
ÀÃ Ã—*cascade08
—” ”ú*cascade08
ú© ©¨*cascade08¨≠ *cascade08≠Ø*cascade08
Ø∞ ∞± *cascade08
±≥ ≥∏*cascade08
∏¿ ¿¬*cascade08¬√ *cascade08√ƒ*cascade08ƒ≈ *cascade08≈«*cascade08
«» »  *cascade08 À*cascade08
ÀÃ ÃŒ*cascade08
Œœ œ–*cascade08
–Ÿ Ÿ⁄*cascade08
⁄€ €‹*cascade08
‹› ›ﬁ*cascade08
ﬁ· ·Â*cascade08
ÂÓ ÓÔ *cascade08Ô*cascade08
Ò ÒÚ*cascade08
ÚÛ Ûˆ*cascade08ˆ˜*cascade08˜˙*cascade08
˙˚ ˚˝*cascade08
˝˛ ˛ˇ *cascade08ˇÖ *cascade08Ö≠*cascade08≠∞ *cascade08∞± *cascade08±∑*cascade08∑∏ *cascade08∏Ω*cascade08
Ωæ æ¬*cascade08
¬√ √ƒ*cascade08
ƒ≈ ≈÷*cascade08
÷ÿ ÿ€*cascade08
€‹ ‹›*cascade08
›ﬁ ﬁÚ*cascade08ÚÛ *cascade08ÛÄ*cascade08ÄÅ *cascade08Åê*cascade08
êë ëö*cascade08
öõ õú*cascade08
úû û≠*cascade08
≠± ±≤*cascade08
≤≥ ≥∂*cascade08
∂∑ ∑∏*cascade08
∏π πª*cascade08
ªæ 
æﬂ ﬂ‡ *cascade08‡‚*cascade08‚Í *cascade08ÍÎ*cascade08ÎÌ *cascade08
Ì Ò *cascade08Ò˜*cascade08˜˚ *cascade08˚≤*cascade08≤Â *cascade08ÂÍ*cascade08ÍÎ *cascade08ÎÏ*cascade08ÏÌ *cascade08ÌÒ*cascade08ÒÚ *cascade08Ú˘*cascade08˘ñ *cascade08ñù *cascade08ùü*cascade08ü† *cascade08†°*cascade08°¢ *cascade08¢£*cascade08£• *cascade08•¶*cascade08¶ß *cascade08ß© *cascade08©≠ *cascade08
≠± ±√ *cascade08√⁄*cascade08⁄€ *cascade08€›*cascade08›· *cascade08·„ *cascade08„Á *cascade08ÁÈ*cascade08ÈÍ *cascade08ÍÎ*cascade08ÎÌ *cascade08Ì*cascade08Ò *cascade08ÒÛ*cascade08ÛÙ *cascade08Ùı*cascade08ıã *cascade08ãå*cascade08åì *cascade08ìó*cascade08óò *cascade08òö*cascade08öÆ *cascade08
Æ∞ ∞¥ *cascade08¥µ*cascade08µ∂ *cascade08∂∫*cascade08∫ª *cascade08ªº*cascade08ºΩ *cascade08Ω *cascade08
 Ã Ã– *cascade08–“*cascade08“” *cascade08”‘*cascade08‘’ *cascade08’◊*cascade08◊ÿ *cascade08ÿ⁄*cascade08⁄€ *cascade08€Â*cascade08ÂÊ *cascade08ÊÎ*cascade08ÎÏ *cascade08Ï*cascade08
Ò Ò˛*cascade08˛ˇ *cascade08ˇÄ	*cascade08Ä	Å	 *cascade08Å	É	*cascade08É	Ñ	 *cascade08Ñ	à	*cascade08
à	â	 â	ä	*cascade08
ä	ã	 ã	ê	*cascade08ê	ì	 *cascade08
ì	î	 î	ó	 *cascade08ó	°	*cascade08°	•	 *cascade08•	®	*cascade08®	™	 *cascade08™	¥	*cascade08¥	∏	 *cascade08∏	º	*cascade08º	ø	*cascade08
ø	¿	 ¿	¡	*cascade08
¡	≈	 ≈	‘	*cascade08
‘	’	 ’	›	*cascade08
›	ﬁ	 ﬁ	·	*cascade08
·	‚	 ‚	Â	*cascade08
Â	Ê	 Ê	Û	*cascade08
Û	Ù	 Ù	ı	*cascade08
ı	ˆ	 ˆ	˜	*cascade08
˜	¯	 ¯	ù
*cascade08
ù
ü
 ü
£
*cascade08£
ß
*cascade08
ß
≤
 ≤
∫
*cascade08
∫
ª
 ª
√
*cascade08
√
ƒ
 ƒ
∆
*cascade08
∆
»
 »
ﬁ
*cascade08
ﬁ
È
 È
Ï
*cascade08
Ï
Ô
 Ô
Ò
*cascade08
Ò
¯
 ¯
˝
*cascade08˝
Ä *cascade08ÄÑ*cascade08Ñâ *cascade08âã*cascade08
ãë ëï*cascade08ïó*cascade08óõ*cascade08õü*cascade08ü° *cascade08°∏ *cascade08∏º*cascade08º¶ *cascade08¶™*cascade08™Ï *cascade08ÏÔ *cascade08ÔÒ*cascade08ÒÚ *cascade08ÚÛ*cascade08ÛÙ *cascade08Ùˆ*cascade08ˆ˜ *cascade08˜˘*cascade08˘˙ *cascade08˙˚ *cascade08˚¸*cascade08
¸Ü Üî*cascade08
îï ï» *cascade08
»… …◊*cascade08
◊ÿ ÿ‚*cascade08
‚Â ÂÍ *cascade08Í˜*cascade08˜˚ *cascade08˚ˇ*cascade08ˇí *cascade08
íî îû *cascade08û¢*cascade08¢… *cascade08…Õ*cascade08Õ‘*cascade08‘€ *cascade08€›*cascade08›ﬁ *cascade08
ﬁ· ·‚*cascade08
‚„ „Ï*cascade08ÏÌ*cascade08ÌÒ*cascade08
ÒÛ Û˜*cascade08
˜¯ ¯î *cascade08
îï ïó*cascade08
óô ôü*cascade08
ü† †¨*cascade08
¨≠ ≠¥*cascade08
¥∑ ∑ª*cascade08
ªø ø√*cascade08√≈*cascade08
≈∆ ∆ *cascade08
 À À–*cascade08
–” ”ÿ*cascade08
ÿ⁄ ⁄‹*cascade08‹ﬁ*cascade08ﬁ‚*cascade08‚‰ *cascade08‰Ê*cascade08Ê¯ *cascade08
¯˘ ˘˚*cascade08
˚˝ ˝Å*cascade08ÅÖ*cascade08Öâ *cascade08âê*cascade08êó *cascade08óô*cascade08ôü *cascade08
ü° °´ *cascade08´≠ *cascade08≠Ø*cascade08Ø± *cascade08
±≤ ≤◊ *cascade08
◊ÿ ÿ‰*cascade08‰Â*cascade08ÂÓ*cascade08
ÓÔ Ô¸ *cascade08¸Ä*cascade08Ää *cascade08
äã ãï*cascade08ïó*cascade08óò*cascade08òö*cascade08
öû û† *cascade08†£*cascade08£® *cascade08
®™ ™≥*cascade08
≥¥ ¥∫ *cascade08∫æ*cascade08æ∆ *cascade08∆Õ*cascade08Õ‘ *cascade08‘÷*cascade08÷Ê *cascade08ÊÍ*cascade08ÍÛ *cascade08Û¯ *cascade08¯˘*cascade08
˘˙ ˙˚ *cascade08˚Ö *cascade08Öá*cascade08áö *cascade08öû*cascade08û≥ *cascade08≥¥ *cascade08
¥µ µ∑*cascade08∑∏ *cascade08∏≈*cascade08
≈∆ ∆«*cascade08«» *cascade08»“*cascade08“‘ *cascade08‘⁄*cascade08⁄€ *cascade08€› *cascade08›·*cascade08·‚ *cascade08‚„ *cascade08„ˆ*cascade08
ˆ¯ ¯¸*cascade08
¸Ä ÄÑ*cascade08Ñä*cascade08
äã ãè*cascade08
èê êû *cascade08û†*cascade08†® *cascade08®™*cascade08™≈ *cascade08≈«*cascade08«À *cascade08À÷ *cascade08
÷ÿ ÿ‡*cascade08
‡· ·„*cascade08
„‰ ‰Á*cascade08
ÁË ËÈ*cascade08ÈÎ*cascade08
ÎÏ ÏÌ*cascade08ÌÓ*cascade08ÓÔ*cascade08
ÔÚ Úı*cascade08
ı˝ ˝˛*cascade08˛ù*cascade08ù°*cascade08°¢*cascade08
¢£ £§ *cascade08§ß*cascade08
ß® ®´ *cascade08´¨*cascade08¨≠ *cascade08
≠∞ ∞±*cascade08
±≤ ≤µ*cascade08
µπ πº*cascade08ºæ*cascade08æø *cascade08ø¿ *cascade08¿√*cascade08√ƒ *cascade08ƒ⁄*cascade08⁄‹ *cascade08‹ﬂ*cascade08ﬂ„ *cascade08„‰*cascade08‰Ë*cascade08ËÏ *cascade08Ï*cascade08Ú *cascade08ÚÛ*cascade08Û˜ *cascade08˜à*cascade08àè *cascade08èë *cascade08ë£ *cascade08£• *cascade08•¶*cascade08¶™ *cascade08™´*cascade08´¨ *cascade08¨∂*cascade08∂∑ *cascade08∑¬*cascade08¬√ *cascade08√Õ*cascade08ÕŒ *cascade08Œ⁄*cascade08⁄€ *cascade08€Î*cascade08
ÎÔ ÔÒ*cascade08Òı *cascade08
ı˜ ˜¯*cascade08
¯˚ ˚◊ *cascade08◊ÿ*cascade08ÿ‹ *cascade08‹ﬂ*cascade08ﬂø *cascade08ø≈ *cascade08
≈« «»*cascade08
»œ œ“*cascade08
“” ”’ *cascade08’◊*cascade08◊ﬂ *cascade08ﬂ·*cascade08·„*cascade08
„Í ÍÏ*cascade08
ÏÒ ÒÚ*cascade08
Ú¯ ¯¸ *cascade08¸Ä*cascade08Äá *cascade08áà*cascade08àä *cascade08
äå åè*cascade08
èî îó *cascade08óò*cascade08òô *cascade08ôö*cascade08
öõ õ°*cascade08
°¢ ¢£ *cascade08£•*cascade08•¶ *cascade08
¶® ®¨*cascade08
¨∞ ∞≤*cascade08
≤¥ ¥∂*cascade08
∂∑ ∑∏*cascade08∏π *cascade08πª*cascade08ªº *cascade08º¡*cascade08
¡¬ ¬ƒ*cascade08ƒ∆*cascade08∆« *cascade08« *cascade08 Õ *cascade08
ÕŒ Œ—*cascade08
—“ “’ *cascade08’◊*cascade08◊ﬂ *cascade08ﬂ·*cascade08·˝ *cascade08˝Å*cascade08Å™ *cascade08™´*cascade08
´± ±µ *cascade08µπ*cascade08π¡ *cascade08¡¬*cascade08¬» *cascade08»Ã*cascade08Ã‘ *cascade08‘◊*cascade08◊Ÿ *cascade08Ÿ›*cascade08›Á *cascade08
ÁË ËÈ*cascade08
ÈÍ ÍÌ*cascade08Ìı*cascade08
ıˆ ˆ˜*cascade08˜¯ *cascade08
¯˘ ˘˙*cascade08
˙¸ ¸˝*cascade08˝˛ *cascade08˛Å*cascade08
ÅÉ ÉÖ*cascade08Öà*cascade08àå *cascade08åç*cascade08çê*cascade08
êë ëì*cascade08ìî*cascade08
îñ ñ∫*cascade08
∫æ æ¿*cascade08
¿√ √≈*cascade08
≈∆ ∆… *cascade08
…   À*cascade08ÀÃ *cascade08ÃÕ*cascade08ÕŒ *cascade08Œ“*cascade08“” *cascade08”’*cascade08’◊ *cascade08
◊ﬁ ﬁﬂ*cascade08
ﬂ‡ ‡·*cascade08
·‚ ‚È*cascade08
ÈÍ ÍÎ*cascade08
ÎÏ Ï*cascade08ˆ *cascade08ˆ˙*cascade08˙Ä *cascade08Äâ*cascade08âä *cascade08äã*cascade08ãå *cascade08åè*cascade08èê *cascade08êî*cascade08îö *cascade08ö§*cascade08§• *cascade08•©*cascade08©™ *cascade08™±*cascade08±≤ *cascade08≤∫*cascade08∫Ω *cascade08Ωæ*cascade08æ∆ *cascade08∆Ã*cascade08ÃÕ *cascade08Õ”*cascade08”‘ *cascade08‘÷*cascade08÷◊ *cascade08◊€*cascade08€‹ *cascade08‹„*cascade08„‰ *cascade08‰Â*cascade08ÂÊ *cascade08ÊÌ*cascade08ÌÙ *cascade08Ù¯*cascade08
¯¸ ¸˝*cascade08
˝Å ÅÇ *cascade08ÇÉ*cascade08ÉÑ *cascade08Ñä*cascade08äã *cascade08ãé*cascade08éè*cascade08èî*cascade08
îï ïó*cascade08óò*cascade08òú*cascade08
úù ù†*cascade08
†° °£*cascade08
£§ §®*cascade08
®© ©∑*cascade08∑∏ *cascade08
∏ø ø‚*cascade08‚‰*cascade08
‰Â ÂÊ*cascade08
ÊÁ ÁË*cascade08ËÈ *cascade08ÈÎ*cascade08ÎÏ*cascade08ÏÙ*cascade08Ùı*cascade08ı˜*cascade08
˜¯ ¯¸*cascade08
¸˝ ˝Ñ*cascade08ÑÖ*cascade08Öá*cascade08áà*cascade08àõ*cascade08
õù ù®*cascade08
®© ©∞*cascade08∞±*cascade08±∫*cascade08
∫ª ªæ*cascade08
æø øÀ*cascade08
ÀÃ ÃÕ*cascade08ÕŒ*cascade08
Œ– –“*cascade08
“‘ 
‘÷ ÷◊
◊⁄ ⁄‚ *cascade08‚Â*cascade08Âå *cascade08åê*cascade08êï *cascade08ïó*cascade08óò *cascade08òù*cascade08ù∞ *cascade08∞≤*cascade08≤æ *cascade08æƒ*cascade08ƒÕ *cascade08Õ— *cascade08—’*cascade08’€ *cascade08€‹*cascade08‹› *cascade08›·*cascade08·Ò *cascade08ÒÚ*cascade08Ú˜ *cascade08˜˛ *cascade08˛©*cascade08©≥ *cascade08≥¥ *cascade08¥ø*cascade08ø¡ *cascade08¡∆*cascade08∆« *cascade08«‘*cascade08‘’ *cascade08’’*cascade08’◊ *cascade082]file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/train_lung_model.py