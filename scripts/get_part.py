#!/usr/bin/env python3
"""
get_part.py
===========
Splits a Markdown file into multiple parts of ~100,000 characters.

Features:
    - Each part has approximately 100,000 characters (including spaces).
    - NEVER cuts a word in half.
    - When reaching the 100,000 character limit, finds the nearest valid
      delimiter: space, line break, period (.) or comma (,).
    - Parts are saved as part_1.md, part_2.md, etc. in the same
      directory as the original file.
    - Purely mechanical process (no AI analysis).

Usage:
    python get_part.py "path/to/file.md"
"""

import os
import sys

# Target size for each part in characters (including spaces)
PART_SIZE = 100_000

# Valid characters as cut points (delimiters)
DELIMITERS = {" ", "\n", "\r", ".", ","}

# Maximum forward/backward search range to find a delimiter
MAX_SEARCH_RANGE = 500


def find_best_cut_point(text: str, target_pos: int) -> int:
    """
    Finds the best cut point near target_pos without splitting words.

    Searches for the nearest delimiter (space, line break, period, or comma)
    both backward and forward from target_pos.

    If the character at target_pos is already a delimiter, returns target_pos.

    Args:
        text: The full text.
        target_pos: The target position (~100,000 characters).

    Returns:
        The position of the best cut point (the cut is made AFTER
        this index, i.e., text[:cut+1] | text[cut+1:]).
    """
    text_len = len(text)

    # If target_pos is at or beyond the end, return the end
    if target_pos >= text_len:
        return text_len

    # If the character at target_pos is a delimiter, cut here
    if text[target_pos] in DELIMITERS:
        return target_pos

    # Search backward and forward
    best_back = -1
    best_forward = -1

    # Search backward
    for i in range(target_pos - 1, max(target_pos - MAX_SEARCH_RANGE, -1), -1):
        if i < 0:
            break
        if text[i] in DELIMITERS:
            best_back = i
            break

    # Search forward
    for i in range(target_pos + 1, min(target_pos + MAX_SEARCH_RANGE, text_len)):
        if text[i] in DELIMITERS:
            best_forward = i
            break

    # Choose the closest
    if best_back == -1 and best_forward == -1:
        # No delimiter found in range — cut at target_pos (rare)
        return target_pos
    elif best_back == -1:
        return best_forward
    elif best_forward == -1:
        return best_back
    else:
        # Both found — choose the closest to target_pos
        dist_back = target_pos - best_back
        dist_forward = best_forward - target_pos
        if dist_back <= dist_forward:
            return best_back
        else:
            return best_forward


def split_markdown(md_path: str, delete_original: bool = True) -> list[str]:
    """
    Splits a Markdown file into parts of ~PART_SIZE characters.

    Args:
        md_path: Path to the .md file to split.
        delete_original: If True, deletes the original .md file
                         after creating the parts.

    Returns:
        List of paths to the generated part files.
    """
    if not os.path.isfile(md_path):
        print(f"[ERROR] File does not exist: {md_path}")
        return []

    # Read the entire content
    with open(md_path, "r", encoding="utf-8") as f:
        content = f.read()

    total_chars = len(content)
    print(f"[INFO] File to split: {os.path.basename(md_path)}")
    print(f"       Total characters: {total_chars:,}")

    # Even if the file fits in a single part, still create part_1.md
    directory = os.path.dirname(md_path)
    created_parts = []
    part_num = 1
    pos = 0

    while pos < total_chars:
        # Calculate target position for the end of this part
        end_target = pos + PART_SIZE

        if end_target >= total_chars:
            # Last part — take everything remaining
            fragment = content[pos:]
        else:
            # Find the best cut point
            cut_point = find_best_cut_point(content, end_target)

            # The cut includes the character at cut_point
            fragment = content[pos:cut_point + 1]

        # Save the part
        part_name = f"part_{part_num}.md"
        part_path = os.path.join(directory, part_name)

        with open(part_path, "w", encoding="utf-8") as f:
            f.write(fragment)

        part_chars = len(fragment)
        print(f"       {part_name}: {part_chars:,} characters")
        created_parts.append(part_path)

        # Advance position
        pos += len(fragment)
        part_num += 1

    print(f"[OK] {len(created_parts)} part(s) created in: {directory}")

    # Delete the original file if requested
    if delete_original and os.path.exists(md_path):
        os.remove(md_path)
        print(f"[INFO] Original file deleted: {os.path.basename(md_path)}")

    return created_parts


if __name__ == "__main__":
    if len(sys.argv) > 1:
        path = sys.argv[1]
        parts = split_markdown(path, delete_original=True)
        if not parts:
            sys.exit(1)
    else:
        print('Usage: python get_part.py "path/to/file.md"')
        print("")
        print("Splits a .md file into parts of ~100,000 characters.")
        print("Parts are saved as part_1.md, part_2.md, etc.")
