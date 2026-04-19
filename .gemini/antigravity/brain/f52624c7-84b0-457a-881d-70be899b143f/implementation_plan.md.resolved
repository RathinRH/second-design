# UI Layout Overhaul: Split View with Centered Logo

Refactor the application into a dashboard layout with a dedicated global header and a two-column content area.

## User Requirements
- **Logo**: Centered at the top of the webpage.
- **Input Section**: "Left side of our web page".
- **Result Section**: "Left side of our screen" (Interpreted as **Right Side** to create a split view, or a specific 2-column layout where results are separate). *Assumption: User meant Side-by-Side layout.*

## Proposed Changes

### [MODIFY] [index.html](file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/templates/index.html)

1.  **Global Header**
    - Create a wrapper `<div class="global-header">` outside the main container.
    - Move `.university-logo` here.
    - Style: `display: flex; justify-content: center; width: 100%;`.

2.  **Main Layout Grid**
    - Create `<div class="dashboard-grid">`.
    - Style:
        - `display: grid;`
        - `grid-template-columns: 1fr 1fr;` (Desktop).
        - `grid-template-columns: 1fr;` (Mobile).
        - `gap: 2rem;`
        - `max-width: 1200px; width: 100%;`

3.  **Left Panel (Inputs)**
    - Move existing `<div class="header">` (Title/Subtitle) and `<form>` into this panel.
    - Style: Preserved card styling (glassmorphism).

4.  **Right Panel (Results)**
    - Move `<div class="result-container">` into this panel.
    - Add a **Placeholder State** (e.g., "Results will appear here") so the panel isn't empty initially.
    - Style: Matching card styling.

5.  **Footer**
    - Ensure it stays at the bottom (outside the grid).

## Verification Plan
1.  Check Logo placement (Top Center).
2.  Check Input section placement (Left).
3.  Check Result section placement (Right).
4.  Verify functionality (Upload -> Result appearance).
