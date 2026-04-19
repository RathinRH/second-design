˚
import numpy as np
import os
import sys
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout, BatchNormalization, Reshape, Bidirectional, LSTM, SpatialDropout2D, GlobalAveragePooling2D
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.utils import class_weight

# Add src to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from dataset_loader import load_data

# Set Seeds
SEED = 42
np.random.seed(SEED)
tf.random.set_seed(SEED)

from sklearn.model_selection import StratifiedKFold

def train():
    print("üöÄ Training Heart Model (Road to 90% - K-Fold)...")
    
    # Load Data (with windowing)
    X, y = load_data(augment_normal_factor=1)
    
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
        
        # Build Model (Reset weights for each fold)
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
            model.save("models/heart_model.h5")
            print(f"‚≠ê Fold {fold} is currently the best. Model saved.")
            
        fold += 1

    print(f"\nüìä Average K-Fold Accuracy: {np.mean(accuracies)*100:.2f}% (+/- {np.std(accuracies)*100:.2f}%)")
    
    # Save
    os.makedirs("models", exist_ok=True)
    model_path = "models/heart_model.h5"
    model.save(model_path)
    print(f"üíæ Model saved to {model_path}")

if __name__ == "__main__":
    train()

if __name__ == "__main__":
    train()
*cascade08 4 *cascade0848*cascade0889 *cascade089;*cascade08;< *cascade08<D*cascade08DF *cascade08FK KN*cascade08NO OR*cascade08RS SW*cascade08WX XY*cascade08YZ Z[*cascade08[b bk*cascade08kl ln*cascade08no op*cascade08pr rx*cascade08xy y}*cascade08}~ ~í*cascade08
íö ö≥*cascade08
≥¥ ¥¡*cascade08
¡¬ ¬ *cascade08
 À À‘*cascade08
‘’ ’⁄*cascade08
⁄€ €Ì*cascade08
ÌÓ Ó˚ *cascade08˚ˇ*cascade08ˇÄ *cascade08ÄÇ*cascade08ÇÉ *cascade08ÉÑ *cascade08Ñá*cascade08áâ *cascade08âô*cascade08ôö *cascade08ö£*cascade08£π *cascade08
π∫ ∫º*cascade08
ºΩ Ω∆*cascade08
∆« «À*cascade08
ÀÃ Ã—*cascade08
—” ”ú*cascade08
ú© ©¨*cascade08¨≠ *cascade08≠Ø*cascade08
Ø≥ ≥∏*cascade08∏π*cascade08
π¿ ¿¬*cascade08
¬√ √ƒ*cascade08
ƒ≈ ≈«*cascade08
«… …  *cascade08 Õ*cascade08
ÕŒ Œœ *cascade08œ–*cascade08
–ÿ ÿŸ*cascade08
Ÿ‹ ‹ﬁ*cascade08
ﬁ· ·Â*cascade08
ÂÓ ÓÔ *cascade08Ô*cascade08Ò *cascade08ÒÚ*cascade08
ÚÛ Ûˆ*cascade08ˆ˜*cascade08˜˙*cascade08
˙˚ ˚˝*cascade08
˝ˇ ˇÉ*cascade08ÉÜ*cascade08Üä*cascade08
äå åì*cascade08
ìî îó *cascade08óø*cascade08ø… *cascade08
…   œ*cascade08
œ— —Ì*cascade08
ÌÓ ÓÔ*cascade08
Ô Ñ*cascade08ÑÖ *cascade08Öí*cascade08íì *cascade08ìõ*cascade08
õú úß*cascade08
ß® ®©*cascade08
©´ ´µ*cascade08
µπ π∫*cascade08
∫ª ªæ*cascade08
æø ø¿*cascade08
¿¬ ¬ƒ*cascade08
ƒ∆ 
∆— 
—Á ÁË *cascade08ËÍ*cascade08ÍÛ *cascade08ÛÙ*cascade08Ùı *cascade08
ıˆ ˆ¯ *cascade08¯˘ *cascade08˘ˇ*cascade08ˇÉ *cascade08É∫*cascade08∫ª *cascade08
ªº ºƒ*cascade08
ƒ≈ ≈∆*cascade08
∆» »  *cascade08 À*cascade08ÀŒ *cascade08Œ–*cascade08–“ *cascade08“◊*cascade08◊ÿ *cascade08ÿŸ*cascade08Ÿ€ *cascade08€ﬂ*cascade08ﬂ‡ *cascade08‡‚*cascade08‚„ *cascade08„‰*cascade08
‰Â ÂË*cascade08
ËÏ ÏÓ *cascade08ÓÒ*cascade08ÒÛ *cascade08Û˙*cascade08˙˚ *cascade08˚Ç*cascade08Çä*cascade08
äã ãó*cascade08óö *cascade08öú*cascade08úü *cascade08ü¶ *cascade08¶®*cascade08®© *cascade08©™*cascade08™´ *cascade08´¨*cascade08¨Æ *cascade08ÆØ*cascade08Ø∞ *cascade08∞≤ *cascade08≤∂*cascade08
∂∫ ∫« *cascade08«› *cascade08›ﬁ*cascade08ﬁ· *cascade08·Â *cascade08ÂÌ*cascade08ÌÓ *cascade08ÓÔ*cascade08ÔÒ *cascade08ÒÙ*cascade08Ùı *cascade08ı˜*cascade08˜¯ *cascade08¯˘*cascade08˘è *cascade08èê*cascade08êó *cascade08óõ*cascade08õú *cascade08úû*cascade08û≤ *cascade08
≤¥ ¥∏ *cascade08∏π*cascade08π∫ *cascade08∫æ*cascade08æø *cascade08ø√*cascade08√ƒ *cascade08ƒŒ*cascade08
Œ– –‘ *cascade08‘÷*cascade08÷◊ *cascade08◊ÿ*cascade08ÿŸ *cascade08Ÿ€*cascade08€‹ *cascade08‹ﬁ*cascade08ﬁﬂ *cascade08ﬂÈ*cascade08ÈÍ *cascade08ÍÔ*cascade08Ô *cascade08Ù*cascade08Ùı *cascade08ıÇ	*cascade08Ç	É	 *cascade08É	Ü	*cascade08
Ü	á	 á	ã	*cascade08ã	ç	 *cascade08ç	é	*cascade08
é	è	 è	î	*cascade08î	õ	 *cascade08õ	ü	*cascade08ü	†	 *cascade08†	°	*cascade08°	¢	 *cascade08¢	•	*cascade08•	ß	 *cascade08ß	≠	*cascade08≠	Æ	 *cascade08Æ	±	*cascade08
±	≤	 ≤	∏	*cascade08∏	¿	 *cascade08¿	√	*cascade08√	ƒ	 *cascade08ƒ	≈	*cascade08≈	∆	 *cascade08∆	…	 *cascade08…	Õ	*cascade08Õ	Œ	 *cascade08Œ	–	*cascade08–	—	 *cascade08—	·	*cascade08·	‚	 *cascade08‚	‰	*cascade08‰	Â	 *cascade08Â	Ê	*cascade08Ê	Ì	*cascade08
Ì	Ù	 Ù	ı	 *cascade08ı	ˆ	 *cascade08ˆ	˙	*cascade08˙	¸	 *cascade08¸	Ö
*cascade08Ö
Ü
 *cascade08Ü
á
*cascade08á
à
*cascade08à
â
 *cascade08â
ã
*cascade08ã
ç
 *cascade08ç
é
*cascade08é
è
 *cascade08è
ë
*cascade08ë
í
 *cascade08í
ñ
*cascade08ñ
ó
 *cascade08ó
ò
*cascade08ò
ô
 *cascade08ô
¶
*cascade08¶
ß
 *cascade08ß
≠
*cascade08≠
Ø
 *cascade08Ø
∞
 *cascade08∞
±
 *cascade08±
≥
*cascade08≥
¥
 *cascade08¥
∏
*cascade08∏
π
*cascade08π
∫
 *cascade08∫
ª
*cascade08ª
º
 *cascade08º
¿
*cascade08¿
¡
 *cascade08¡
√
 *cascade08√
ƒ
*cascade08ƒ
∆
 *cascade08∆
À
*cascade08À
Ã
 *cascade08Ã
œ
*cascade08œ
—
 *cascade08—
“
*cascade08
“
‘
 ‘
’
*cascade08’
÷
*cascade08÷
ÿ
*cascade08
ÿ
⁄
 ⁄
‹
*cascade08‹
‡
*cascade08
‡
Ì
 Ì

*cascade08

Û
 Û
ı
*cascade08
ı
˚
 ˚
˛
*cascade08
˛
ˇ
 ˇ
Å*cascade08ÅÑ *cascade08Ñà*cascade08àç *cascade08çè*cascade08
èë ëí*cascade08
íñ ñô*cascade08ôõ*cascade08õü*cascade08
ü£ £• *cascade08•∫ *cascade08∫º*cascade08ºÆ *cascade08Æ≤*cascade08≤Î *cascade08ÎÔ*cascade08Ôı *cascade08ı˚*cascade08˚ˇ *cascade08ˇÄ *cascade08ÄÅ *cascade08ÅÉ*cascade08ÉÑ *cascade08ÑÖ*cascade08ÖÜ *cascade08Üá *cascade08áà *cascade08àä*cascade08äã *cascade08ãç*cascade08çè *cascade08èê *cascade08êì*cascade08ìî*cascade08îñ *cascade08ñò*cascade08òô *cascade08ôõ*cascade08õú *cascade08úû*cascade08
û† †°*cascade08
°• •®*cascade08®∂*cascade08
∂∑ ∑∆ *cascade08∆Ñ *cascade08
Ñá áå *cascade08åô*cascade08ôù *cascade08ùû*cascade08û¶ *cascade08¶©*cascade08©¥ *cascade08
¥∂ ∂¿ *cascade08¿ƒ*cascade08ƒ„ *cascade08„‰*cascade08‰Ï *cascade08ÏÔ*cascade08Ôˆ*cascade08ˆ˝ *cascade08˝ˇ*cascade08ˇÄ *cascade08
ÄÉ ÉÑ*cascade08
ÑÖ Öç *cascade08çé*cascade08
éí íì *cascade08ìï*cascade08ïó *cascade08óπ *cascade08
π∫ ∫Ω*cascade08
Ωæ æ…*cascade08
…   Ÿ *cascade08Ÿ⁄*cascade08⁄‚ *cascade08‚Â*cascade08ÂÎ *cascade08
ÎÏ ÏÌ*cascade08
ÌÓ Ó¸ *cascade08¸Ä*cascade08Äü *cascade08ü†*cascade08†® *cascade08®´*cascade08´≤*cascade08≤∏ *cascade08
∏π πª*cascade08ªœ *cascade08œ—*cascade08—ˆ *cascade08
ˆ¯ ¯˛*cascade08
˛ˇ ˇã*cascade08
ãå åû *cascade08û¢*cascade08¢π *cascade08πΩ*cascade08Ω‰ *cascade08‰Ë*cascade08ËÔ*cascade08Ô *cascade08ˆ *cascade08ˆ¯*cascade08¯˝ *cascade08
˝˛ ˛á*cascade08áä*cascade08
äå åñ *cascade08
ñó óò*cascade08
òö öß *cascade08ß©*cascade08©≤ *cascade08≤º *cascade08º¿*cascade08¿  *cascade08 ı *cascade08ıˆ *cascade08ˆá *cascade08áã*cascade08ãö *cascade08öù*cascade08ù• *cascade08•¶*cascade08¶µ *cascade08µ∂ *cascade08∂æ *cascade08ææ*cascade08æ» *cascade08»Ã*cascade08ÃÕ *cascade08Õÿ*cascade08
ÿ„ „Á *cascade08ÁÈ*cascade08ÈÌ *cascade08Ì¯ *cascade08
¯˘ ˘â*cascade08âä *cascade08äë*cascade08
ëú ú†*cascade08†∑ *cascade08∑π*cascade08π¡ *cascade08¡√*cascade08√Õ *cascade08ÕŒ*cascade08Œ“ *cascade08“÷*cascade08÷Î *cascade08
ÎÏ Ï¸ *cascade08¸Ç *cascade08ÇÜ*cascade08Üä *cascade08äã*cascade08ãè *cascade08èí*cascade08íî *cascade08îï*cascade08ïô *cascade08ô™*cascade08™≈ *cascade08
≈« «»*cascade08»Ã *cascade08ÃÕ*cascade08ÕŒ *cascade08Œÿ*cascade08
ÿŸ Ÿ‰*cascade08
‰Â ÂÔ*cascade08
Ô ¸*cascade08
¸˝ ˝ì *cascade08
ìù ù˝ *cascade08˝Å*cascade08Å· *cascade08
·È ÈÍ*cascade08ÍÎ *cascade08
Îı ıˇ*cascade08ˇÉ*cascade08
Éì ìî*cascade08
îû û¢*cascade08¢© *cascade08©™*cascade08™¨ *cascade08¨Æ*cascade08ÆØ *cascade08Ø∞ *cascade08∞± *cascade08±≤ *cascade08
≤∂ ∂ø*cascade08ø¿ *cascade08¿√*cascade08√ƒ *cascade08ƒ≈ *cascade08≈«*cascade08«» *cascade08» *cascade08 Œ *cascade08Œœ *cascade08œÿ*cascade08ÿŸ *cascade08Ÿ⁄*cascade08⁄€ *cascade08€›*cascade08›ﬁ *cascade08ﬁ„*cascade08
„‰ ‰Ê*cascade08
ÊÈ ÈÏ*cascade08Ï *cascade08Û*cascade08
ÛÙ Ù˜ *cascade08˜˚*cascade08˚ü *cascade08ü†*cascade08†® *cascade08®´*cascade08´Ã *cascade08ÃÕ*cascade08
Õ” ”÷*cascade08
÷◊ ◊€*cascade08€‚*cascade08
‚„ „‰*cascade08‰Í *cascade08ÍÓ*cascade08ÓÒ *cascade08ÒÛ*cascade08Û˜ *cascade08˜˘*cascade08˘ˇ *cascade08ˇÜ *cascade08
Üá áä*cascade08
äã ãê*cascade08
êë ëú*cascade08
úû ûü*cascade08
ü† †£*cascade08
£ß ß™*cascade08™Æ *cascade08
ÆØ Ø≤*cascade08
≤≥ ≥µ*cascade08
µ∏ ∏‹*cascade08‹‡*cascade08
‡Ê ÊÁ*cascade08
ÁË ËÏ *cascade08Ï*cascade08Ò *cascade08ÒÛ*cascade08ÛÙ *cascade08Ùı*cascade08ı˜*cascade08
˜Ç ÇÉ*cascade08
ÉÜ Üå*cascade08
åç çë*cascade08
ëí íò *cascade08òú*cascade08ú¢ *cascade08¢´*cascade08´¨ *cascade08¨≠*cascade08≠Æ *cascade08Æ±*cascade08±≤ *cascade08≤∂*cascade08∂º *cascade08º∆*cascade08∆« *cascade08« *cascade08 À *cascade08À”*cascade08”‘ *cascade08‘‹*cascade08‹ﬂ *cascade08ﬂ‡*cascade08‡Ê *cascade08ÊÍ*cascade08ÍÏ *cascade08ÏÛ*cascade08ÛÙ *cascade08Ùı*cascade08ıˆ *cascade08ˆ˙*cascade08˙˚ *cascade08˚É*cascade08ÉÖ *cascade08ÖÜ*cascade08Üá *cascade08áà*cascade08àâ *cascade08âê*cascade08êó *cascade08óõ*cascade08õü*cascade08
ü• •¶*cascade08
¶ß ß≠*cascade08≠Æ *cascade08Æ±*cascade08±≤ *cascade08≤∑*cascade08∑∏ *cascade08∏∫*cascade08∫ª *cascade08ª¿*cascade08¿¡ *cascade08¡√*cascade08√ƒƒ∆*cascade08∆« *cascade08«œ*cascade08œ– *cascade08–⁄*cascade08
⁄ﬁ ﬁ‚*cascade08‚Ö*cascade08
Öå åé*cascade08
éè èó*cascade08óò *cascade08òö*cascade08
öõ õü*cascade08ü† *cascade08†ß*cascade08
ß® ®µ*cascade08µ∂ *cascade08∂æ*cascade08
æ¿ ¿À*cascade08ÀÃ *cascade08Ã”*cascade08”‘ *cascade08‘›*cascade08›ﬁ *cascade08ﬁ·*cascade08·‚ *cascade08‚Ó*cascade08ÓÔ *cascade08Ô*cascade08
Û Û˜*cascade08
˜˘ ˘˝*cascade08˝Ü *cascade08Üâ*cascade08âØ *cascade08Ø≥*cascade08≥∏ *cascade08∏∫*cascade08∫ª *cascade08ª¿*cascade08¿‘ *cascade08‘÷*cascade08÷‚ *cascade08‚Ë*cascade08ËÒ *cascade08Òı *cascade08ı˘*cascade08˘ˇ *cascade08ˇÄ*cascade08ÄÅ *cascade08ÅÖ*cascade08Öï *cascade08ïñ*cascade08ñõ *cascade08õù*cascade08ùü *cascade08ü¢ *cascade08¢Õ*cascade08Õ’ *cascade08’÷ *cascade08÷Ÿ*cascade08Ÿ€ *cascade08€Í*cascade08ÍÎ *cascade08Î¯*cascade08¯˘ *cascade08˘˘*cascade08˘˚ *cascade082Xfile:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/train_model.py