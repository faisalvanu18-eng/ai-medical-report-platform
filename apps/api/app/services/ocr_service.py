from __future__ import annotations

from pathlib import Path

import pymupdf
import pytesseract
from PIL import Image, ImageEnhance, ImageOps


TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH


def preprocess_image(image: Image.Image) -> Image.Image:
    """Fast preprocessing: grayscale, contrast, modest upscale."""
    image = image.convert("RGB")

    width, height = image.size

    # Only upscale small images; 2x is enough for Tesseract accuracy
    scale = 1.0
    if width < 1500:
        scale = 2.0
    elif width < 2500:
        scale = 1.5

    if scale > 1.0:
        image = image.resize(
            (int(width * scale), int(height * scale)),
            Image.Resampling.LANCZOS,
        )

    gray = ImageOps.grayscale(image)
    gray = ImageOps.autocontrast(gray)
    gray = ImageEnhance.Contrast(gray).enhance(1.4)
    gray = ImageEnhance.Sharpness(gray).enhance(1.5)

    return gray


def run_ocr(image: Image.Image) -> str:
    """Single PSM 6 (uniform block) for speed."""
    config = (
        "--oem 3 --psm 6 "
        "-c preserve_interword_spaces=1 "
        "-c user_defined_dpi=300"
    )
    text = pytesseract.image_to_string(image, config=config)
    return text.strip()


def clean_ocr_text(text: str) -> str:
    if not text:
        return ""

    # Replace null bytes
    text = text.replace("\x00", "")
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    # Normalize dashes
    text = text.replace("\u2013", "-")  # en dash
    text = text.replace("\u2014", "-")  # em dash
    text = text.replace("\u2212", "-")  # minus sign

    # Normalize micro sign
    text = text.replace("\u03bc", "\u00b5")  # greek mu -> micro sign

    # Normalize full-width symbols
    text = text.replace("\uff1e", ">")  # fullwidth >
    text = text.replace("\uff1c", "<")  # fullwidth <

    cleaned_lines = []
    for line in text.splitlines():
        line = " ".join(line.strip().split())
        if line:
            cleaned_lines.append(line)

    return "\n".join(cleaned_lines)


def extract_text_from_image_object(image: Image.Image) -> str:
    """Single-pass OCR for speed."""
    processed = preprocess_image(image)
    text = run_ocr(processed)
    return clean_ocr_text(text)


def extract_text_from_image(file_path: str | Path) -> str:
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Image not found: {path}")

    with Image.open(path) as image:
        return extract_text_from_image_object(image.copy())


def extract_text_from_pdf(file_path: str | Path) -> str:
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"PDF not found: {path}")

    document = pymupdf.open(path)
    pages: list[str] = []

    try:
        for page in document:
            # Try native text first (instant)
            native_text = page.get_text("text").strip()
            if native_text:
                pages.append(native_text)
                continue

            # Fallback to OCR for scanned pages
            pixmap = page.get_pixmap(
                matrix=pymupdf.Matrix(2, 2),
                alpha=False,
            )
            image = Image.frombytes(
                "RGB",
                [pixmap.width, pixmap.height],
                pixmap.samples,
            )
            page_text = extract_text_from_image_object(image)
            if page_text:
                pages.append(page_text)
    finally:
        document.close()

    return "\n\n".join(pages).strip()


def extract_text(file_path: str | Path) -> str:
    path = Path(file_path)
    extension = path.suffix.lower()

    if extension == ".pdf":
        return extract_text_from_pdf(path)

    if extension in {".png", ".jpg", ".jpeg", ".webp"}:
        return extract_text_from_image(path)

    raise ValueError(f"Unsupported file type: {extension}")
