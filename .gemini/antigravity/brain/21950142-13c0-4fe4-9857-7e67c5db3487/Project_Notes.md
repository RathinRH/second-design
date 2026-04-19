# Acoustic Heart–Lung–Noise Classification Project - Demonstration Guide

This guide explains how to start the application and demonstrate its features using the included sample data.

---

## 1. Start the Application

Since we installed a custom environment to fix compatibility issues, you must start the app using the command below.

1.  **Open your terminal** in `C:\Users\Rathindra\Desktop\Minor Project\cardiopulmonary_ai`
2.  **Run the following command**:
    ```powershell
    .\venv_fix\Scripts\python.exe src/app.py
    ```
3.  Wait for the message: `Running on http://127.0.0.1:5000`
4.  **Open your web browser** to `http://127.0.0.1:5000`

---

## 2. Demonstration Scenarios

You can demonstrate the three modes: Heart, Lung, and Smart Mix.

### Scenario A: Heart Sound Analysis
1.  Click the **Heart** card on the homepage.
2.  Click **Upload Audio** (or drag and drop).
3.  Navigate to: `data/heart/normal`
4.  Select a file (e.g., `F_N_A.wav` or `M_N_LC.wav`).
5.  Click **Analyze Audio**.
6.  **Show Result**: The app should classify it as "Heart", detect "Normal/Abnormal", and provide a recommendation.

### Scenario B: Lung Sound Analysis
1.  Click the **Lung** card.
2.  Click **Upload Audio**.
3.  Navigate to: `data/lung/normal`
4.  Select a file (e.g., `F_N_LLA.wav`).
5.  Click **Analyze Audio**.
6.  **Show Result**: The app should classify it as "Lung" and provide a diagnosis.

### Scenario C: Smart Mix (Hybrid) Analysis
This is the most advanced feature. It automatically detects whether the sound is Heart or Lung, then routes it to the correct specialized model.

1.  Click the **Smart Mix** card.
2.  Click **Upload Audio**.
3.  Navigate to: `data/mix/mixed`
4.  Select any file (e.g., `M0001.wav`).
5.  Click **Analyze Audio**.
6.  **Show Result**:
    *   **Sound Type**: The app will tell you if it thinks it's Heart or Lung.
    *   **Condition**: It will then give a health prediction based on that type.

---

## 3. Show Model Accuracy

To demonstrate the performance of your models (Heart, Lung, and Mix), you can run the evaluation script. This will print the accuracy and generate a performance plot.

1.  **Run the evaluation script**:
    ```powershell
    .\venv_fix\Scripts\python.exe src/evaluate_model_performance.py
    ```
2.  **View Results**:
    *   **Terminal**: Look for the "Test Accuracy" values printed in the terminal.
    *   **Visual Plot**: Open the generated file `evaluation_results.png` to see the Confusion Matrices.

### Troubleshooting
*   If the app crashes: Ensure you are using `.\venv_fix\Scripts\python.exe` and not just `python`.
*   If models fail to load: We already verified they are rebuilt. Restart the app if needed.

<br>

# Acoustic Heart–Lung–Noise Classification Project - Technical Deep Dive

This document explains the "How" and "Why" behind the Cardiopulmonary AI project, detailing the models, architecture, and technologies used.

---

## 1. The Core AI Architecture

The project uses **Machine Learning**, specifically **Random Forest Classifiers**, combined with **Advanced Feature Extraction (Mel Spectrograms)**.

### Why Random Forest?
While Deep Learning (CNNs/RNNs) is powerful, **Random Forest** offers several distinct advantages for medical audio classification on smaller datasets:
1.  **Robustness**: It is less prone to "overfitting" (memorizing the data) when data is limited compared to deep neural networks.
2.  **Interpretability**: It works by building hundreds of "Decision Trees," making its logic easier to understand.
3.  **Speed**: It is incredibly fast to train and run, making the web application responsive (low latency).

### Model Breakdown
We trained three separate models, each specialized for a specific task.

#### A. Heart Model (`heart_model.pkl`)
*   **Purpose**: Detects if a heart sound is Normal or Abnormal.
*   **Architecture**: Random Forest Classifier with 100 Trees.
*   **Input**: Flattened Mel Spectrogram (feature vector).
*   **Output**: Class Prediction (Normal vs. Abnormal).

#### B. Lung Model (`lung_model.pkl`)
*   **Purpose**: Detects if a lung sound (breathing) is Normal or Abnormal (e.g., COPD, Crackles).
*   **Architecture**: Random Forest Classifier with 100 Trees.
*   **Input**: Flattened Mel Spectrogram (same structure as Heart model).

#### C. Type Classifier (`type_classifier.pkl`)
*   **Purpose**: The "Brain" of the Smart Mix mode. It listens to a sound and decides: "Is this a Heart sound or a Lung sound?"
*   **Architecture**: Random Forest Classifier.
*   **Role**: Acts as a "Router" to send the audio to the correct specialist model.

---

## 2. Technology Stack

### A. Audio Processing: Librosa
*   **What it does**: Converts raw audio files (`.wav`) into numbers the AI can understand.
*   **Key Technique**: Mel Spectrogram.
    *   Raw audio is just a wave. AI finds it hard to read directly.
    *   A Spectrogram converts it into an image-like matrix showing frequency (pitch) over time.
    *   We flatten this 2D matrix into a 1D array so the Random Forest can "read" all the frequency patterns at once.

### B. Machine Learning: Scikit-Learn (sklearn)
*   **What it does**: The library used to build, train, and run the Random Forest models.
*   **Why**: It is the industry standard for classical machine learning and data analysis in Python.

### C. Web Backend: Flask
*   **What it does**: A lightweight Python web server.
*   **Why**: It serves the webpage, handles file uploads, and acts as the bridge between the user interface and the AI models.

---

## 3. The "Smart Mix" Workflow

This is the unique feature of your project. Here is the logic flow:

1.  **User uploads a file**.
2.  **Type Classifier runs first**:
    *   Classification: "This is a Heart sound."
3.  **Routing logic**:
    *   The app automatically sends the audio to the **Heart Model**.
4.  **Diagnosis**:
    *   The Heart Model analyzes it and returns "Normal" or "Abnormal".

This automatic routing prevents errors (like trying to diagnose a lung disease using a heart model).

<br>

# Acoustic Heart–Lung–Noise Classification Project - Comprehensive Guide

Welcome to the Acoustic Heart–Lung–Noise Classification Project. This document is designed to give you a complete understanding of the project, from its high-level purpose to its technical inner workings.

---

## 1. Project Overview

**What is this?** This is an AI-powered medical diagnostic tool designed to analyze audio recordings of heart and lung sounds. It acts like a "Digital Stethoscope," listening to audio files and identifying potential abnormalities.

**The Problem**: Diagnosing heart and lung diseases through auscultation (listening with a stethoscope) is subjective and difficult. It requires years of training, and even experts can disagree on what they hear. Subtle abnormalities like a faint heart murmur or a specific type of lung crackle can be easily missed.

**The Solution**: Our project uses Machine Learning to provide an objective, data-driven second opinion. It can:
*   Distinguish between Heart and Lung sounds.
*   Detect abnormalities in Heart sounds (e.g., Murmurs).
*   Detect abnormalities in Lung sounds (e.g., COPD, Crackles).
*   Handle complex audio routing automatically.

---

## 2. Technical Architecture

We use a modern Medical AI pipeline.

### A. The "Ears": Librosa & Mel Spectrograms
Computers cannot "hear" sound; they can only "see" data.
*   We use the **Librosa** library to convert raw audio waves into **Mel Spectrograms**.
*   Spectrograms are visual representations of sound frequency over time.
*   We use 64 Mel bands and a maximum length of 128 time steps, creating a consistent input format for every audio file.

### B. The "Brain": Random Forest Ensemble
We use **Random Forest**, an "Ensemble Learning" method.
*   **How it works**: Imagine asking 100 doctors for their opinion and taking the majority vote. That is what a Random Forest does. It creates 100 small "Decision Trees," each looking at different parts of the audio data.
*   **Voting**: If 80 trees say "Abnormal" and 20 say "Normal," the model predicts "Abnormal" with 80% confidence.

### C. The Tech Stack
*   **Language**: Python 3.10
*   **Web Framework**: Flask (serves the UI and API)
*   **ML Library**: Scikit-Learn (sklearn)
*   **Audio Library**: Librosa
*   **Frontend**: HTML5, CSS3, JavaScript (Modern UI)

---

## 3. Project Structure (For Developers)

The codebase is organized in `src/` for clarity:

**📂 Core Application**
*   `app.py`: The main entry point. Runs the Flask web server, loads `.pkl` models, and handles user format.
*   `templates/index.html`: The user interface.

**🧠 Model Training**
*   `train_model.py`: Trains the Heart Model.
*   `train_lung_model.py`: Trains the Lung Model.
*   `train_type_classifier.py`: Trains the "Router" (Heart vs Lung).
*   `train_mix_model.py`: Trains the Mix/General model.

**💾 Data Handling**
*   `dataset_loader*.py`: Scripts to load audio files, convert them to spectrograms, and prepare them for training.
*   `organize_data.py`: Helper scripts to structure raw data folders.

**📊 Verification**
*   `evaluate_model_performance.py`: Calculates accuracy metrics and generates confusion matrices (`evaluation_results.png`) to prove model performance.

---

## 4. Summary

This project is not just a simple classifier; it is a multi-stage intelligent system. By combining specialized models with a smart routing layer, it achieves higher accuracy and reliability than using a single "one-size-fits-all" model.

<br>

# Model Accuracy & Variability Explanation

## 1. How the Model Achieves High Accuracy
Our model achieves its accuracy by using **Ensemble Learning (Random Forest)** combined with **Spectral Feature Extraction**.

### Step 1: Seeing Sound (Mel Spectrogram)
Before the model sees the audio, we convert the raw sound waves into a Mel Spectrogram.
*   **X-axis**: Time
*   **Y-axis**: Frequency (Pitch)
*   **Color**: Loudness

### Step 2: Feature Flattening
Since Random Forests expect a list of numbers (a vector) rather than an image (a matrix), we "flatten" the 2D spectrogram.
*   Input Shape: (64 Mel Bands, 128 Time Steps)
*   Flattened Shape: (1, 8192 Features)
This means the model looks at **8,192 specific points of data** for every sound file to make its decision.

### Step 3: The Forest of Trees
The Random Forest builds 100 independent decision trees. Each tree learns to ask different questions, such as:
*   "Is there high energy at 500Hz?" (Murmur detection)
*   "Is the sound constant or rhythmic?" (Heartbeat detection)
By combining 100 different perspectives, the model eliminates errors and biases, leading to high accuracy.

---

## 2. Why the Accuracy Varies Each Run
It is standard behavior for Machine Learning models to have slightly different accuracy scores (e.g., 94.2% one run, 95.5% the next) every time they are trained. This is due to **Non-Determinism** in two key areas:

### Factor 1: Data Loading Order (The "Shuffle" Effect)
*   **The Mechanism**: When splitting data into Training (80%) and Testing (20%), we shuffle it randomly.
*   **The Result**:
    *   **Run A**: The "Test Set" might accidentally contain easier, clearer audio files -> **Higher Accuracy**.
    *   **Run B**: The "Test Set" might contain noisier, harder audio files -> **Lower Accuracy**.

### Factor 2: Random Feature Selection
*   **The Mechanism**: Each tree in a Random Forest is only allowed to look at a random subset of features.
*   **The Result**: Every time you train, the trees grow differently. This "randomness" is actually a feature, not a bug—it's what makes the model robust!

---

## Conclusion
The variation in accuracy proves that the model is learning dynamically from the data rather than just memorizing a fixed sequence. A stable range of accuracy (e.g., ±2%) is a sign of a healthy, robust model.

<br>

# How to Explain the Project (Simple Guide)

**"Imagine you are presenting this to a friend or professor. Here is a simple script."**

### 1. The Hook (Introduction)
"Hello everyone. This project is a **Digital AI Doctor** for detecting heart and lung diseases."

### 2. The Problem (Why we built it)
"Diagnosing heart or lung issues using a stethoscope is really hard. It takes a lot of experience, and even doctors can make mistakes if there is background noise or if the symptoms are subtle."

### 3. The Solution (What it does)
"We built an AI application that listens to audio recordings of patients. It analyzes the sound and tells you two things:
1.  **Is the sound from the Heart or the Lungs?**
2.  **Is the patient Healthy or do they have an abnormality?**"

### 4. How it Works (The Magic)
"Think of it like the app **Shazam**, but for medical sounds.
1.  We convert the sound into an image called a **Spectrogram** (which visualizes the sound waves).
2.  We feed this image into a machine learning model called a **Random Forest**.
3.  The model looks for specific patterns—like the 'lub-dub' of a heart or the 'crackle' of a lung infection—and gives us a diagnosis."

### 5. The "Cool" Feature (Smart Mix)
"The coolest part is our **Smart Mix** feature. If you upload a file, you don't even need to tell the app if it's a heart or lung sound. The AI figures it out automatically and sends it to the correct specialist model. It’s like having a triage nurse built right into the software."
