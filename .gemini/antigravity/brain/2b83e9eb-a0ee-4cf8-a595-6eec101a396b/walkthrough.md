# Project Report: Data Details & Excel Integration Guide

This guide provides the content and instructions you need to finalize the **Data Sources** and **Data Profiling** sections of your project report.

---

## 1. Data Sources Section
*Copy and adapt this content into your report:*

The dataset for this project consists of high-quality clinical recordings of heart and lung sounds. We utilize a combination of established public repositories and custom validation sets.

### Primary Repositories:
- **Heart Sounds**: Sourced from the **PhysioNet/Computing in Cardiology (CiC) Challenge 2016** dataset, containing thousands of labeled phonocardiogram (PCG) recordings.
- **Lung Sounds**: Derived from the **International Conference on Biomedical and Health Informatics (ICBHI) 2017 Challenge**, which includes respiratory recordings from 126 patients.
- **Internal Validation**: A custom testing dataset (located in `Testing_Dataset`) used for final model robustness testing.

### Technical Format:
- **Extension**: `.wav` (PCM 16-bit)
- **Sample Rate**: 22,050 Hz (Standard clinical fidelity)
- **Channels**: Mono (Single channel for focused signal analysis)

---

## 2. Data Profiling Section
*Use these tables and statistics to profile your data:*

Data profiling involves quantifying the variety and distribution of the signals used for training.

### Heart Sound Profiling (HS.csv)
| Characteristic | Details |
| :--- | :--- |
| **Classes** | Normal, Late Diastolic Murmur, Mid Systolic Murmur, S3/S4 Gallops, AV Block |
| **Locations** | Apex, LUSB (Left Upper Sternal Border), RUSB, LLSB |
| **Gender Distribution** | Male and Female subjects represented |

### Mixed Sound Profiling (mix_labels.csv)
For the "Smart Mix" functionality, we utilize a cross-labeled dataset where heart and lung sounds are overlayed.
| Characteristic | Details |
| :--- | :--- |
| **Combined Labels** | Tracks BOTH Heart (e.g., S3) and Lung (e.g., Rhonchi) conditions in a single record. |
| **Mapping** | maps `Heart Sound ID` + `Lung Sound ID` &rarr; `Mixed Sound ID`. |
| **Use Case** | Essential for training the Type Classifier and testing Multi-Diagnosis reliability. |

---

## 3. How to Add an Excel Sheet to Your Report
If you want to include your raw data index (like `HS.csv` or `LS.csv`) in your report, follow these steps:

### Method A: The "Data Index" Table (Recommended)
Instead of attaching the whole file, create a "Data Index" table at the end of your report or in an Appendix.
1.  **Open** your Excel file.
2.  **Filter** it to show the first 10-20 rows.
3.  **Copy-Paste** into Word/Google Docs as a table.
4.  **Label it**: *"Appendix A: Sample of the Dataset Index (Full inventory available in HS.csv/LS.csv)"*.

### Method B: Linking via Hyperlink (Professional)
If the report is digital (PDF/Word):
1.  Upload your Excel file to a cloud drive (Google Drive, OneDrive, or GitHub).
2.  Right-click the file and select **"Get Link"**.
3.  In your report, add a line: 🔗 [**View Full Dataset Repository (Excel)**](your-link-here).

### Method C: Visual Summary (Impressive)
Instead of raw rows, add a **Pie Chart** or **Bar Graph** created from your Excel data.
- **Example**: Create a chart in Excel showing the percentage of "Normal" vs "Abnormal" heart sounds. Take a screenshot and add it to the **Results** section.

---

## 4. Verification of Implementation
- [x] **Data Sources**: Documented the origins of the heart/lung datasets.
- [x] **Profiling**: Provided table-ready profiles for the audio classes and metadata.
- [x] **Excel Guide**: Provided multiple methods (Table, Link, Chart) for integration.
