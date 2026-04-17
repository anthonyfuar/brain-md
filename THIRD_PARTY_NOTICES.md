# Third-Party Notices

Brain.md uses the following third-party open-source software:

---

## MarkItDown

- **Project:** [microsoft/markitdown](https://github.com/microsoft/markitdown)
- **Author:** Microsoft Corporation
- **License:** MIT License
- **Purpose:** Converts documents (PDF, EPUB, DOCX, PPTX, XLSX, HTML, images) to Markdown format.
- **Usage in Brain.md:** Core conversion engine in Phase 1 of the pipeline. Brain.md does not modify or redistribute MarkItDown — it is installed as a Python dependency.

---

## OCRmyPDF

- **Project:** [ocrmypdf/OCRmyPDF](https://github.com/ocrmypdf/OCRmyPDF)
- **Author:** James R. Barlow
- **License:** Mozilla Public License 2.0 (MPL-2.0)
- **Purpose:** Adds an OCR text layer to scanned PDF documents, making them searchable and selectable.
- **Usage in Brain.md:** Pre-processing step for scanned PDFs in Phase 1. Brain.md does not modify or redistribute OCRmyPDF — it is installed as a system/pip dependency.

---

## Tesseract OCR

- **Project:** [tesseract-ocr/tesseract](https://github.com/tesseract-ocr/tesseract)
- **Author:** Google LLC (originally HP Labs)
- **License:** Apache License 2.0
- **Purpose:** Open-source OCR engine used by OCRmyPDF for text recognition.
- **Usage in Brain.md:** System-level dependency required by OCRmyPDF. Brain.md does not modify or redistribute Tesseract — it is installed as a system package.

---

## Ghostscript

- **Project:** [ArtifexSoftware/ghostpdl](https://github.com/ArtifexSoftware/ghostpdl)
- **Author:** Artifex Software, Inc.
- **License:** GNU Affero General Public License v3.0 (AGPL-3.0)
- **Purpose:** PDF/PostScript interpreter required by OCRmyPDF for PDF processing.
- **Usage in Brain.md:** System-level dependency required by OCRmyPDF. Brain.md does not modify or redistribute Ghostscript — it is installed as a system package.

---

## Note

Brain.md does not bundle, redistribute, or modify any of the above software. All dependencies are installed separately by the end user following the instructions in [references/install-guide.md](references/install-guide.md).
