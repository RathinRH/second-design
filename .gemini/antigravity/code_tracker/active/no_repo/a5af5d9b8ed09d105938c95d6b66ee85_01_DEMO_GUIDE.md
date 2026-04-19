ª# Acoustic Heartâ€“Lungâ€“Noise Classification Project - Demonstration Guide

This guide explains how to start the application and demonstrate its features using the included sample data and the external testing dataset.

---

## 1. Start the Application

Since we installed a custom environment (`venv_fix`) to ensure compatibility with TensorFlow and Keras, you must start the app using the command below.

1.  Open your terminal in `C:\Users\Rathindra\Desktop\Minor Project\cardiopulmonary_ai`
2.  Run the following command:
    ```powershell
    .\venv_fix\Scripts\python.exe src/app.py
    ```
3.  Wait for the message: `Running on http://127.0.0.1:5000`
4.  Open your web browser to [http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## 2. Demonstration Scenarios

You can demonstrate the three modes: **Heart**, **Lung**, and **Smart Mix**.

### Scenario A: Heart Sound Analysis
1.  Click the **Heart** card on the homepage.
2.  Click **Upload Audio** (or drag and drop).
3.  Navigate to: `C:\Users\Rathindra\Desktop\Minor Project\Testing_Dataset\Heart\Normal` (or `Abnormal`).
4.  Select any file.
5.  Click **Analyze Audio**.
6.  **Show Result**: The app classifies it as "Heart", detects "Normal/Abnormal", and provides a medical recommendation.

### Scenario B: Lung Sound Analysis
1.  Click the **Lung** card.
2.  Click **Upload Audio**.
3.  Navigate to: `C:\Users\Rathindra\Desktop\Minor Project\Testing_Dataset\Lung\Normal` (or `Abnormal`).
4.  Select any file.
5.  Click **Analyze Audio**.
6.  **Show Result**: The app classifies it as "Lung" and provides a diagnosis (e.g., Normal, COPD, etc.).

### Scenario C: Smart Mix (Hybrid) Analysis
This is the most advanced feature. It automatically detects if the sound is Heart or Lung, then routes it to the correct model.
1.  Click the **Smart Mix** card.
2.  Click **Upload Audio**.
3.  Navigate to: `C:\Users\Rathindra\Desktop\Minor Project\Testing_Dataset\Mixed`
4.  Select any file (e.g., `M0001.wav`).
5.  Click **Analyze Audio**.
6.  **Show Result**:
    - **Sound Type**: The app tells you if it's Heart or Lung.
    - **Condition**: It then gives a health prediction based on that type.

---

## 3. Show Model Accuracy

To demonstrate high performance (99%+ accuracy), run the evaluation script.

1.  Run the evaluation script:
    ```powershell
    .\venv_fix\Scripts\python.exe src/evaluate_model_performance.py
    ```
2.  **View Results**:
    - **Terminal**: Look for the high Accuracy values (e.g., 99.64%).
    - **Visual Plot**: Open `evaluation_results.png` in the project root to show the **Confusion Matrices**.

---

## Troubleshooting
- **ModuleNotFoundError**: Ensure you use `.\venv_fix\Scripts\python.exe`.
- **Port Busy**: If 5000 is taken, the app will try another port. Check the terminal output.
ª*cascade082[file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/docs/01_DEMO_GUIDE.md