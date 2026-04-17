# Phase 1: Convert Files to Markdown with MarkItDown

## Description

This phase converts files (PDF, EPUB, DOCX, PPTX, XLSX, HTML, images, CSV, JSON, XML, ZIP, etc.) to Markdown format using Microsoft's **MarkItDown** library.

For **scanned PDFs** (images without selectable text), **OCRmyPDF** is used to add an OCR text layer to the PDF, generating a searchable/selectable PDF, which is then converted to Markdown with MarkItDown.

The process works in a **temporary folder** (`TMP-brain/`) without ever modifying the original file. The final result is **parts of ~100,000 characters** ready for processing.

> **Prerequisite:** Before using this phase, make sure the environment is set up by following the instructions in [references/install-guide.md](references/install-guide.md).
>
> **Does the user need to add an OCR language?** If the user requests installing a new OCR language, or if converting a scanned PDF produces recognition errors due to incorrect language, see [references/ocr-languages.md](references/ocr-languages.md) for detailed instructions on how to add languages at any time.

---

## Project Structure

```
brainmd/
├── SKILL.md                      # Main skill entry point
├── CLAUDE.md                     # Project context for the agent
├── convert_to_markdown.py        # Main orchestrator
├── scripts/                      # Support modules
│   ├── __init__.py
│   ├── normalize.py              # Filename normalization
│   ├── convert.py                # OCR + MarkItDown
│   ├── validate.py               # Resulting .md validation
│   └── get_part.py               # Splitting into ~100K char parts
├── references/                   # Detailed documentation for each phase
│   ├── phase-1-convert-to-markdown.md  # This file (instructions)
│   ├── phase-2-create-brain.md         # Step 2: generate book context
│   ├── phase-3-create-notes.md         # Step 3: create individual notes
│   ├── phase-4-connections.md          # Step 4: interconnect notes
│   ├── phase-5-indexing.md             # Step 5: create navigation indexes
│   ├── phase-6-search.md               # Step 6: define search protocol
│   ├── phase-7-package.md              # Step 7: package final skill
│   ├── install-guide.md                # Environment setup
│   └── ocr-languages.md                # OCR language reference
├── templates/                    # Templates and syntax references
│   ├── note/                     # Note templates
│   ├── syntax-reference.md       # Markdown + Wikilinks syntax reference
│   └── connections-reference.md  # Connections reference
└── TMP-brain/                    # Temporary folder (created automatically)
    └── part_1.md, part_2.md, ... # Final result
```

---

## Usage Instructions

### Step 1: Run the conversion

The `convert_to_markdown.py` script is located in the project root. Run it by passing the path of the file to convert:

#### Direct conversion (PDF with text, DOCX, EPUB, etc.)

**Windows:**
```powershell
python convert_to_markdown.py "C:\path\to\file.pdf"
```

**macOS / Linux:**
```bash
python3 convert_to_markdown.py "/path/to/file.pdf"
```

#### Conversion with OCR (for scanned/image PDFs)

Use the `--ocr` flag to process scanned PDFs. OCRmyPDF will generate a PDF with selectable text, then MarkItDown will convert it to Markdown:

**Windows:**
```powershell
python convert_to_markdown.py "C:\path\to\scanned.pdf" --ocr
```

**macOS / Linux:**
```bash
python3 convert_to_markdown.py "/path/to/scanned.pdf" --ocr
```

#### Conversion with OCR in a specific language

By default, OCR uses English (`eng`). For other languages, use the `--lang` flag with ISO 639-3 codes:

**Windows:**
```powershell
# Spanish
python convert_to_markdown.py "document.pdf" --ocr --lang spa

# Spanish and English
python convert_to_markdown.py "document.pdf" --ocr --lang spa+eng

# French
python convert_to_markdown.py "document.pdf" --ocr --lang fra
```

**macOS / Linux:**
```bash
# Spanish
python3 convert_to_markdown.py "document.pdf" --ocr --lang spa

# Spanish and English
python3 convert_to_markdown.py "document.pdf" --ocr --lang spa+eng

# French
python3 convert_to_markdown.py "document.pdf" --ocr --lang fra
```

> **Note:** You must have the corresponding language pack installed in Tesseract. See [references/install-guide.md](references/install-guide.md) Step 4.1.

---

### Step 2: What the script does automatically

1. **Validates** that the original file exists.
2. **Creates** the temporary `TMP-brain/` folder in the project root (if it doesn't exist).
3. **Cleans** previous files in `TMP-brain/`.
4. **Copies** the original file to `TMP-brain/` (the original is NEVER modified or moved).
5. **Normalizes** the copy's filename:
   - Removes accents (`é` → `e`, `ñ` → `n`, `ü` → `u`)
   - Replaces spaces with underscores
   - Removes special characters (parentheses, commas, extra periods, etc.)
   - Converts to lowercase
   - Only allows: `a-z`, `0-9`, `_`, `-`
   - Example: `My Book (2024 Edition) - Chapter.pdf` → `my_book_2024_edition_-_chapter.pdf`
6. **(If --ocr)** Runs OCRmyPDF on the PDF copy:
   - Adds an OCR text layer
   - Automatically rotates misoriented pages
   - Straightens skewed pages (deskew)
   - If the PDF already has text, detects it and skips OCR
7. **Converts** the content to Markdown using MarkItDown.
8. **Validates** the resulting `.md` file:
   - Verifies it's not empty (0 bytes)
   - Verifies it contains real text (not just whitespace)
   - Verifies it has minimum useful content
   - **If it fails and OCR wasn't used**: automatically retries with OCR enabled
   - **If it still fails**: informs the user the file is corrupt or cannot be processed
9. **Deletes** the copy of the original file from `TMP-brain/` (only the .md remains).
10. **Extracts the book info** from the full `.md`:
    - Reads the `.md` file content before splitting.
    - Extracts all possible bibliographic metadata: title, author, publisher, year, ISBN, language, edition, translator, pages, category, country, collection.
    - Creates the `book_context.md` file in `TMP-brain/` with the book info as the first section.
    - **This MUST be done BEFORE deleting the full `.md`**, since the split parts may not contain the complete metadata.
11. **Splits** the `.md` into parts of ~100,000 characters:
    - Each part has approximately 100,000 characters (including spaces)
    - Does not cut words in half (finds the nearest space, line break, period, or comma)
    - Parts are saved as `part_1.md`, `part_2.md`, etc.
12. **Deletes** the full `.md` file, leaving only the parts and `book_context.md`.

---

### Step 3: Verify the result

After conversion, verify the generated parts in `TMP-brain/`:

**Windows:**
```powershell
# View files in TMP-brain
Get-ChildItem "TMP-brain\" | Format-Table Name, Length

# View the beginning of a part
Get-Content "TMP-brain\part_1.md" | Select-Object -First 20
```

**macOS / Linux:**
```bash
# View files in TMP-brain
ls -la TMP-brain/

# View the beginning of a part
head -20 TMP-brain/part_1.md
```

The script will print a summary upon completion:

#### Successful conversion:
```
============================================================
  MARKDOWN CONVERSION
============================================================
[INFO] Original file: /Users/user/documents/My Book.pdf
[INFO] Working directory: /project/brainmd/TMP-brain
[INFO] Working directory cleaned.
[INFO] Copy created in TMP-brain/: My Book.pdf
[INFO] Renaming copy:
       Before: My Book.pdf
       After:  my_book.pdf

--- Conversion ---
[INFO] Converting to Markdown...
       Input:  my_book.pdf
       Output: my_book.md
       Path:   /project/brainmd/TMP-brain/my_book.md

--- Validation ---
[OK] Validation successful: 250,000 characters, 5,200 lines.

--- Cleanup ---
[INFO] Original copy deleted: my_book.pdf

--- Splitting into parts ---
[INFO] File to split: my_book.md
       Total characters: 250,000
       part_1.md: 100,000 characters
       part_2.md: 100,000 characters
       part_3.md: 50,000 characters
[OK] 3 part(s) created in: /project/brainmd/TMP-brain
[INFO] Original file deleted: my_book.md

============================================================
  ✅ CONVERSION COMPLETE
============================================================
  Original file: My Book.pdf
  (The original was NOT modified)

  Output in: /project/brainmd/TMP-brain
  Parts generated: 3
    - part_1.md  (100,234 bytes)
    - part_2.md  (99,987 bytes)
    - part_3.md  (50,123 bytes)
============================================================
```

#### Failed conversion (corrupt/incompatible file):
```
============================================================
  ❌ CONVERSION FAILED
============================================================
[ERROR] Could not generate a valid Markdown file
        from: corrupt_file.pdf

        Possible causes:
        - The file is corrupt or damaged.
        - The file is password-protected.
        - The file format is not supported.
        - The PDF is a scanned image and OCR could not
          extract text (try with --ocr and --lang).

        Cannot continue with this file.
```

---

### Full example

```
Original file: /Users/user/docs/Data Analysis (Final Edition).pdf

The original is NOT modified. Everything happens in TMP-brain/:

TMP-brain/
├── part_1.md  (~100,000 characters)
├── part_2.md  (~100,000 characters)
└── part_3.md  (the rest)
```

---

### About part splitting (get_part.py)

- Each part has **~100,000 characters** (including spaces).
- The splitting is **mechanical** (no AI involved).
- When reaching the 100,000 character limit, the script finds the **nearest delimiter** (space, line break, period, or comma) both backward and forward, and cuts at whichever is closest.
- This means parts may be slightly above or below 100,000 characters, but a word is **never** cut in half.
- If the complete file has fewer than 100,000 characters, a single part is generated (`part_1.md`).

---

### Complete OCR Language Reference (Tesseract)

Tesseract supports **120+ languages**. Use the ISO 639-3 code with the `--lang` flag. For multiple languages, separate them with `+` (example: `--lang spa+eng`).

> **Tip:** To see which languages you have installed on your system, run:
> ```bash
> tesseract --list-langs
> ```

#### Western Europe

| Language | Code | Variants |
|----------|------|----------|
| English | `eng` | `enm` (Middle English) |
| Spanish | `spa` | `spa_old` (Old Spanish) |
| French | `fra` | `frm` (Middle French) |
| German | `deu` | `deu_frak` (Fraktur), `deu_latf` (Latin script) |
| Italian | `ita` | `ita_old` (Old Italian) |
| Portuguese | `por` | — |
| Catalan | `cat` | — |
| Galician | `glg` | — |
| Basque | `eus` | — |
| Dutch | `nld` | — |
| West Frisian | `fry` | — |
| Luxembourgish | `ltz` | — |
| Occitan | `oci` | — |
| Breton | `bre` | — |
| Welsh | `cym` | — |
| Irish | `gle` | — |
| Scottish Gaelic | `gla` | — |
| Corsican | `cos` | — |

#### Northern Europe

| Language | Code | Variants |
|----------|------|----------|
| Danish | `dan` | `dan_frak` (Fraktur) |
| Swedish | `swe` | — |
| Norwegian | `nor` | — |
| Finnish | `fin` | — |
| Icelandic | `isl` | — |
| Faroese | `fao` | — |
| Estonian | `est` | — |
| Latvian | `lav` | — |
| Lithuanian | `lit` | — |

#### Eastern and Central Europe

| Language | Code | Variants |
|----------|------|----------|
| Russian | `rus` | — |
| Polish | `pol` | — |
| Czech | `ces` | — |
| Slovak | `slk` | `slk_frak` (Fraktur) |
| Hungarian | `hun` | — |
| Romanian | `ron` | — |
| Bulgarian | `bul` | — |
| Serbian | `srp` | `srp_latn` (Latin script) |
| Croatian | `hrv` | — |
| Bosnian | `bos` | — |
| Slovenian | `slv` | — |
| Macedonian | `mkd` | — |
| Ukrainian | `ukr` | — |
| Belarusian | `bel` | — |
| Albanian | `sqi` | — |
| Maltese | `mlt` | — |

#### Eastern Europe / Central Asia

| Language | Code | Variants |
|----------|------|----------|
| Turkish | `tur` | — |
| Azerbaijani | `aze` | `aze_cyrl` (Cyrillic) |
| Kazakh | `kaz` | — |
| Kyrgyz | `kir` | — |
| Uzbek | `uzb` | `uzb_cyrl` (Cyrillic) |
| Tajik | `tgk` | — |
| Turkmen | `tuk` | — |
| Georgian | `kat` | `kat_old` (Old Georgian) |
| Armenian | `hye` | — |

#### East Asia

| Language | Code | Variants |
|----------|------|----------|
| Simplified Chinese | `chi_sim` | `chi_sim_vert` (vertical) |
| Traditional Chinese | `chi_tra` | `chi_tra_vert` (vertical) |
| Japanese | `jpn` | `jpn_vert` (vertical) |
| Korean | `kor` | `kor_vert` (vertical) |
| Mongolian | `mon` | — |
| Tibetan | `bod` | — |

#### South Asia

| Language | Code |
|----------|------|
| Hindi | `hin` |
| Bengali | `ben` |
| Tamil | `tam` |
| Telugu | `tel` |
| Kannada | `kan` |
| Malayalam | `mal` |
| Gujarati | `guj` |
| Marathi | `mar` |
| Punjabi | `pan` |
| Oriya | `ori` |
| Assamese | `asm` |
| Nepali | `nep` |
| Sanskrit | `san` |
| Sinhala | `sin` |
| Dhivehi (Maldivian) | `div` |
| Dzongkha | `dzo` |

#### Southeast Asia

| Language | Code |
|----------|------|
| Thai | `tha` |
| Vietnamese | `vie` |
| Indonesian | `ind` |
| Malay | `msa` |
| Filipino (Tagalog) | `fil` |
| Javanese | `jav` |
| Cebuano | `ceb` |
| Khmer (Cambodian) | `khm` |
| Lao | `lao` |
| Burmese | `mya` |

#### Middle East

| Language | Code |
|----------|------|
| Arabic | `ara` |
| Hebrew | `heb` |
| Persian (Farsi) | `fas` |
| Kurdish (Kurmanji) | `kmr` |
| Pashto | `pus` |
| Syriac | `syr` |
| Uyghur | `uig` |
| Yiddish | `yid` |

#### Africa

| Language | Code |
|----------|------|
| Afrikaans | `afr` |
| Amharic | `amh` |
| Swahili | `swa` |
| Yoruba | `yor` |

#### Oceania and Others

| Language | Code |
|----------|------|
| Maori | `mri` |
| Inuktitut | `iku` |
| Cherokee | `chr` |
| Haitian Creole | `hat` |
| Esperanto | `epo` |
| Latin | `lat` |
| Ancient Greek | `grc` |
| Modern Greek | `ell` |

#### Special / Scripts

| Code | Description |
|------|-------------|
| `osd` | Orientation and script detection (required by some functions) |
| `equ` | Mathematical equations |

---

### How to use multiple languages

For documents with more than one language, combine codes with `+`:

```bash
# Bilingual Spanish-English document
python convert_to_markdown.py "doc.pdf" --ocr --lang spa+eng

# Trilingual French-German-English document
python convert_to_markdown.py "doc.pdf" --ocr --lang fra+deu+eng

# Simplified Chinese document with some English
python convert_to_markdown.py "doc.pdf" --ocr --lang chi_sim+eng

# Vertical Japanese text with English
python convert_to_markdown.py "doc.pdf" --ocr --lang jpn_vert+eng
```

> **Note:** Adding too many languages can reduce OCR accuracy and increase processing time. Only use the languages actually present in the document.

---

### Next Step: Create the Brain

Once conversion is finished and parts are generated in `TMP-brain/`, the next step is to generate the intelligent book context.

**See [references/phase-2-create-brain.md](references/phase-2-create-brain.md)** for the complete instructions for the next step, which includes:

1. Deep reading and understanding of each part.
2. Generation of `book_context.md` with the full essence of the book.
3. Size control (500,000 character limit).
4. Final cleanup (deletion of parts).

**Complete phase chain:**
1. **`Phase 1 (Convert)`** — Convert file to Markdown (this phase) → [phase-1-convert-to-markdown.md](phase-1-convert-to-markdown.md)
2. `Phase 2 (Brain)` — Generate intelligent book context → [phase-2-create-brain.md](phase-2-create-brain.md)
3. `Phase 3 (Notes)` — Create individual notes → [phase-3-create-notes.md](phase-3-create-notes.md)
4. `Phase 4 (Connections)` — Interconnect notes + delete `part_*.md` → [phase-4-connections.md](phase-4-connections.md)
5. `Phase 5 (Indexing)` — Create navigation indexes + delete `book_context.md` → [phase-5-indexing.md](phase-5-indexing.md)
6. `Phase 6 (Search)` — Define intelligent search protocol → [phase-6-search.md](phase-6-search.md)
7. `Phase 7 (Package)` — Create final skill + rename folder + deliver to user → [phase-7-package.md](phase-7-package.md)
