#!/usr/bin/env python3
"""
convert_to_markdown.py
======================
Main orchestrator for converting files to Markdown.

Execution flow:
    1. Receives the path to the original file.
    2. Creates the TMP-brain/ folder in the project root (if it doesn't exist).
    3. Copies the original file to TMP-brain/ (does NOT move it).
    4. Normalizes the copy's filename in TMP-brain/.
    5. Runs the conversion (OCR if applicable + MarkItDown) on the copy.
    6. Validates the resulting .md:
       a. If OK → continue.
       b. If empty/defective → retry with OCR (if not already used).
       c. If still fails → report the file is corrupt.
    7. If validation succeeds:
       a. Deletes the copy of the original from TMP-brain/.
       b. Splits the .md into parts of ~100,000 characters.
       c. Deletes the full .md, only parts remain.
    8. Final result in TMP-brain/:
       └── part_1.md, part_2.md, ..., part_N.md

Usage:
    python convert_to_markdown.py "/path/to/file.pdf"
    python convert_to_markdown.py "/path/to/file.pdf" --ocr
    python convert_to_markdown.py "/path/to/file.pdf" --ocr --lang spa+eng

The original file is NEVER modified or moved.
"""

import sys
import os
import shutil
import argparse

# Add the script directory to the path for module imports
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from scripts.normalize import normalize_filename
from scripts.convert import convert_to_md
from scripts.validate import validate_markdown
from scripts.get_part import split_markdown


# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

# Temporary working directory (in the project root)
TMP_BRAIN_DIR = os.path.join(SCRIPT_DIR, "TMP-brain")


# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------

def ensure_tmp_brain() -> str:
    """Creates the TMP-brain/ folder if it doesn't exist and returns its path."""
    os.makedirs(TMP_BRAIN_DIR, exist_ok=True)
    return TMP_BRAIN_DIR


def clean_tmp_brain():
    """Cleans all files inside TMP-brain/ (but not the folder itself)."""
    if os.path.isdir(TMP_BRAIN_DIR):
        for item in os.listdir(TMP_BRAIN_DIR):
            item_path = os.path.join(TMP_BRAIN_DIR, item)
            if os.path.isfile(item_path):
                os.remove(item_path)


# ---------------------------------------------------------------------------
# Main flow
# ---------------------------------------------------------------------------

def process_file(input_path: str, use_ocr: bool = False, ocr_lang: str = "eng"):
    """
    Full flow: copy → normalize → convert → validate → split.

    Args:
        input_path: Absolute or relative path to the original file.
        use_ocr: If True, runs OCRmyPDF before converting.
        ocr_lang: Language(s) for Tesseract OCR.
    """
    # -----------------------------------------------------------------------
    # Step 1: Validate that the original file exists
    # -----------------------------------------------------------------------
    input_path = os.path.abspath(input_path)

    if not os.path.isfile(input_path):
        print(f"[ERROR] File does not exist: {input_path}")
        sys.exit(1)

    print("=" * 60)
    print("  MARKDOWN CONVERSION")
    print("=" * 60)
    print(f"[INFO] Original file: {input_path}")

    # -----------------------------------------------------------------------
    # Step 2: Create TMP-brain/ folder
    # -----------------------------------------------------------------------
    tmp_dir = ensure_tmp_brain()
    print(f"[INFO] Working directory: {tmp_dir}")

    # Clean previous files in TMP-brain/
    clean_tmp_brain()
    print(f"[INFO] Working directory cleaned.")

    # -----------------------------------------------------------------------
    # Step 3: Copy the original file to TMP-brain/
    # -----------------------------------------------------------------------
    original_name = os.path.basename(input_path)
    copy_path = os.path.join(tmp_dir, original_name)
    shutil.copy2(input_path, copy_path)
    print(f"[INFO] Copy created in TMP-brain/: {original_name}")

    # -----------------------------------------------------------------------
    # Step 4: Normalize the copy's filename
    # -----------------------------------------------------------------------
    name_no_ext, extension = os.path.splitext(original_name)
    normalized_name = normalize_filename(name_no_ext)
    extension_lower = extension.lower()
    new_name = normalized_name + extension_lower
    new_path = os.path.join(tmp_dir, new_name)

    if new_path != copy_path:
        # Avoid overwriting if it already exists
        if os.path.exists(new_path):
            counter = 1
            while os.path.exists(new_path):
                new_name = f"{normalized_name}_{counter}{extension_lower}"
                new_path = os.path.join(tmp_dir, new_name)
                counter += 1
            normalized_name = os.path.splitext(new_name)[0]

        print(f"[INFO] Renaming copy:")
        print(f"       Before: {original_name}")
        print(f"       After:  {new_name}")
        shutil.move(copy_path, new_path)
        copy_path = new_path

    # -----------------------------------------------------------------------
    # Step 5: Convert to Markdown
    # -----------------------------------------------------------------------
    md_path = os.path.join(tmp_dir, normalized_name + ".md")

    print(f"\n--- Conversion ---")
    success = convert_to_md(copy_path, md_path, use_ocr=use_ocr, ocr_lang=ocr_lang)

    # -----------------------------------------------------------------------
    # Step 6: Validate the result
    # -----------------------------------------------------------------------
    if success:
        valid, validation_msg = validate_markdown(md_path)
        print(f"\n--- Validation ---")

        if valid:
            print(f"[OK] {validation_msg}")
        else:
            print(f"[WARN] {validation_msg}")

            # If we didn't use OCR on the first attempt and it's a PDF, retry with OCR
            if not use_ocr and extension_lower == ".pdf":
                print(f"[INFO] Retrying with OCR enabled...")
                # Delete the defective .md
                if os.path.exists(md_path):
                    os.remove(md_path)
                success = convert_to_md(copy_path, md_path, use_ocr=True, ocr_lang=ocr_lang)
                if success:
                    valid, validation_msg = validate_markdown(md_path)
                    if valid:
                        print(f"[OK] {validation_msg}")
                    else:
                        print(f"[ERROR] {validation_msg}")
                else:
                    valid = False
            else:
                # Already tried with OCR or not a PDF — no more options
                valid = False
    else:
        # Conversion failed completely on the first attempt
        print(f"\n--- Validation ---")

        # If we didn't use OCR and it's a PDF, retry with OCR
        if not use_ocr and extension_lower == ".pdf":
            print(f"[WARN] Direct conversion failed. Retrying with OCR...")
            success = convert_to_md(copy_path, md_path, use_ocr=True, ocr_lang=ocr_lang)
            if success:
                valid, validation_msg = validate_markdown(md_path)
                if valid:
                    print(f"[OK] {validation_msg}")
                else:
                    print(f"[ERROR] {validation_msg}")
                    valid = False
            else:
                valid = False
        else:
            valid = False

    # If after all attempts we don't have a valid .md
    if not valid:
        print("")
        print("=" * 60)
        print("  ❌ CONVERSION FAILED")
        print("=" * 60)
        print(f"[ERROR] Could not generate a valid Markdown file")
        print(f"        from: {os.path.basename(input_path)}")
        print("")
        print("        Possible causes:")
        print("        - The file is corrupt or damaged.")
        print("        - The file is password-protected.")
        print("        - The file format is not supported.")
        print("        - The PDF is a scanned image and OCR could not")
        print("          extract text (try with --ocr and --lang).")
        print("")
        print("        Cannot continue with this file.")

        # Cleanup: delete temporary files
        clean_tmp_brain()
        sys.exit(1)

    # -----------------------------------------------------------------------
    # Step 7: Clean up the copy of the original from TMP-brain/
    # -----------------------------------------------------------------------
    print(f"\n--- Cleanup ---")
    if os.path.exists(copy_path):
        os.remove(copy_path)
        print(f"[INFO] Original copy deleted: {os.path.basename(copy_path)}")

    # -----------------------------------------------------------------------
    # Step 8: Split the .md into parts of ~100,000 characters
    # -----------------------------------------------------------------------
    print(f"\n--- Splitting into parts ---")
    parts = split_markdown(md_path, delete_original=True)

    if not parts:
        print("[ERROR] Could not create the parts.")
        sys.exit(1)

    # -----------------------------------------------------------------------
    # Final summary
    # -----------------------------------------------------------------------
    print("")
    print("=" * 60)
    print("  ✅ CONVERSION COMPLETE")
    print("=" * 60)
    print(f"  Original file: {os.path.basename(input_path)}")
    print(f"  (The original was NOT modified)")
    print(f"")
    print(f"  Output in: {tmp_dir}")
    print(f"  Parts generated: {len(parts)}")
    for part in parts:
        size = os.path.getsize(part)
        print(f"    - {os.path.basename(part)}  ({size:,} bytes)")
    print("=" * 60)


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Converts files to Markdown and splits them into parts. "
                    "Works in a temporary TMP-brain/ folder without modifying the original.",
        epilog="Examples:\n"
               '  python convert_to_markdown.py "file.pdf"\n'
               '  python convert_to_markdown.py "scanned.pdf" --ocr\n'
               '  python convert_to_markdown.py "book.pdf" --ocr --lang spa+eng\n',
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument(
        "file",
        help="Path to the file to convert (PDF, EPUB, DOCX, PPTX, XLSX, HTML, etc.)",
    )
    parser.add_argument(
        "--ocr",
        action="store_true",
        default=False,
        help="Enable OCRmyPDF for scanned PDFs. "
             "Generates a PDF with selectable text before converting to Markdown.",
    )
    parser.add_argument(
        "--lang",
        type=str,
        default="eng",
        help="Language(s) for Tesseract OCR (default: eng). "
             "Use ISO 639-3 codes separated by '+'. "
             "Examples: spa, eng+fra, deu, chi_sim",
    )

    args = parser.parse_args()
    process_file(args.file, use_ocr=args.ocr, ocr_lang=args.lang)
