# PROJECT REPORT
## Handwritten Notes Enhancer Using Advanced Image Processing Techniques

### 1. Introduction
Handwritten notes are often captured using mobile cameras. Uneven illumination, shadows, sensor noise, low contrast and page tilt can reduce readability. Image processing can improve the appearance of these images without requiring a handwriting-recognition model. This project implements an interactive application that processes note images and provides enhanced outputs.

### 2. Problem Statement
To design and implement a user-friendly computer-vision application that improves photographed handwritten notes by reducing noise, improving local contrast, normalizing uneven backgrounds, correcting small page rotations and generating optional black-and-white output.

### 3. Aim
To develop a Handwritten Notes Enhancer using Python and OpenCV.

### 4. Objectives
1. Accept images of handwritten notes in common image formats.
2. Convert images to grayscale when appropriate.
3. reduce noise while preserving thin pen strokes.
4. Improve local contrast using CLAHE.
5. Normalize slow background illumination changes.
6. Estimate and correct small page skew.
7. Generate adaptive-threshold black-and-white output.
8. Provide adjustable settings and before/after previews.
9. Process multiple images and export PNG/PDF results.
10. Display basic image-quality indicators and document limitations.

### 5. Scope
The system focuses on visual enhancement. It supports single-image and batch processing, three output modes, and downloadable output. It does not claim to read handwriting, diagnose writing quality, or reconstruct missing information.

### 6. Hardware and Software Requirements
**Hardware:** A standard laptop/desktop, 4 GB RAM minimum (8 GB recommended), and no dedicated GPU required.

**Software:** Windows, Linux or macOS; Python 3.10–3.12 recommended; VS Code or another editor; OpenCV, NumPy, Pillow and Streamlit.

### 7. Theory
**Grayscale conversion:** Reduces a color image to intensity values, simplifying subsequent processing.

**Denoising:** Non-local means denoising reduces random noise while attempting to preserve edges. Excessive strength may soften fine handwriting.

**CLAHE:** Contrast Limited Adaptive Histogram Equalization improves local contrast in small image regions while limiting excessive amplification.

**Background normalization:** A large Gaussian blur estimates slowly varying illumination. Dividing the image by this estimate can reduce uneven lighting.

**Deskewing:** The system estimates the dominant orientation of foreground pixels and rotates the page when a small tilt is detected.

**Adaptive thresholding:** Each pixel is classified using a local neighborhood, helping when page illumination is not uniform.

**Morphological opening/closing:** Opening can remove isolated specks; closing can join small gaps. These operations must be used carefully because they can erase thin marks or merge characters.

**Quality indicators:** Standard deviation of grayscale intensities is used as a contrast indicator. Variance of the Laplacian is used as a simple sharpness indicator. Neither metric directly measures human readability.

### 8. Algorithm
1. Read the uploaded image and validate it.
2. Preserve the original for comparison.
3. Convert the image to grayscale.
4. If enabled, estimate small skew and rotate the page.
5. Apply non-local means denoising according to user settings.
6. If enabled, estimate and normalize uneven background illumination.
7. Apply CLAHE to improve local contrast.
8. Optionally sharpen using an unsharp-mask approach.
9. According to output mode, return enhanced grayscale, color-preserving enhancement, or adaptive-threshold black-and-white output.
10. Apply optional morphological cleanup to black-and-white output.
11. Calculate brightness, contrast and sharpness indicators.
12. Display original and enhanced images and allow PNG/PDF export.

### 9. System Design
**Input:** JPG, JPEG, PNG, BMP or TIFF image files.

**Processing layer:** `src/enhancer.py` contains enhancement, metric, image-conversion and PDF functions.

**Interface layer:** `app.py` provides upload controls, settings, previews, batch processing and downloads using Streamlit.

**Output:** Enhanced PNG images, optional multi-page PDF, and displayed quality indicators.

### 10. Folder Structure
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

### 11. Procedure to Execute
1. Install Python 3.10–3.12 and VS Code.
2. Extract the project ZIP.
3. Open the project folder in VS Code.
4. Create a virtual environment using `py -m venv .venv` on Windows.
5. Activate it using `.\.venv\Scripts\Activate.ps1`.
6. Install packages using `pip install -r requirements.txt`.
7. Start the app with `streamlit run app.py`.
8. Open the local URL printed in the terminal.
9. Upload a note image and adjust the sidebar settings.
10. Compare the original and enhanced outputs.
11. Download the result and record the settings used for testing.

### 12. Testing Plan
| Test | Input / setting | Expected result |
|---|---|---|
| T1 | Clear note photo | Enhanced preview appears |
| T2 | Low-contrast note | Local contrast generally improves |
| T3 | Unevenly lit page | Background normalization may reduce illumination variation |
| T4 | Slightly tilted page | Small skew may be corrected |
| T5 | Black-and-white mode | Output contains predominantly black and white pixels |
| T6 | Denoising set to 0 | Denoising is skipped |
| T7 | Multiple uploaded images | Each valid image is processed |
| T8 | PNG download | Downloaded file opens as an image |
| T9 | Batch PDF | PDF contains processed pages |
| T10 | Invalid/corrupt image | App reports or skips the input without crashing |

### 13. Results and Evaluation
The application is expected to produce cleaner, higher-contrast note images on suitable inputs. Actual results depend on image quality and settings. For a formal evaluation, use a small set of representative note photographs and record:
- Visual readability rating before and after (for example, 1–5, using the same rubric).
- Contrast and sharpness indicators before and after.
- Processing time per image.
- Number of cases where faint strokes were lost or artifacts were introduced.

Do not invent numerical results. Fill in the table after running experiments on actual images.

| Image ID | Condition | Settings | Readability before (1–5) | Readability after (1–5) | Processing time |
|---|---|---|---:|---:|---:|
| Sample 1 | Even lighting | Record actual settings | — | — | — |
| Sample 2 | Uneven lighting | Record actual settings | — | — | — |
| Sample 3 | Slight tilt | Record actual settings | — | — | — |

### 14. Advantages
- Simple, interactive interface.
- No model training or GPU required.
- Adjustable controls provide learning opportunities.
- Supports batch processing and PDF export.
- Demonstrates several syllabus concepts in one project.

### 15. Limitations
- Very blurred or low-resolution writing cannot be reliably recovered.
- Thresholding can remove faint pencil strokes.
- Skew estimation may fail on sparse pages, diagrams or pages with dark borders.
- Background normalization can alter colored paper and shaded content.
- Contrast and sharpness scores are only proxies, not definitive quality measures.
- It does not perform handwriting recognition.
- Results may need different settings for different paper, ink and lighting conditions.

### 16. Future Enhancements
1. Add OCR for printed text and handwriting where supported.
2. Add automatic parameter selection based on image characteristics.
3. Add perspective correction for photographed pages.
4. Add a side-by-side slider comparison.
5. Add a dataset-based evaluation with consistent readability scoring.
6. Add optional deep-learning denoising for difficult images.
7. Add page ordering and multi-page document management.

### 17. Conclusion
The Handwritten Notes Enhancer demonstrates how classical computer-vision techniques can improve the visual quality of photographed notes. It combines denoising, local contrast enhancement, background normalization, skew correction, thresholding and morphological operations in an interactive application. The project is suitable for demonstrating image-processing concepts and can be extended with OCR or machine learning. The effectiveness must be assessed on real images because aggressive processing can sometimes remove handwriting details.

### 18. Viva Questions and Answers
**Q1. What is image processing?**  
Image processing means applying computational operations to an image to improve it or extract useful information.

**Q2. Why is grayscale used?**  
It reduces the image to intensity values, simplifying many enhancement steps.

**Q3. What is Gaussian blur?**  
A smoothing filter that averages pixels using Gaussian weights; it can reduce noise but may blur edges.

**Q4. What is CLAHE?**  
Contrast Limited Adaptive Histogram Equalization. It improves contrast locally while limiting excessive amplification.

**Q5. What is adaptive thresholding?**  
A technique that calculates a threshold from a local neighborhood rather than using one global threshold.

**Q6. What is image denoising?**  
Reducing unwanted pixel variations while trying to preserve meaningful details.

**Q7. What is deskewing?**  
Correcting a small rotation so text lines are closer to horizontal.

**Q8. What are morphological operations?**  
Shape-based operations such as erosion, dilation, opening and closing, usually applied to binary or grayscale images.

**Q9. What is the purpose of a contour?**  
A contour represents a boundary around connected foreground regions and can help measure or locate shapes.

**Q10. Why can thresholding fail?**  
Uneven lighting, faint ink, colored paper and low contrast can cause foreground and background pixels to be classified incorrectly.

**Q11. What is CLAHE's limitation?**  
It can amplify noise or create unnatural contrast if parameters are too aggressive.

**Q12. What is the difference between enhancement and OCR?**  
Enhancement changes image appearance; OCR attempts to convert image content into machine-readable text.

**Q13. Why use Streamlit?**  
It provides a simple web interface for Python applications without requiring a separate front-end framework.

**Q14. What does Laplacian variance measure?**  
It is a rough sharpness indicator based on intensity changes; noise can also increase it.

**Q15. How would you evaluate the project?**  
Use representative test images, visual readability ratings, processing time, and image statistics, while documenting failures.

**Q16. Why preserve the original image?**  
It enables fair comparison and avoids losing the source file through destructive editing.

**Q17. What is batch processing?**  
Applying the same workflow to multiple images in one run.

**Q18. Can this application recover unreadable handwriting?**  
No. It may improve visibility, but information missing because of severe blur or low resolution cannot be guaranteed to be recovered.
