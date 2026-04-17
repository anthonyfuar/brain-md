#!/usr/bin/env python3
"""
validate.py
===========
Validation module for generated Markdown files.

Verifies that the resulting .md file from conversion:
    - Exists on disk.
    - Is not 0 bytes.
    - Contains real text (not just whitespace).
    - Has a minimum amount of useful content.
"""

import os


# Minimum useful characters to consider the conversion successful.
# A single-page PDF normally produces at least a few dozen characters.
MIN_USEFUL_CHARS = 10


def validate_markdown(md_path: str) -> tuple[bool, str]:
    """
    Validates that a Markdown file has real, useful content.

    Args:
        md_path: Path to the .md file to validate.

    Returns:
        Tuple (is_valid, message):
            - is_valid: True if the file has useful content.
            - message: Description of the validation result.
    """
    # Verify that the file exists
    if not os.path.exists(md_path):
        return False, f"File does not exist: {md_path}"

    # Verify file size in bytes
    file_size = os.path.getsize(md_path)
    if file_size == 0:
        return False, "The .md file is empty (0 bytes)."

    # Read content
    try:
        with open(md_path, "r", encoding="utf-8") as f:
            content = f.read()
    except Exception as e:
        return False, f"Error reading the .md file: {e}"

    # Verify it's not just whitespace
    stripped_content = content.strip()
    if not stripped_content:
        return False, "The .md file only contains whitespace or line breaks (no real text)."

    # Verify minimum useful content length
    # Remove all whitespace to count only real characters
    useful_chars = len(stripped_content.replace(" ", "").replace("\n", "").replace("\r", "").replace("\t", ""))
    if useful_chars < MIN_USEFUL_CHARS:
        return False, (
            f"The .md file has very little useful content "
            f"({useful_chars} characters, minimum expected: {MIN_USEFUL_CHARS})."
        )

    # All good
    total_chars = len(content)
    total_lines = content.count("\n") + 1
    return True, (
        f"Validation successful: {total_chars:,} characters, "
        f"{total_lines:,} lines."
    )


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        path = sys.argv[1]
        valid, msg = validate_markdown(path)
        status = "[OK]" if valid else "[ERROR]"
        print(f"{status} {msg}")
        sys.exit(0 if valid else 1)
    else:
        print('Usage: python validate.py "path/to/file.md"')
