Ê
import numpy as np
import os
import sys
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout, BatchNormalization, Reshape, Bidirectional, LSTM
from tensorflow.keras.optimizers import Adam
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix

# Add src to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from dataset_loader_mix import load_mix_data

# Set Seeds
SEED = 42
np.random.seed(SEED)
tf.random.set_seed(SEED)

def train():
    print("üöÄ Training Mix Model (CNN-BiLSTM)...")
    
    # Load Data
    try:
        X, y = load_mix_data()
    except Exception as e:
        print(f"‚ùå Error loading data: {e}")
        return

    if len(X) == 0:
        print("‚ùå No data loaded.")
        return

    # Preprocessing
    # Data is already (samples, 128, 128, 3)
    
    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=SEED, stratify=y)
    
    # Model Architecture: Hybrid CNN-BiLSTM
    input_shape = (128, 128, 3)
    
    model = Sequential([
        # CNN Block 1
        Conv2D(32, (3, 3), activation='relu', padding='same', input_shape=input_shape),
        BatchNormalization(),
        MaxPooling2D((2, 2)),
        Dropout(0.2),
        
        # CNN Block 2
        Conv2D(64, (3, 3), activation='relu', padding='same'),
        BatchNormalization(),
        MaxPooling2D((2, 2)),
        Dropout(0.2),
        
        # CNN Block 3
        Conv2D(128, (3, 3), activation='relu', padding='same'),
        BatchNormalization(),
        MaxPooling2D((2, 2)),
        Dropout(0.3),
        
        # Reshape for RNN
        tf.keras.layers.Permute((2, 1, 3)),
        Reshape((16, 16 * 128)),
        
        # BiLSTM
        Bidirectional(LSTM(64, return_sequences=True)),
        Dropout(0.3),
        Bidirectional(LSTM(32)),
        Dropout(0.3),
        
        # Dense
        Dense(64, activation='relu'),
        Dropout(0.3),
        Dense(2, activation='softmax')
    ])
    
    optimizer = Adam(learning_rate=0.0001)
    model.compile(optimizer=optimizer, loss='sparse_categorical_crossentropy', metrics=['accuracy'])
    
    model.summary()
    
    # Train
    print("‚è≥ Training model...")
    history = model.fit(
        X_train, y_train,
        epochs=30,
        batch_size=16,
        validation_data=(X_test, y_test),
        verbose=1
    )
    
    # Evaluate
    loss, acc = model.evaluate(X_test, y_test, verbose=0)
    print(f"\n‚úÖ MIX Model Accuracy: {acc*100:.2f}%")
    
    y_pred_prob = model.predict(X_test)
    y_pred = np.argmax(y_pred_prob, axis=1)
    
    print("\nClassification Report:\n")
    print(classification_report(y_test, y_pred))
    
    # Save
    os.makedirs("models", exist_ok=True)
    model_path = "models/mix_model.h5"
    model.save(model_path)
    print(f"üíæ Model saved to {model_path}")

if __name__ == "__main__":
    train()
*cascade08 4 *cascade0848*cascade0889 *cascade089;*cascade08;< *cascade08<D*cascade08DF *cascade08FK KN*cascade08NO OR*cascade08RS SW*cascade08WX XY*cascade08YZ Z[*cascade08[b bk*cascade08kl ln*cascade08no op*cascade08pr rx*cascade08xy y}*cascade08}~ ~í*cascade08
íö ö£*cascade08
£§ §©*cascade08
©´ ´¥*cascade08
¥∂ ∂º*cascade08
ºΩ Ω∆*cascade08
∆« «ﬂ*cascade08
ﬂ‡ ‡‚*cascade08
‚„ „Ú*cascade08
ÚÛ Ûî*cascade08
îï ï°*cascade08
°¢ ¢ß*cascade08
ß∂ ∂π*cascade08π∫ *cascade08∫º*cascade08
ºΩ Ωæ *cascade08
æ¿ ¿≈*cascade08
≈Õ Õœ*cascade08œ– *cascade08–—*cascade08—“ *cascade08“‘*cascade08
‘’ ’◊ *cascade08◊ÿ*cascade08
ÿŸ Ÿ€*cascade08
€‹ ‹›*cascade08
›Ê ÊÁ*cascade08
ÁË ËÈ*cascade08
ÈÍ ÍÎ*cascade08
ÎÓ ÓÚ*cascade08
Ú¸ ¸˝*cascade08
˝˛ ˛Ä*cascade08
ÄÅ ÅÑ*cascade08
Ñâ âã*cascade08
ãç çé*cascade08
éê êë*cascade08
ëí íì*cascade08
ìî îñ*cascade08
ñó óò*cascade08òô *cascade08ôö*cascade08
öõ õú*cascade08
úù ùü*cascade08
ü† †¢*cascade08
¢§ §¨ *cascade08¨≠*cascade08≠ˆ *cascade08
ˆï ï¶*cascade08¶*cascade08¢ *cascade08¢¨*cascade08¨œ *cascade08œ›*cascade08
›· ·ı*cascade08ı–*cascade08
–“ “Â*cascade08
ÂË ËÔ*cascade08
Ô Ú*cascade08
ÚÛ Û˘*cascade08
˘˙ ˙˛*cascade08
˛ˇ ˇÇ *cascade08ÇÉ*cascade08ÉÑ *cascade08Ñá*cascade08áà *cascade08àâ*cascade08âñ *cascade08
ñó óü*cascade08
ü† †• *cascade08•ß*cascade08
ß® ®©*cascade08©™ *cascade08™´ *cascade08´¨*cascade08¨Æ *cascade08ÆØ *cascade08Ø≤*cascade08
≤∑ ∑∫ *cascade08∫º*cascade08ºΩ *cascade08Ωæ*cascade08
æø ø¿*cascade08¿¡ *cascade08¡¬*cascade08¬√ *cascade08√≈*cascade08≈∆ *cascade08∆…*cascade08
…‘ ‘◊*cascade08
◊‹ ‹ﬁ *cascade08ﬁ‡*cascade08
‡‚ ‚Ê*cascade08
ÊË ËÏ*cascade08
ÏÄ ÄÑ*cascade08
ÑÃ ÃÕ *cascade08
Õ⁄ ⁄ﬁ*cascade08
ﬁﬂ ﬂÎ*cascade08
ÎÌ ÌÒ*cascade08ÒÛ*cascade08
Û˜ ˜Ñ	*cascade08
Ñ	Ö	 Ö	â	*cascade08
â	ä	 ä	ë	*cascade08
ë	í	 í	û	*cascade08
û	†	 †	§	*cascade08§	≥	 *cascade08≥	∂	*cascade08∂	Ω	 *cascade08Ω	æ	*cascade08
æ	¡	 ¡	≈	*cascade08
≈	«	 «	À	*cascade08À	–	*cascade08
–	—	 —	ÿ	*cascade08ÿ	Ÿ	 *cascade08
Ÿ	⁄	 ⁄	€	*cascade08
€	›	 ›	Í	*cascade08
Í	Î	 Î	Ò	*cascade08
Ò	Ú	 Ú	Ù	*cascade08
Ù	ı	 ı	ˆ	*cascade08
ˆ	¯	 ¯	˙	*cascade08˙	ˇ	 *cascade08ˇ	Ç
*cascade08Ç
É
*cascade08É
ä
*cascade08
ä
ã
 ã
ì
*cascade08ì
î
 *cascade08î
ò
*cascade08ò
ô
 *cascade08ô
ú
*cascade08ú
ù
 *cascade08ù
†
*cascade08
†
°
 °
•
*cascade08•
¶
 *cascade08¶
ß
*cascade08
ß
®
 ®
Ø
*cascade08
Ø
∞
 ∞
≤
*cascade08
≤
≥
 ≥
∂
*cascade08
∂
∑
 ∑
∫
*cascade08
∫
ª
 ª
Ω
*cascade08Ω
æ
*cascade08
æ
ø
 ø
¿
*cascade08
¿
¡
 ¡
¬
*cascade08
¬
√
 √
 
*cascade08
 
À
 À
Ã
*cascade08
Ã
Õ
 Õ
‘
*cascade08
‘
’
 ’
⁄
*cascade08
⁄
‹
 ‹
ﬂ
*cascade08ﬂ
‡
 *cascade08‡
·
*cascade08·
‚
 *cascade08‚
Ê
*cascade08
Ê
Á
 Á
Ë
*cascade08
Ë
È
 È
˘
*cascade08˘
˙
 *cascade08˙
˛
*cascade08˛
ˇ
 *cascade08ˇ
ç*cascade08
çè èë*cascade08
ëï ïõ*cascade08õú *cascade08úø*cascade08
ø¿ ¿…*cascade08
…   Œ*cascade08
Œœ œ—*cascade08—“ *cascade08“Í*cascade08ÍÎ *cascade08ÎÓ*cascade08
ÓÒ Òˆ*cascade08
ˆ˜ ˜˛*cascade08
˛ˇ ˇÅ*cascade08
ÅÇ ÇÖ*cascade08
Öç çè *cascade08èë*cascade08
ëí íö*cascade08
öõ õú*cascade08
úû ûü*cascade08
ü† †Œ*cascade08
Œœ œ’*cascade08’÷ *cascade08÷Ÿ*cascade08
Ÿ‰ ‰ı*cascade08ıˆ *cascade08ˆô*cascade08ôö *cascade08öú*cascade08úù *cascade08ùü*cascade08ü† *cascade08†£*cascade08£• *cascade08•ß*cascade08
ß® ®≠*cascade08
≠Æ Æ±*cascade08
±≤ ≤∏*cascade08∏∫ *cascade08∫ª*cascade08
ªæ æ¿*cascade08
¿∆ ∆Õ*cascade08ÕŒ*cascade08Œœ*cascade08
œ– –◊*cascade08◊ÿ *cascade08ÿà*cascade08àâ *cascade08â©*cascade08©™ *cascade08™¿*cascade08
¿¡ ¡∆*cascade08
∆« «’*cascade08
’◊ ◊‚*cascade08
‚Ì ÌÓ*cascade08Ó *cascade08Û*cascade08ÛÙ *cascade08Ù˙ *cascade08˙¸*cascade08¸Ä *cascade08ÄÅ *cascade08ÅÑ*cascade08ÑÖ *cascade08Öñ*cascade08ñò *cascade08òô*cascade08ôõ *cascade08õû*cascade08ûü *cascade08ü¥*cascade08¥µ *cascade08µ¡*cascade08¡¬ *cascade08¬ƒ*cascade08ƒ≈ *cascade08≈∆*cascade08∆» *cascade08»Œ*cascade08Œœ *cascade08œ„*cascade08„‰ *cascade08‰Á*cascade08ÁË *cascade08Ëˇ*cascade08ˇÄ *cascade08ÄÑ*cascade08ÑÖ *cascade08Öû*cascade08ûü *cascade08ü¡*cascade08¡¬ *cascade08¬√*cascade08√ƒ *cascade08ƒ»*cascade08»… *cascade08…‘*cascade08‘’ *cascade08’€*cascade08€‹ *cascade08‹Â*cascade08ÂÁ *cascade08Áé*cascade08éè *cascade08èê*cascade08êë *cascade08ëï*cascade08ïñ *cascade08ñô*cascade08ôö *cascade08öù*cascade08ùû *cascade08ûü*cascade08ü† *cascade08†≤*cascade08≤π *cascade08πª*cascade08ªø *cascade08ø÷*cascade08÷◊ *cascade08◊ÿ*cascade08ÿŸ *cascade08Ÿ›*cascade08›ﬁ *cascade08ﬁ„*cascade08„‰ *cascade08‰Ë*cascade08ËÎ *cascade08ÎÔ*cascade08
Ô ˆ*cascade08ˆ˜*cascade08˜ç*cascade08
çé éõ*cascade08õú *cascade08ú†*cascade08†¢ *cascade08¢¨*cascade08
¨≠ ≠º*cascade08
ºΩ ΩÀ*cascade08
À— —Â*cascade08
ÂÚ ÚÛ*cascade08
ÛÙ Ùˆ*cascade08
ˆÑ ÑÖ*cascade08
ÖÜ Üâ*cascade08
âä äç*cascade08çé *cascade08éè*cascade08
èê êì*cascade08
ìô ôú*cascade08
ú° °¢*cascade08
¢£ £≠*cascade08
≠∑ ∑¡*cascade08
¡— —“*cascade08
“‘ ‘◊*cascade08
◊€ €Ê*cascade08
ÊË ËÎ*cascade08
Î Ò*cascade08
ÒÛ Û˘*cascade08
˘˙ ˙˛*cascade08
˛Ñ ÑÜ*cascade08Üá *cascade08áà *cascade08àä*cascade08
äã ãå*cascade08åç*cascade08çè*cascade08
èê êï*cascade08
ïñ ñò*cascade08òù*cascade08
ùû ûü*cascade08üß*cascade08
ß® ®º*cascade08
ºø ø¡*cascade08¡‰*cascade08
‰Î ÎÛ*cascade08
ÛÙ Ùı*cascade08
ı˜ ˜¯*cascade08
¯˙ ˙˚*cascade08
˚Ñ Ñå*cascade08åç *cascade08çê*cascade08
êë ëì*cascade08
ìî îññö*cascade08
ö† †°*cascade08
°¢ ¢ß*cascade08ß®
®¨ ¨Ø*cascade08
Ø∞ ∞±*cascade08
±ª ª *cascade08
 À ÀÃ *cascade08ÃÆ*cascade08Æ∞ *cascade08
∞± ±ø*cascade08
ø¿ ¿≈*cascade08
≈∆ ∆„*cascade08
„‰ ‰à*cascade08
àã ãè*cascade08èë *cascade08ëï*cascade08ïõ *cascade08õõ*cascade08õû *cascade08û°*cascade08°« *cascade08«À*cascade08À– *cascade08–“*cascade08“” *cascade08”ÿ*cascade08ÿÍ *cascade08ÍÏ*cascade08Ï¯ *cascade08¯˛*cascade08˛á *cascade08áã *cascade08ãè*cascade08èï *cascade08ïñ*cascade08ñó *cascade08óõ*cascade08õ´ *cascade08´¨*cascade08¨± *cascade08±Ω*cascade08Ωæ *cascade08æ¿*cascade08¿¡ *cascade08¡ƒ*cascade08ƒ∆ *cascade08∆’*cascade08’÷ *cascade08÷„*cascade08„Ê *cascade082\file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/train_mix_model.py