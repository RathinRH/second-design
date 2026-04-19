# Acoustic Heart–Lung–Noise Classification Project
## Comprehensive Guide

Welcome to the **Acoustic Heart–Lung–Noise Classification Project**. This document is designed to give you a complete understanding of the project, from its high-level purpose to its technical inner workings.

---

## 1. Project Overview
**What is this?**
This is an AI-powered medical diagnostic tool designed to analyze audio recordings of heart and lung sounds. It acts like a "Digital Stethoscope," listening to audio files and identifying potential abnormalities.

**The Problem:**
Diagnosing heart and lung diseases through auscultation (listening with a stethoscope) is subjective and difficult. It requires years of training, and even experts can disagree on what they hear. Subtle abnormalities like a faint heart murmur or a specific type of lung crackle can be easily missed.

**The Solution:**
Our project uses **Deep Learning** to provide an objective, data-driven second opinion. It can:
-   Distinguish between Heart, Lung, and Background Noise.
-   Detect abnormalities in Heart sounds (e.g., Murmurs).
-   Detect abnormalities in Lung sounds (e.g., COPD, Crackles).
-   Handle complex "Mixed" audio that contains both heart and lung sounds or noise.

---

## 2. How It Works (The "Smart Mix" Workflow)
The most unique feature of this project is its intelligent routing system, which prevents "Square peg in a round hole" errors (e.g., trying to diagnose a lung disease using a heart model).

**Step-by-Step Flow:**
1.  **Input:** The user uploads an audio file (`.wav`).
2.  **Triage (Type Classifier):** The AI first asks: *"What am I listening to?"*
    -   Is it a Heart sound?
    -   Is it a Lung sound?
3.  **Routing:** Based on the answer, the audio is sent to a **Specialist Model**.
    -   Heart sounds $\rightarrow$ **Heart Model**
    -   Lung sounds $\rightarrow$ **Lung Model**
4.  **Diagnosis:** The specialist model analyzes the specific features of that sound type and produces a diagnosis (Normal vs. Abnormal).
5.  **Result:** The user sees the detected type, the diagnosis, and a confidence score.

---

## 3. Technical Architecture
We use state-of-the-art **Audio Deep Learning** techniques.

### A. The "Ears": Librosa & Mel Spectrograms
Computers cannot "hear" sound; they can only "see" data.
-   We use the **Librosa** library to convert raw audio waves into **Mel Spectrograms**.
-   **Spectrograms** are visual images that represent sound frequency over time.
-   This allows us to treat audio analysis as an **Image Recognition** problem.

### B. The "Brain": CRNN (Convolutional Recurrent Neural Network)
We use a hybrid neural network architecture that combines two powerful types of AI:

1.  **CNN (Convolutional Neural Network):**
    -   *Role:* The "Spatial" Analyzer.
    -   *Function:* Scans the spectrogram image to find identifying features (like the specific visual pattern of a crackle or wheeze).
    
2.  **Bi-Directional LSTM (Long Short-Term Memory):**
    -   *Role:* The "Temporal" Analyzer.
    -   *Function:* Listens to the sequence of sounds over time. It understands rhythm and timing (e.g., the specific "Lub-Dub" rhythm of a heart).
    -   *Bi-Directional:* It looks at the audio both forwards and backwards to get full context.

### C. The Tech Stack
-   **Language:** Python 3.10
-   **Web Framework:** Flask (serves the UI and API)
-   **ML Framework:** TensorFlow / Keras
-   **Audio Library:** Librosa
-   **Frontend:** HTML5, CSS3 (Modern "Glassmorphism" design), JavaScript

---

## 4. Project Structure (For Developers)

The codebase is organized in `src/` for clarity:

### 📂 Core Application
-   **`app.py`**: The main entry point. Runs the Flask web server, loads models, and handles user format.
-   **`templates/index.html`**: The user interface.

### 🧠 Model Training
-   **`train_model.py`**: Trains the Heart Model (CRNN).
-   **`train_lung_model.py`**: Trains the Lung Model (CRNN).
-   **`train_type_classifier.py`**: Trains the "Router" (CNN) that distinguishes Heart vs. Lung.
-   **`train_mix_model.py`**: Trains the model for mixed/noisy audio.

### 💾 Data Handling
-   **`dataset_loader*.py`**: Scripts to load audio files, convert them to spectrograms, and prepare them for training.
-   **`organize_data.py`**: Helper scripts to structure raw data folders.

### 📊 Verification
-   **`evaluate_model_performance.py`**: Calculates accuracy metrics and generates confusion matrices (`evaluation_results.png`) to prove model performance.

---

## 5. Summary
This project is not just a simple classifier; it is a **multi-stage intelligent system**. By combining specialized models with a smart routing layer, it achieves higher accuracy and reliability than using a single "one-size-fits-all" model.
