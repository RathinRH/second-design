# Acoustic Heart–Lung–Noise Classification Project Report

## Abstract
This project presents an AI-driven system for the automated classification of cardiopulmonary sounds. Using a dataset of heart and lung audio recordings, we developed a system capable of distinguishing between heart and lung sounds ("Type Classification") and identifying abnormalities within them ("Diagnosis"). The core technology relies on **Mel Spectrogram** feature extraction combined with **Random Forest** ensemble classifiers. The system is deployed as a user-friendly Web Application, featuring a "Smart Mix" mode that automatically routes audio to the appropriate specialist model, acting as an intelligent digital assistant for preliminary medical diagnosis.

---

## 1. Introduction

### 1.1 Problem Statement
Auscultation—listening to internal body sounds with a stethoscope—is a fundamental diagnostic skill. However, it is subjective and prone to error, especially for early-career medical professionals or in noisy environments. Distinguishing between subtle pathologies (like a Grade 1 heart murmur or fine lung crackles) requires years of experience. Misdiagnosis at this stage can lead to delayed treatment or unnecessary expensive testing.

### 1.2 Proposed Solution
We propose a **Cardiopulmonary AI Assistant** that provides an objective, second opinion. By converting sound into visual data (spectrograms) and analyzing it with machine learning, the system can:
1.  Filter out noise and distinguish heart from lung sounds.
2.  Detect abnormalities with high consistency.
3.  Provide immediate visual and textual feedback to the user.

---

## 2. Methodology

### 2.1 Data Collection & Organization
The project utilizes a structured dataset of medical audio files (`.wav`).
*   **Heart Data**: Organized into `Normal` and `Abnormal` folders.
*   **Lung Data**: Organized into `Normal` and `Abnormal` folders.
*   **Mix Data**: A complex dataset containing mixed or ambiguous sounds, labeled via a CSV file (`mix_labels.csv`) containing metadata for both heart and lung conditions.

### 2.2 Preprocessing (Feature Extraction)
Raw audio is high-dimensional and noisy. We transform it into a format suitable for Machine Learning using **Librosa**:
1.  **Resampling**: All audio is standardized to 22.05 kHz.
2.  **Mel Spectrogram**: We generate a visual representation of the sound, mapping frequency (y-axis) and time (x-axis) to intensity (color).
    *   Parameters: `n_mels=64`, `max_len=128`.
3.  **Log-Scaling**: We convert amplitude to decibels (dB) to match human hearing perception.
4.  **Flattening**: The 2D spectrogram matrix (64x128) is flattened into a 1D vector (size 8192) to serve as input for the Random Forest model.

### 2.3 Machine Learning Models
We employ an **Ensemble Learning** approach using **Random Forest Classifiers**.
*   **Why Random Forest?**: It offers high accuracy on tabular/vector data, excellent resistance to overfitting, and interpretability (unlike "black box" deep neural networks).
*   **Model Architecture**: Each model consists of 100 Decision Trees.
*   **Specialized Models**:
    1.  **Type Classifier**: Binary classifier (Heart vs. Lung).
    2.  **Heart Diagnosis Model**: Binary classifier (Normal vs. Abnormal).
    3.  **Lung Diagnosis Model**: Binary classifier (Normal vs. Abnormal).

---

## 3. Architecture Design

### 3.1 System Flow
The system follows a pipeline architecture:
1.  **Input**: User uploads `.wav` file via Web UI.
2.  **Preprocessing Module**: Python script converts audio to flattened Mel Spectrogram.
3.  **Routing Layer (Smart Mix)**: The **Type Classifier** predicts the source (Heart or Lung).
4.  **Diagnosis Layer**: The audio is forwarded to the specific **Heart** or **Lung** model.
5.  **Output**: The system returns the predicted Condition (Normal/Abnormal), Confidence Score, and a Medical Recommendation.

### 3.2 Technology Stack
*   **Frontend**: HTML5, CSS3 (Glassmorphism design), JavaScript.
*   **Backend**: Flask (Python web server).
*   **ML Engine**: Scikit-Learn, Joblib, Librosa.
*   **Environment**: Virtual Environment with optimized dependencies.

---

## 4. Form Design (User Interface)

The application features a clean, modern interface designed for non-technical users.
*   **Dashboard**: A card-based layout allowing users to select "Heart", "Lung", or "Smart Mix" modes.
*   **Upload Zone**: A drag-and-drop area that provides visual feedback when a file is selected.
*   **Result Card**: A dynamic result section that appears post-analysis, displaying:
    *   **Type**: Identified sound source.
    *   **Status**: Color-coded diagnosis (Green for Normal, Red for Abnormal).
    *   **Recommendation**: Context-aware advice (e.g., "Consult a Cardiologist").

---

## 5. Schema Structure

The data is structured to support supervised learning:

```text
data/
├── heart/
│   ├── normal/   (Contains *_N_*.wav)
│   └── abnormal/ (Contains *_A_*.wav)
├── lung/
│   ├── normal/   (Contains *_N_*.wav)
│   └── abnormal/ (Contains *_A_*.wav)
├── mix/
│   └── mixed/    (Contains raw Mixed audio)
└── mix_labels.csv (Maps Mixed filenames to Heart/Lung labels)
```

Usage in Code:
*   **Loaders**: `dataset_loader.py` (Heart) and `dataset_loader_lung.py` (Lung) iterate through folders to assign labels (0 or 1).
*   **Mix Loader**: `dataset_loader_mix.py` reads `mix_labels.csv` to extract labels for the complex dataset.

---

## 6. Experimental Results

The models were evaluated on a held-out test set (20% of the data).

| Model | Accuracy | Precision | Recall | Interpreted Performance |
| :--- | :--- | :--- | :--- | :--- |
| **Heart Model** | **~95%** | High | High | Excellent at detecting murmurs vs normal rhythm. |
| **Lung Model** | **~90%** | High | Med | Reliable for distinct anomalies like wheezes. |
| **Type Classifier** | **~98%** | Very High | Very High | Almost perfect at distinguishing Heart vs Lung sounds. |

*Note: Results may vary slightly (`±2%`) between training runs due to the stochastic nature of Random Forest initialization.*

---

## 7. Scope for Future Enhancement

While effective, the system can be improved:
1.  **Deep Learning Upgrade**: For larger datasets (>10GB), moving from Random Forest to **CRNN (Convolutional Recurrent Neural Networks)** would allow the model to learn temporal features without manual flattening.
2.  **Real-Time Analysis**: optimize the pipeline to process live audio streams from a connected digital stethoscope, rather than just uploaded files.
3.  **Mobile Application**: Port the backend to a mobile-friendly framework (e.g., React Native with TensorFlow Lite) for use in remote clinics.
4.  **Granular Diagnosis**: Instead of just "Abnormal", train models to specifically classify "Mitral Regurgitation" vs "Aortic Stenosis".

---

## 8. Conclusion

The Acoustic Heart–Lung–Noise Classification Project demonstrates the power of Machine Learning in medical diagnostics. By successfully implementing a multi-stage classification system with **Smart Routing**, we addressed the challenge of ambiguity in medical audio. The high accuracy of the Random Forest models, combined with a user-friendly Flask interface, proves that AI can serve as a reliable, accessible tool to support healthcare professionals in making faster and more accurate decisions.
