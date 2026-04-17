#!/usr/bin/env python3
"""
convert.py
==========
File-to-Markdown conversion module.

Contains the logic for:
    - OCR with OCRmyPDF (for scanned PDFs).
    - Conversion to Markdown with MarkItDown.
"""

import os
import sys
import shutil
import subprocess


# ---------------------------------------------------------------------------
# 1. OCR with OCRmyPDF
# ---------------------------------------------------------------------------

def run_ocr(input_path: str, output_path: str, lang: str = "eng") -> bool:
    """
    Runs OCRmyPDF on a scanned PDF to add an OCR text layer.

    Args:
        input_path: Path to the scanned input PDF.
        output_path: Path where the OCR'd PDF will be saved.
        lang: Language(s) for Tesseract OCR (default: eng).

    Returns:
        True if OCR was successful, False otherwise.
    """
    # Verify that ocrmypdf is available
    try:
        subprocess.run(
            ["ocrmypdf", "--version"],
            capture_output=True,
            check=True,
        )
    except FileNotFoundError:
        print("[ERROR] OCRmyPDF is not installed or not found in PATH.")
        print("        See references/install-guide.md for installation instructions.")
        return False
    except subprocess.CalledProcessError:
        print("[ERROR] OCRmyPDF is not working correctly.")
        return False

    print(f"[INFO] Running OCR with language(s): {lang}")
    print(f"       This may take several minutes depending on file size...")

    try:
        result = subprocess.run(
            [
                "ocrmypdf",
                "-l", lang,
                "--rotate-pages",       # Rotate misoriented pages
                "--deskew",             # Straighten skewed pages
                "--skip-text",          # Skip pages that already have text
                "--output-type", "pdf", # Output as standard PDF
                input_path,
                output_path,
            ],
            capture_output=True,
            text=True,
        )

        if result.returncode == 0:
            print(f"[OK] OCR completed successfully.")
            return True
        elif result.returncode == 6:
            # Code 6 = file already has text, OCR not needed
            print(f"[INFO] PDF already contains selectable text. OCR not needed.")
            # Copy the original file as output
            if input_path != output_path:
                shutil.copy2(input_path, output_path)
            return True
        else:
            print(f"[ERROR] OCRmyPDF failed with code {result.returncode}")
            if result.stderr:
                print(f"        {result.stderr.strip()}")
            return False

    except Exception as e:
        print(f"[ERROR] Error running OCRmyPDF: {e}")
        return False


# ---------------------------------------------------------------------------
# 2. Conversion to Markdown with MarkItDown
# ---------------------------------------------------------------------------

def convert_to_md(input_path: str, output_path: str, use_ocr: bool = False,
                  ocr_lang: str = "eng") -> bool:
    """
    Converts a file to Markdown using MarkItDown.

    If use_ocr=True and the file is a PDF, first runs OCRmyPDF
    to generate a PDF with selectable text.

    Args:
        input_path: Path to the input file (already in TMP-brain).
        output_path: Path where the .md file will be saved.
        use_ocr: If True, runs OCRmyPDF before converting (PDFs only).
        ocr_lang: Language(s) for Tesseract OCR.

    Returns:
        True if the conversion was successful, False if it failed.
    """
    extension_lower = os.path.splitext(input_path)[1].lower()
    file_to_convert = input_path
    ocr_temp_path = None

    # If OCR is enabled and the file is a PDF, run OCRmyPDF first
    if use_ocr and extension_lower == ".pdf":
        base_name = os.path.splitext(input_path)[0]
        ocr_temp_path = base_name + "_ocr.pdf"
        print(f"[INFO] Processing PDF with OCR...")

        if run_ocr(input_path, ocr_temp_path, ocr_lang):
            file_to_convert = ocr_temp_path
            print(f"       OCR'd PDF: {os.path.basename(ocr_temp_path)}")
        else:
            print("[WARN] OCR failed. Will attempt to convert the original PDF to Markdown.")
    elif use_ocr and extension_lower != ".pdf":
        print(f"[WARN] The --ocr flag only applies to PDF files. Ignoring.")

    # Import MarkItDown
    try:
        from markitdown import MarkItDown
    except ImportError:
        print("[ERROR] MarkItDown is not installed.")
        print("        Install it with:  pip install 'markitdown[all]'")
        return False

    # Convert
    print(f"[INFO] Converting to Markdown...")
    print(f"       Input:  {os.path.basename(file_to_convert)}")

    try:
        md = MarkItDown(enable_plugins=False)
        result = md.convert(file_to_convert)
    except Exception as e:
        print(f"[ERROR] Error during conversion: {e}")
        # Clean up OCR temp file if it exists
        if ocr_temp_path and os.path.exists(ocr_temp_path):
            os.remove(ocr_temp_path)
        return False

    # Save result
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(result.text_content)

    print(f"       Output: {os.path.basename(output_path)}")
    print(f"       Path:   {output_path}")

    # Clean up temporary OCR file if it was generated
    if ocr_temp_path and os.path.exists(ocr_temp_path):
        os.remove(ocr_temp_path)
        print(f"[INFO] Temporary OCR file deleted: {os.path.basename(ocr_temp_path)}")

    return True
