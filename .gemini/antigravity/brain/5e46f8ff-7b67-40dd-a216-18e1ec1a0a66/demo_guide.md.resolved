# Cardiopulmonary AI Demonstration Guide

This guide outlines the optimal flow for demonstrating your Cardiopulmonary AI project. It is designed to showcase the project's capabilities, user experience, and technical depth effectively.

## 1. Project Overview (The "Elevator Pitch")
**"This provides an intelligent, automated tool for early detection of heart and lung diseases. using a hybrid AI approach, it first identifies whether a sound is from the heart or lungs, and then uses a specialized model to diagnose the condition."**

## 2. Preparation & Setup
Before you start the demo, ensure everything is running:

1.  **Activate your Python environment** (if not already active).
2.  **Start the Server**:
    Run the following command in your terminal:
    ```bash
    python src/app.py
    ```
    *Wait for the message: `Running on http://127.0.0.1:5000`*
3.  **Open the Application**:
    Open your web browser and navigate to [http://127.0.0.1:5000](http://127.0.0.1:5000).

## 3. Demonstration Flow

### Phase 1: The "Wow" Factor (Smart Mix Mode)
*Goal: Show the system's intelligence in handling unknown inputs.*

1.  **Select "Smart Mix" Mode** on the UI.
2.  **Upload an Audio File**: Choose a **Heart Sound** file (e.g., a normal or abnormal heart WAV file).
3.  **Click "Analyze Audio"**.
4.  **Highlight the Result**:
    *   Point out: **"Detected Source: Heart"**. Explain that you didn't tell the app it was a heart sound; the AI figured it out.
    *   Show the **"Diagnosis"**: Normal or Abnormal.
    *   Show the **"Recommendation"**: Read the personalized advice.

### Phase 2: Specialist Mode (Lung Analysis)
*Goal: Demonstrate control and specific use cases.*

1.  **Refresh the page** (or just select the next mode).
2.  **Select "Lung" Mode**.
3.  **Upload a Lung Sound File**.
4.  **Analyze**: Show the specific lung health advice (e.g., "avoid smoking," "breathing exercises").
5.  **Talking Point**: "For clinical settings where the doctor knows the source, we can bypass the classifier for direct, specialized analysis."

### Phase 3: The User Experience (UI/UX)
*Goal: Show that the app is polished and user-friendly.*

*   **Responsive Design**: Resize the browser window to smartphone size to show it's mobile-friendly.
*   **Visual Feedback**: Point out the loading spinner and the smooth transitions (animations) when results appear.
*   **Clear Results**: Emphasize how the "Normal" result is Green and "Abnormal" is Red—immediate visual cues for doctors.

## 4. Technical Talking Points
Be ready to explain *how* it works if asked:

*   **Preprocessing**: "We convert raw audio into **Mel Spectrograms**, effectively turning sound into an image that our CNN models can analyze."
*   **Hybrid Architecture**: "It's not just one model. We use a **Type Classifier** to route the data to either a specialized **Heart Model** or **Lung Model**. This 'Divide and Conquer' strategy improves accuracy."
*   **Stack**: "Built with **Flask** for the backend, **TensorFlow/Keras** for AI, and a modern **HTML/CSS/JS** frontend."

## 5. Troubleshooting (Just in case)
*   **"Model not found"**: Ensure the `models/` directory has `heart_model.h5`, `lung_model.h5`, and `type_classifier.h5`.
*   **"No file selected"**: Make sure you actually click the file after selecting it.
*   **Slow Response**: The first prediction might be slow as TensorFlow loads. Mention this: "The first run initializes the neural network; subsequent runs are instant."
