# Web Interface Walkthrough

I have successfully created a premium web interface for your Cardiopulmonary AI project.

## Models
- **Type Classifier**: `models/type_classifier.h5` (Distinguishes Heart vs Lung).
- **Heart Model**: `models/heart_model.h5` (Normal vs Abnormal).
- **Lung Model**: `models/lung_model.h5` (Normal vs Abnormal).

## Interface Features
- **Hybrid Logic**:
    - **Heart/Lung Modes**: Direct analysis using specific models.
    - **Smart Mix Mode**: Auto-detects Heart vs Lung, then diagnoses.
- **Premium Design**: Modern aesthetics, animations, and responsive layout.
- **Recommendations**: Specific health advice based on results.
- **Guided Flow**: Upload area is hidden until you select a mode, ensuring proper usage.

## How to Use
1. The app should be running in the background.
2. Open your browser to [http://127.0.0.1:5000](http://127.0.0.1:5000).
3. **Select a Mode** (Heart, Lung, or Smart Mix). *The upload area will appear.*
4. Drag & Drop or Click to Upload a `.wav` file.
5. Click **Analyze Audio**.

## Troubleshooting
If the app is not running, you can start it manually:
```bash
py -3.10 src/app.py
```
