# Acoustic Heart–Lung–Noise Classification Project - Demonstration Guide

This guide explains how to start the application and demonstrate its features using the included sample data.

## 1. Start the Application
Since we installed a custom environment to fix compatibility issues, you must start the app using the command below.

1.  Open your terminal in `C:\Users\Rathindra\Desktop\Minor Project\cardiopulmonary_ai`
2.  Run the following command:
    ```powershell
    .\venv_fix\Scripts\python.exe src/app.py
    ```
3.  Wait for the message: `Running on http://127.0.0.1:5000`
4.  Open your web browser to [http://127.0.0.1:5000](http://127.0.0.1:5000)

## 2. Demonstration Scenarios
You can demonstrate the three modes: **Heart**, **Lung**, and **Smart Mix**.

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
    - **Sound Type**: The app will tell you if it thinks it's Heart or Lung.
    - **Condition**: It will then give a health prediction based on that type.

## 3. Show Model Accuracy
To demonstrate the performance of your models (Heart, Lung, and Mix), you can run the evaluation script. This will print the accuracy and generate a performance plot.

1.  **Run the evaluation script**:
    ```powershell
    .\venv_fix\Scripts\python.exe src/evaluate_model_performance.py
    ```

2.  **View Results**:
    - **Terminal**: Look for the "Test Accuracy" values printed in the terminal.
    - **Visual Plot**: Open the generated file `evaluation_results.png` to see the Confusion Matrices.

## Troubleshooting
- **If the app crashes**: Ensure you are using `.\venv_fix\Scripts\python.exe` and not just `python`.
- **If models fail to load**: We already verified they are rebuilt. Restart the app if needed.
