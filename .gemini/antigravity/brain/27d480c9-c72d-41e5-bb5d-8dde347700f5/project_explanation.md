# Acoustic Heart–Lung–Noise Classification Project - Technical Deep Dive

This document explains the "How" and "Why" behind the Cardiopulmonary AI project, detailing the models, architecture, and technologies used.

## 1. The Core AI Architecture
The project uses **Deep Learning**, specifically a hybrid architecture known as **CRNN (Convolutional Recurrent Neural Network)**.

### Why CRNN?
Audio data has two main characteristics:
1.  **Spatial Features** (Frequency patterns): Best captured by **CNNs** (Convolutional Neural Networks).
2.  **Temporal Features** (Time sequences): Best captured by **RNNs/LSTMs** (Recurrent Neural Networks).

By combining them, we get the best of both worlds:
- **CNN layers** extract features like "murmurs" or "wheezes" from the spectrogram.
- **LSTM layers** understand the rhythm and sequence over time (e.g., the "lub-dub" pattern).

### Model Breakdown
We trained **four separate models**, each specialized for a specific task.

#### A. Heart Model (`heart_model.h5`)
- **Purpose**: Detects if a heart sound is Normal or Abnormal.
- **Architecture**:
    1.  **Input**: Mel Spectrogram (Visual representation of sound).
    2.  **Conv2D Layers**: Scans the spectrogram for patterns.
    3.  **Bi-Directional LSTM**: Listens to the sound forwards and backwards to understand the rhythm.
    4.  **Output**: A probability score (0 to 1). < 0.5 is Normal, > 0.5 is Abnormal.

#### B. Lung Model (`lung_model.h5`)
- **Purpose**: Detects if a lung sound (breathing) is Normal or Abnormal (e.g., COPD, Crackles).
- **Architecture**: Same CRNN structure as the Heart model but trained specifically on lung audio frequencies.

#### C. Type Classifier (`type_classifier.h5`)
- **Purpose**: The "Brain" of the Smart Mix mode. It listens to a sound and decides: "Is this a Heart sound or a Lung sound?"
- **Architecture**: A pure **CNN** (Convolutional Neural Network).
- **Why CNN only?** Distinguishing between a heart beat and breathing is a pattern recognition task that doesn't strictly require complex temporal analysis. A CNN is faster and lighter.

#### D. Mix Model (`mix_model.h5`)
- **Purpose**: Analyzes complex audio containing both heart and lung sounds.
- **Logic**: It flags the sample as "Abnormal" if *either* the heart or the lung component is abnormal.

## 2. Technology Stack

### A. Audio Processing: **Librosa**
- **What it does**: Converts raw audio files (`.wav`) into numbers the AI can understand.
- **Key Technique**: **Mel Spectrogram**.
    - Raw audio is just a wave. AI finds it hard to read.
    - A Spectrogram converts it into an image showing frequency (pitch) over time.
    - This allows us to use computer vision techniques (CNNs) on sound!

### B. Machine Learning: **TensorFlow & Keras**
- **What it does**: The engine used to build, train, and run the neural networks.
- **Why**: It's the industry standard for production-grade deep learning.

### C. Web Backend: **Flask**
- **What it does**: A lightweight Python web server.
- **Why**: It serves the webpage, handles the file uploads, and acts as the bridge between the user interface and the AI models.

## 3. The "Smart Mix" Workflow
This is the unique feature of your project. Here is the logic flow:
1.  **User uploads a file.**
2.  **Type Classifier** runs first:
    - *Classification*: "This is a Heart sound."
3.  **Routing logic**:
    - The app automatically sends the audio to the **Heart Model**.
4.  **Diagnosis**:
    - The Heart Model analyzes it and returns "Normal" or "Abnormal".

This automatic routing prevents errors (like trying to diagnose a lung disease using a heart model).
