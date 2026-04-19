é# Acoustic Heartâ€“Lungâ€“Noise Classification Project - Comprehensive Guide

## 1. Project Overview
**What is this?** An AI-powered diagnostic tool acting as a "Digital Stethoscope" to identify heart and lung abnormalities.

**The Solution**: We provide an objective, data-driven second opinion using state-of-the-art Deep Learning.
- **Distinguishes** between Heart and Lung sounds automatically.
- **Detects** abnormalities with **>99% Accuracy**.
- **User-Friendly** web interface for clinical use.

---

## 2. Technical Pipeline
1.  **Input**: Raw audio (.wav).
2.  **Processing**: Mel Spectrogram conversion via `librosa`.
3.  **Brain**: Hybrid CNN-BiLSTM Neural Network.
4.  **Output**: Diagnosis + Medical Recommendation.

---

## 3. Project Structure
The codebase in `src/` is modular:

- `app.py`: Main Flask web application.
- `models/`: Contains the trained `.h5` neural network files.
- `train_*.py`: Individual training scripts for Heart, Lung, and Type models.
- `dataset_loader_*.py`: Standardized data processing and feature extraction.
- `evaluate_model_performance.py`: Generates the final accuracy reports and plots.

---

## 4. Key Performance Indicators
- **Heart Accuracy**: ~99.6%
- **Lung Accuracy**: ~99.6%
- **Type Classifier Accuracy**: ~93.1%

---

## 5. Summary of Innovation
This project is not just a simple "audio classifier"; it is a **Multi-Stage Intelligent System**. By combining specialized diagnostic models with a smart routing layer and a hybrid CNN-BiLSTM architecture, it achieves higher clinical reliability than traditional "one-size-fits-all" approaches.
ü	 *cascade08ü	‡
*cascade08‡
›
 *cascade08›
é*cascade082afile:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/docs/03_PROJECT_OVERVIEW.md