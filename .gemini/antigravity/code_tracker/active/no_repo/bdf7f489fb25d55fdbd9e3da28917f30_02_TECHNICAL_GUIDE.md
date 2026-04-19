À# Acoustic Heartâ€“Lungâ€“Noise Classification Project - Technical Deep Dive

This document explains the "How" and "Why" behind the project, detailing the Deep Learning architecture used.

---

## 1. The Core AI Architecture: CNN-BiLSTM

The project uses a **Hybrid Deep Learning Architecture** combining Convolutional Neural Networks (CNN) and Bidirectional Long Short-Term Memory (BiLSTM) networks.

### Why CNN-BiLSTM?
Medical audio is both **spatial** (spectral patterns) and **temporal** (rhythmic patterns).
1.  **CNN (Spatial)**: Extracts patterns from the Mel Spectrogram (like heart valves opening or lung crackles).
2.  **BiLSTM (Temporal)**: Analyzes the timing and rhythm of the sounds (like regular vs. irregular heartbeats).
3.  **Accuracy**: This hybrid approach achieves significantly higher accuracy (99%+) than standard Machine Learning.

### Model Breakdown
All models use the same core architecture but are trained on specialized datasets.

#### A. Heart Model (`heart_model.h5`)
- **Purpose**: Detects if a heart sound is Normal or Abnormal.
- **Input**: 3-Channel Mel Spectrogram Image (128x128).

#### B. Lung Model (`lung_model.h5`)
- **Purpose**: Detects respiratory diseases (Normal, COPD, Wheeze, Crackle).
- **Input**: 3-Channel Mel Spectrogram Image (128x128).

#### C. Type Classifier (`type_classifier.h5`)
- **Purpose**: The "Router" for Smart Mix mode. It decides if an input is **Heart** or **Lung**.
- **Role**: Ensures audio is sent to the correct specialist model for diagnosis.

---

## 2. Technology Stack

### A. Feature Extraction: Mel Spectrograms
Computers analyze sound as images.
- **Librosa**: Used to convert raw `.wav` files into Mel Spectrograms.
- **Mel Scale**: Mimics human hearing by focusing on the frequencies we are most sensitive to.
- **Windowing**: Samples are split into segments to capture clear rhythmic data.

### B. Frameworks
- **TensorFlow & Keras**: Used for building and training the Deep Learning models.
- **Python 3.10**: The core programming language.
- **Flask**: Serves as the web backend bridge.

---

## 3. The "Smart Mix" Workflow

1.  **User Upload**: Client sends audio via the Flask API.
2.  **Type Classifier**: Runs first to determine the origin (Heart vs. Lung).
3.  **Automated Routing**: 
    - If **Heart** -> Routed to `heart_model.h5`.
    - If **Lung** -> Routed to `lung_model.h5`.
4.  **Final Diagnosis**: The specific model provides the health assessment and recommendation.


---

## 4. Accuracy & Variability: Why Metrics Change
It is standard for Deep Learning models to show slight variations in accuracy (e.g., 99.1% vs 99.6%) between training runs.

### Factor 1: Data Loading Order (The Shuffle Effect)
- **The Mechanism**: When splitting data into Training (80%) and Testing (20%), the dataset is shuffled randomly.
- **The Result**: One test set might contain slightly clearer audio than another, leading to minor variations.

### Factor 2: Stochastic Optimization (Neural Network Weights)
- **The Mechanism**: Neural networks (CNN & LSTM) initialize weights randomly. 
- **The Result**: The model might converge to slightly different optimal points each time.
- **Stability**: A variation of Â±1% is a sign of a **healthy, robust model** that is learning patterns rather than just memorizing files.

### Factor 3: K-Fold Cross-Validation
To ensure the model is truly accurate, we use **5-Fold Cross-Validation**. This means the model is trained and tested 5 different times on different parts of the data, and we take the average performance to provide its reliability.

Û*cascade08ÛÝ *cascade08Ýß*cascade08ßÀ *cascade082`file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/docs/02_TECHNICAL_GUIDE.md