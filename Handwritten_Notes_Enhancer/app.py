from io import BytesIO
from pathlib import Path

import cv2
import numpy as np
import streamlit as st
from PIL import Image as PILImage

from src.enhancer import enhance_image, image_metrics, to_pil, make_pdf

st.set_page_config(page_title="Handwritten Notes Enhancer", page_icon="📝", layout="wide")
st.title("📝 Handwritten Notes Enhancer")
st.write("Improve photographed notes with classical computer vision. Your original image is kept unchanged.")
st.caption("This application enhances image appearance; it does not automatically recognize or rewrite handwriting.")

with st.sidebar:
    st.header("Enhancement settings")
    mode = st.selectbox("Output mode", ["Enhanced grayscale", "Black-and-white document", "Color-preserving enhancement"])
    denoise = st.slider("Denoising strength", 0, 10, 5, help="Higher values remove more noise but can soften fine pen strokes.")
    contrast = st.slider("Local contrast (CLAHE)", 1.0, 4.0, 2.2, 0.1)
    clip_limit = st.slider("CLAHE clip limit", 1.0, 5.0, 2.0, 0.1)
    background = st.checkbox("Normalize uneven background", value=True)
    deskew = st.checkbox("Correct page tilt", value=True)
    threshold = st.slider("Adaptive threshold block size", 11, 51, 31, 2)
    threshold_constant = st.slider("Threshold constant (C)", 2, 15, 9, 1)
    morphology = st.selectbox("Morphological cleanup", ["Off", "Light cleanup", "Stronger cleanup"])
    sharpen = st.slider("Sharpening", 0, 100, 20, 5)
    st.info("Tip: if thin handwriting disappears, reduce denoising and threshold constant, or turn morphology off.")

uploaded = st.file_uploader("Upload one note image", type=["png", "jpg", "jpeg", "bmp", "tif", "tiff"])
batch_files = st.file_uploader("Or upload multiple images for batch processing", type=["png", "jpg", "jpeg", "bmp", "tif", "tiff"], accept_multiple_files=True, key="batch")

def decode_upload(file_obj):
    raw = np.frombuffer(file_obj.getvalue(), dtype=np.uint8)
    image = cv2.imdecode(raw, cv2.IMREAD_COLOR)
    if image is None:
        raise ValueError(f"Could not read {file_obj.name}")
    return image

def current_options():
    return {
        "mode": mode,
        "denoise": denoise,
        "contrast": contrast,
        "clip_limit": clip_limit,
        "background": background,
        "deskew": deskew,
        "threshold_block": threshold,
        "threshold_c": threshold_constant,
        "morphology": morphology,
        "sharpen": sharpen,
    }

if uploaded:
    try:
        original = decode_upload(uploaded)
        result, details = enhance_image(original, **current_options())
        left, right = st.columns(2)
        with left:
            st.subheader("Original")
            st.image(cv2.cvtColor(original, cv2.COLOR_BGR2RGB), use_container_width=True)
        with right:
            st.subheader("Enhanced")
            st.image(cv2.cvtColor(result, cv2.COLOR_BGR2RGB) if result.ndim == 3 else result, use_container_width=True)
        st.caption(f"Processing notes: {details}")
        before = image_metrics(original)
        after = image_metrics(result)
        st.subheader("Image quality indicators")
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Original contrast (std. dev.)", f"{before['contrast']:.1f}")
        c2.metric("Enhanced contrast (std. dev.)", f"{after['contrast']:.1f}", f"{after['contrast']-before['contrast']:+.1f}")
        c3.metric("Original sharpness", f"{before['sharpness']:.1f}")
        c4.metric("Enhanced sharpness", f"{after['sharpness']:.1f}", f"{after['sharpness']-before['sharpness']:+.1f}")
        st.caption("These are simple image statistics, not a guarantee of human readability. A larger value is not always better.")
        buffer = BytesIO()
        to_pil(result).save(buffer, format="PNG")
        st.download_button("⬇️ Download enhanced PNG", data=buffer.getvalue(), file_name=f"{Path(uploaded.name).stem}_enhanced.png", mime="image/png")
    except Exception as exc:
        st.error(f"Could not process this image: {exc}")

if batch_files:
    st.subheader("Batch processing")
    st.write(f"{len(batch_files)} image(s) selected.")
    batch_results = []
    for file_obj in batch_files:
        try:
            img = decode_upload(file_obj)
            processed, _ = enhance_image(img, **current_options())
            buffer = BytesIO()
            to_pil(processed).save(buffer, format="PNG")
            batch_results.append((Path(file_obj.name).stem + "_enhanced.png", buffer.getvalue(), processed))
        except Exception as exc:
            st.warning(f"Skipped {file_obj.name}: {exc}")
    if batch_results:
        st.success(f"Successfully processed {len(batch_results)} image(s).")
        for name, data, processed in batch_results:
            with st.expander(name):
                st.image(cv2.cvtColor(processed, cv2.COLOR_BGR2RGB) if processed.ndim == 3 else processed, use_container_width=True)
                st.download_button(f"Download {name}", data=data, file_name=name, mime="image/png", key=f"download_{name}")
        pdf_buffer = make_pdf([PILImage.open(BytesIO(data)).convert("RGB") for _, data, _ in batch_results])
        st.download_button("⬇️ Download all processed pages as PDF", data=pdf_buffer, file_name="enhanced_notes.pdf", mime="application/pdf")

st.divider()
st.subheader("Workflow")
st.markdown("1. Upload a clear photo of notes.  2. Adjust denoising and contrast.  3. Choose grayscale or black-and-white output.  4. Compare the preview.  5. Download the result.")
st.caption("Privacy note: files are processed by this running app. If deployed publicly, configure hosting and data-handling policies appropriately.")
