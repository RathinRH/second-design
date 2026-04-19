# Implementation Plan - UI Functionality Restoration

I will restore the interactive functionality of the web application which was removed in recent creates.

## Proposed Changes

### UI Components (`src/templates/index.html`)

1.  **Restore Result Container**:
    *   Re-introduce the HTML structure for displaying analysis results (Diagnosis, Confidence, Recommendations).
    *   This will be placed below the form, initially hidden.

2.  **Add IDs**:
    *   Add necessary `id` attributes to existing elements (Form, Upload Area, File Input, Analyze Button) to facilitate DOM manipulation.

3.  **Restore JavaScript**:
    *   Implement `script` block at the end of the body.
    *   **Features to Restore**:
        *   **Mode Selection**: Show upload area only after a mode is selected.
        *   **File Handling**: Drag & drop support, file input change listener, file name display update.
        *   **API Integration**: Async `fetch` to `/predict` endpoint.
        *   **UI Updates**: Show spinner during loading, render JSON results into the result container, handle errors.

## Verification Plan

### Manual Verification
1.  **Open the Web App**: Run `python src/app.py` and open `http://localhost:5000`.
2.  **Mode Selection**:
    *   Verify upload area is hidden initially.
    *   Click "Heart" -> Verify upload area appears.
3.  **File Upload**:
    *   Drag and drop a `.wav` file (e.g., from `data/heart/`).
    *   Verify file name appears in the UI.
4.  **Analysis**:
    *   Click "Analyze Audio".
    *   Verify spinner appears.
    *   Verify result card appears with:
        *   Sound Type (Heart/Lung)
        *   Condition (Normal/Abnormal)
        *   Confidence scores
        *   Recommendation text
