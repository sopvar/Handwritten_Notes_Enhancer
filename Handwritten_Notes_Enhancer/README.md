# Handwritten Notes Enhancer

A B.Sc. Data Science computer-vision project that improves photographed handwritten notes using Python, OpenCV, NumPy, Pillow, and Streamlit.

## Features
- Upload one image or batch-process multiple images
- Grayscale, black-and-white, and color-preserving modes
- Denoising, CLAHE contrast enhancement, background normalization, deskewing, sharpening
- Adaptive thresholding and optional morphology
- Original/enhanced preview and basic image-quality indicators
- Download enhanced PNGs and batch PDF

## Requirements
- Python 3.10–3.12 recommended
- Internet connection for installing packages
- No GPU required

## Installation (Windows PowerShell)
```powershell
cd Handwritten_Notes_Enhancer
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```
If PowerShell blocks activation, run this for the current terminal only:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```
Alternative without activation:
```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

## Linux/macOS
```bash
cd Handwritten_Notes_Enhancer
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

## How to use
1. Open the local URL shown by Streamlit (usually http://localhost:8501).
2. Upload a JPG/PNG image of handwritten notes.
3. Select output mode and adjust controls in the sidebar.
4. Inspect the original and enhanced previews.
5. Download the PNG. For multiple files, use batch upload and optionally download a PDF.

## Sample input
Place a photograph or scan of handwritten notes in `sample_inputs/`. Use a clear, non-sensitive page. For best results:
- Photograph from directly above, with the full page visible.
- Avoid motion blur and extreme perspective.
- Use even lighting and high resolution.
- Include a mix of pen/pencil writing if testing robustness.

## Suggested experiments
1. Run all three output modes on the same image.
2. Compare denoising strengths 0, 3, 6, and 9.
3. Compare background normalization on/off.
4. Compare adaptive threshold constants 5, 9, and 13.
5. Record brightness, contrast, and sharpness indicators; judge readability visually as well.

## Notes / limitations
- Strong thresholding can remove faint pencil marks or merge nearby strokes.
- Deskew works best for pages with a clear text foreground and only small tilt; it may fail on drawings or sparse pages.
- Background normalization may alter colored paper or shaded drawings.
- The metrics are simple indicators, not a true readability score.
- The program does not recognize handwriting or guarantee recovery of information lost in a blurry photo.
- Do not upload confidential notes to a public deployment without appropriate privacy controls.

## Folder structure
```text
Handwritten_Notes_Enhancer/
├── app.py
├── requirements.txt
├── README.md
├── PROJECT_REPORT.md
├── src/
│   ├── __init__.py
│   └── enhancer.py
├── sample_inputs/
└── outputs/
```
