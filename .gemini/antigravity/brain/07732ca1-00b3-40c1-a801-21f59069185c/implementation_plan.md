# Display Uploaded File Spectrogram

## Goal
Display the spectrogram of the uploaded audio file on the results page of the web application.

## Proposed Changes

### Backend (`src/app.py`)
- Import `matplotlib` and set backend to `Agg` (non-gui).
- Create a `static/spectrograms` directory.
- Implement `generate_spectrogram(file_path, output_path)` function.
- In `/predict` route:
    - Generate a unique filename for the spectrogram (e.g., based on timestamp or UUID).
    - Call `generate_spectrogram` before deleting the uploaded audio file.
    - Add `spectrogram_url` to the JSON response.
    - **Note:** We won't delete the *image* immediately so the frontend can load it. We might implement a cleanup of the *audio* file as before.

### Frontend (`src/templates/index.html`)
- Add an `<img>` tag to the `.result-container` (or within `.result-card` or a new card) to display the spectrogram.
- In the `fetch` success callback:
    - Set the `src` attribute of the spectrogram image to the URL returned by the backend.
    - Ensure the image element is visible.

## Verification Plan

### Manual Verification
1.  Run the Flask app (`python src/app.py`).
2.  Open the web page in a browser (localhost:5000).
3.  Upload a .wav file (e.g., from `data/heart/normal/`).
4.  Click "Analyze".
5.  Verify that the predictions appear AND a spectrogram image is displayed below the results.
6.  Verify that the spectrogram matches the visual style of the one from the script (colorful, labeled axes).
