ô%
import os
import numpy as np
import matplotlib.pyplot as plt
import tensorflow as tf
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
from sklearn.model_selection import train_test_split

# Import data loaders
import dataset_loader as heart_loader
import dataset_loader_lung as lung_loader
import dataset_loader_mix as mix_loader

# Configuration
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODELS_DIR = os.path.join(BASE_DIR, "..", "models")
OUTPUT_IMAGE = os.path.join(BASE_DIR, "..", "evaluation_results.png")
HEART_IMAGE = os.path.join(BASE_DIR, "..", "heart_evaluation.png")
LUNG_IMAGE = os.path.join(BASE_DIR, "..", "lung_evaluation.png")
TYPE_IMAGE = os.path.join(BASE_DIR, "..", "type_evaluation.png")

def evaluate_and_plot(name, X, y, model_name, ax):
    print(f"\n--- Evaluating {name} Model ---")
    
    model_path = os.path.join(MODELS_DIR, f"{model_name}.h5")
    
    if not os.path.exists(model_path):
        print(f"‚ùå Model not found: {model_path}")
        ax.text(0.5, 0.5, "Model Not Found", ha='center', va='center')
        ax.set_title(f"{name}: Model Missing")
        return

    # CNN-BiLSTM expects (samples, 64, 128, 1)
    if X.ndim == 3:
        X = X[..., np.newaxis]

    # Split data (using same seed as training to get the test set)
    _, X_test, _, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    try:
        model = tf.keras.models.load_model(model_path)
    except Exception as e:
        print(f"‚ùå Error loading model: {e}")
        ax.text(0.5, 0.5, "Load Error", ha='center', va='center')
        return

    # Predictions
    y_pred_prob = model.predict(X_test)
    y_pred = np.argmax(y_pred_prob, axis=1)
    
    # Calculate Accuracy
    acc = np.mean(y_pred == y_test)
    print(f"‚úÖ {name} Test Accuracy: {acc*100:.2f}%")

    # Confusion Matrix
    cm = confusion_matrix(y_test, y_pred)
    
    # Plot
    labels = ["Normal", "Abnormal"]
    if "Type" in name:
        labels = ["Heart", "Lung"]
        
    disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=labels)
    disp.plot(ax=ax, cmap=plt.cm.Blues, colorbar=False)
    ax.set_title(f"{name} Model\nAccuracy: {acc*100:.1f}%")

def main():
    # Setup Plot
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    fig.suptitle('Model Performance Evaluation (CNN-BiLSTM)', fontsize=16)

    # 1. Heart Model
    try:
        X, y = heart_loader.load_data(verbose=False)
        evaluate_and_plot("Heart", X, y, "heart_model", axes[0])
    except Exception as e:
        print(f"Skipping Heart: {e}")

    # 2. Lung Model
    try:
        X, y = lung_loader.load_lung_data(verbose=False)
        evaluate_and_plot("Lung", X, y, "lung_model", axes[1])
    except Exception as e:
        print(f"Skipping Lung: {e}")

    # 3. Type Classifier
    try:
        import dataset_loader_type as type_loader
        X, y = type_loader.load_type_data()
        evaluate_and_plot("Type Classifier", X, y, "type_classifier", axes[2])
    except Exception as e:
         print(f"Skipping Type Classifier: {e}")

    plt.tight_layout()
    plt.savefig(OUTPUT_IMAGE)
    print(f"\n‚ú® Combined results saved to: {OUTPUT_IMAGE}")

    # --- Save Individual Images ---
    
    # 1. Heart
    try:
        fig_h, ax_h = plt.subplots(figsize=(6, 5))
        X, y = heart_loader.load_data(verbose=False)
        evaluate_and_plot("Heart", X, y, "heart_model", ax_h)
        plt.tight_layout()
        fig_h.savefig(HEART_IMAGE)
        plt.close(fig_h)
        print(f"‚úÖ Heart evaluation saved to: {HEART_IMAGE}")
    except Exception as e:
        print(f"Skipping Heart Image: {e}")

    # 2. Lung
    try:
        fig_l, ax_l = plt.subplots(figsize=(6, 5))
        X, y = lung_loader.load_lung_data(verbose=False)
        evaluate_and_plot("Lung", X, y, "lung_model", ax_l)
        plt.tight_layout()
        fig_l.savefig(LUNG_IMAGE)
        plt.close(fig_l)
        print(f"‚úÖ Lung evaluation saved to: {LUNG_IMAGE}")
    except Exception as e:
        print(f"Skipping Lung Image: {e}")

    # 3. Type
    try:
        fig_t, ax_t = plt.subplots(figsize=(6, 5))
        import dataset_loader_type as type_loader
        X, y = type_loader.load_type_data()
        evaluate_and_plot("Type Classifier", X, y, "type_classifier", ax_t)
        plt.tight_layout()
        fig_t.savefig(TYPE_IMAGE)
        plt.close(fig_t)
        print(f"‚úÖ Type evaluation saved to: {TYPE_IMAGE}")
    except Exception as e:
        print(f"Skipping Type Image: {e}")

    print(f"\n‚ú® All evaluations complete!")

if __name__ == "__main__":
    main()
*cascade08B *cascade08B[*cascade08[± *cascade08±˘*cascade08˘‰ *cascade08‰Í *cascade08Íü *cascade08ü°*cascade08°ò	 *cascade08ò	¢	*cascade08¢	£	 *cascade08£	§	 *cascade08§	•	*cascade08•	¶	 *cascade08¶	ß	 *cascade08ß	®	*cascade08®	©	 *cascade08©	´	 *cascade08´	Ø	*cascade08Ø	∞	 *cascade08∞	±	*cascade08±	≤	 *cascade08≤	¥	*cascade08¥	µ	 *cascade08µ	∂	*cascade08∂	∑	 *cascade08∑	∏	*cascade08∏	π	 *cascade08π	º	*cascade08º	ø	*cascade08ø	–	 *cascade08–	—	*cascade08—	”	 *cascade08”	’	*cascade08’	◊	 *cascade08◊	ÿ	 *cascade08ÿ	‰	*cascade08‰	Â	*cascade08Â	Ê	 *cascade08Ê	Í	*cascade08Í	Î	 *cascade08Î	Ï	 *cascade08Ï	Ó	*cascade08Ó	Ô	 *cascade08Ô	Û	*cascade08Û	Ù	 *cascade08Ù	ı	*cascade08ı	¥ *cascade08¥º *cascade08º∆*cascade08∆« *cascade08«…*cascade08…  *cascade08 À*cascade08ÀÃ *cascade08Ã– *cascade08–÷*cascade08÷ú *cascade08úû*cascade08û¢ *cascade08¢§*cascade08§• *cascade08•ß*cascade08ß® *cascade08®©*cascade08©™ *cascade08™Æ*cascade08ÆØ *cascade08Ø≤*cascade08≤≥ *cascade08≥µ *cascade08µ∑ *cascade08∑∏ *cascade08∏æ*cascade08æŒ *cascade08Œ‘*cascade08‘’ *cascade08’⁄*cascade08⁄ﬁ *cascade08ﬁﬂ *cascade08ﬂË*cascade08ËÈ*cascade08ÈÎ*cascade08Î∆ *cascade08∆±*cascade08±Ù *cascade08Ùı*cascade08ıˆ *cascade08ˆ˜*cascade08˜¯ *cascade08¯˘*cascade08˘¯ *cascade08¯ˇ*cascade08ˇÄ *cascade08ÄÇ*cascade08Çæ *cascade08æ‹ *cascade08‹È*cascade08ÈÙ *cascade08Ùí *cascade08íº *cascade08º…*cascade08…Ã *cascade08ÃË *cascade08ËÓ *cascade08Ó¸ *cascade08¸Ø *cascade08Ø∂ *cascade08∂∫*cascade08∫« *cascade08«‹ *cascade08‹Û *cascade08Û˛*cascade08˛à *cascade08àí*cascade08íì *cascade08ìõ*cascade08õú *cascade08ú§ *cascade08§⁄ *cascade08⁄‰*cascade08‰Â *cascade08ÂÈ*cascade08ÈΩ *cascade08Ω‰*cascade08‰Â *cascade08Â¯*cascade08¯˘ *cascade08˘É*cascade08ÉÖ *cascade08ÖÕ*cascade08ÕŒ *cascade08Œà*cascade08àä *cascade08äË*cascade08ËÈ *cascade08È*cascade08Ò *cascade08Ò¿*cascade08¿¡ *cascade08¡»*cascade08»… *cascade08…˚*cascade08˚¸ *cascade08¸á*cascade08áà *cascade08à±*cascade08±≤ *cascade08≤Ô*cascade08ÔÒ *cascade08ÒÇ*cascade08ÇÉ *cascade08É¥*cascade08¥µ *cascade08µ∏*cascade08∏π *cascade08π†*cascade08†° *cascade08°±*cascade08±≤ *cascade08≤“*cascade08“” *cascade08”Ú*cascade08ÚÛ *cascade08Û˘*cascade08˘˙ *cascade08˙¸*cascade08¸˝ *cascade08˝Ä *cascade08Ä å  *cascade08å ç *cascade08ç é  *cascade08é Ó *cascade08Ó Ô  *cascade08Ô ì#*cascade08ì#î# *cascade08î#Ã#*cascade08Ã#Õ# *cascade08Õ#Î#*cascade08Î#Ú# *cascade08Ú#Î$*cascade08Î$ô% *cascade082gfile:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/evaluate_model_performance.py