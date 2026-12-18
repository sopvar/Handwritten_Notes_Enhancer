from io import BytesIO

import cv2
import numpy as np
from PIL import Image


def _odd(value):
    value = int(value)
    return value if value % 2 == 1 else value + 1


def _deskew(gray):
    """Estimate small page skew from foreground pixels and rotate to correct it.

    The contour/point array is explicitly reshaped for OpenCV and the angle is
    converted to a Python float to avoid scalar/iterability issues across builds.
    """
    if gray is None or gray.size == 0 or gray.ndim != 2:
        return gray, 0.0

    blur = cv2.GaussianBlur(gray, (3, 3), 0)
    _, binary = cv2.threshold(
        blur, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
    )
    ys, xs = np.where(binary > 0)
    if xs.size < 50:
        return gray, 0.0

    # OpenCV expects an array of 2D points; use x,y order and explicit shape.
    points = np.column_stack((xs, ys)).astype(np.float32).reshape(-1, 1, 2)
    rect = cv2.minAreaRect(points)
    angle = float(rect[2])

    if angle < -45.0:
        angle = -(90.0 + angle)
    else:
        angle = -angle

    # Avoid destructive rotations when the foreground does not represent text lines.
    if not np.isfinite(angle) or abs(angle) > 12.0:
        return gray, 0.0

    h, w = gray.shape[:2]
    center = (float(w) / 2.0, float(h) / 2.0)
    matrix = cv2.getRotationMatrix2D(center, angle, 1.0)
    rotated = cv2.warpAffine(
        gray, matrix, (w, h), flags=cv2.INTER_CUBIC,
        borderMode=cv2.BORDER_CONSTANT, borderValue=255
    )
    return rotated, float(angle)


def _normalize_background(gray):
    """Flatten slow illumination changes using a large Gaussian background estimate."""
    h, w = gray.shape
    k = max(31, (min(h, w) // 8) | 1)
    background = cv2.GaussianBlur(gray, (k, k), 0)
    background = np.maximum(background, 1)
    normalized = cv2.divide(gray, background, scale=245)
    return np.clip(normalized, 0, 255).astype(np.uint8)


def enhance_image(image_bgr, mode="Enhanced grayscale", denoise=5, contrast=2.2,
                  clip_limit=2.0, background=True, deskew=True,
                  threshold_block=31, threshold_c=9,
                  morphology="Off", sharpen=20):
    """Return enhanced image and a short processing description."""
    if image_bgr is None or image_bgr.size == 0:
        raise ValueError("Input image is empty.")
    if image_bgr.ndim == 2:
        gray = image_bgr.copy()
        color = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
    elif image_bgr.ndim == 3 and image_bgr.shape[2] >= 3:
        color = image_bgr[:, :, :3].copy()
        gray = cv2.cvtColor(color, cv2.COLOR_BGR2GRAY)
    else:
        raise ValueError("Unsupported image shape.")

    notes = []
    if deskew:
        gray, angle = _deskew(gray)
        notes.append(f"deskew rotation {angle:.2f}°")

    # Mild denoising preserves fine pen strokes better than aggressive smoothing.
    if denoise > 0:
        h_value = max(1, float(denoise))
        gray = cv2.fastNlMeansDenoising(gray, None, h_value, 7, 21)
        notes.append("noise reduction")

    if background:
        gray = _normalize_background(gray)
        notes.append("background normalization")

    clahe = cv2.createCLAHE(clipLimit=float(clip_limit), tileGridSize=(8, 8))
    gray = clahe.apply(gray)
    notes.append("local contrast enhancement")

    if sharpen > 0:
        blurred = cv2.GaussianBlur(gray, (0, 0), 1.2)
        amount = float(sharpen) / 100.0
        gray = cv2.addWeighted(gray, 1.0 + amount, blurred, -amount, 0)

    if mode == "Black-and-white document":
        block = max(3, _odd(threshold_block))
        # block size must be smaller than image dimensions for very tiny images.
        min_dim = min(gray.shape[:2])
        if min_dim <= 3:
            output = gray
        else:
            block = min(block, min_dim if min_dim % 2 == 1 else min_dim - 1)
            block = max(3, block)
            output = cv2.adaptiveThreshold(
                gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                cv2.THRESH_BINARY, block, int(threshold_c)
            )
        if morphology != "Off":
            kernel_size = 2 if morphology == "Light cleanup" else 3
            kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (kernel_size, kernel_size))
            # Opening removes isolated specks; use carefully to avoid deleting thin strokes.
            output = cv2.morphologyEx(output, cv2.MORPH_OPEN, kernel)
            if morphology == "Stronger cleanup":
                output = cv2.morphologyEx(output, cv2.MORPH_CLOSE, kernel)
        notes.append("adaptive thresholding")
        return output, "; ".join(notes)

    if mode == "Color-preserving enhancement":
        # Apply the grayscale enhancement as a luminance-like ratio to original colors.
        original_gray = cv2.cvtColor(color, cv2.COLOR_BGR2GRAY).astype(np.float32)
        ratio = gray.astype(np.float32) / np.maximum(original_gray, 1.0)
        output = np.clip(color.astype(np.float32) * ratio[:, :, None], 0, 255).astype(np.uint8)
        notes.append("color-preserving luminance adjustment")
        return output, "; ".join(notes)

    return gray, "; ".join(notes)


def image_metrics(image):
    """Return basic contrast and Laplacian-variance sharpness indicators."""
    gray = image if image.ndim == 2 else cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    return {
        "brightness": float(np.mean(gray)),
        "contrast": float(np.std(gray)),
        "sharpness": float(cv2.Laplacian(gray, cv2.CV_64F).var()),
    }


def to_pil(image):
    if image.ndim == 2:
        return Image.fromarray(image)
    return Image.fromarray(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))


def make_pdf(pages):
    """Create a multi-page PDF in memory from PIL images."""
    if not pages:
        raise ValueError("No pages supplied.")
    buffer = BytesIO()
    rgb_pages = [page.convert("RGB") for page in pages]
    rgb_pages[0].save(buffer, format="PDF", save_all=True, append_images=rgb_pages[1:])
    return buffer.getvalue()
