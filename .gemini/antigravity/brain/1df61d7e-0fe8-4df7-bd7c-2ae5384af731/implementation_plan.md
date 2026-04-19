# Intelligent Classification Pipeline Plan (Refined)

## Goal
Implement a hybrid interface where:
1.  **Heart/Lung Options**: User manually selects these for direct analysis.
2.  **Mix Option**: User selects this to trigger the **2-Stage Pipeline**.
3.  **UI Upgrade**: Premium design with conditional interactions.

## Proposed Changes

### User Interface
#### [MODIFY] [src/templates/index.html](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/templates/index.html)
- **Interaction Change**:
    - By default, the `upload-area` and `analyze-btn` will be **hidden**.
    - When a user clicks any `mode-option` (Heart, Lung, or Mix):
        - Reveal the `upload-area` with a smooth animation.
    - This guides the user to select a mode *first*.

## Verification Plan
1.  Update `index.html`.
2.  Open page -> Upload area should be invisible.
3.  Click "Heart" -> Upload area should appear.
