#!/usr/bin/env python3
"""
normalize.py
============
Filename normalization module.

Normalization rules:
    - Decomposes Unicode characters and removes diacritical marks (accents).
    - Replaces spaces with underscores.
    - Removes everything except letters, numbers, underscores, and hyphens.
    - Collapses consecutive underscores into one.
    - Converts to lowercase.
    - Strips leading and trailing underscores/hyphens.
"""

import re
import unicodedata


def normalize_filename(name: str) -> str:
    """
    Normalizes a filename for maximum compatibility.

    Args:
        name: Original filename (without extension).

    Returns:
        Normalized name.

    Examples:
        >>> normalize_filename("My Book (2024 Edition) - Chapter")
        'my_book_2024_edition_-_chapter'
        >>> normalize_filename("Data Analysis")
        'data_analysis'
    """
    # Step 1: Unicode NFD normalization and diacritical mark removal
    nfkd = unicodedata.normalize("NFKD", name)
    no_accents = "".join(c for c in nfkd if not unicodedata.combining(c))

    # Step 2: Replace spaces (and tabs, etc.) with underscores
    result = re.sub(r"\s+", "_", no_accents)

    # Step 3: Remove everything that is NOT a letter, number, underscore, or hyphen
    result = re.sub(r"[^a-zA-Z0-9_\-]", "", result)

    # Step 4: Collapse consecutive underscores
    result = re.sub(r"_+", "_", result)

    # Step 5: Lowercase
    result = result.lower()

    # Step 6: Strip leading/trailing underscores and hyphens
    result = result.strip("_-")

    # Fallback: if the name ends up empty
    if not result:
        result = "converted_file"

    return result


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        original = sys.argv[1]
        normalized = normalize_filename(original)
        print(f"Original:   {original}")
        print(f"Normalized: {normalized}")
    else:
        print('Usage: python normalize.py "filename"')
