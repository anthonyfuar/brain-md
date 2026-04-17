# Brain.md — Project Context

> This file is automatically loaded by Claude at the start of every session.
> Keep it concise and focused on project-level context.

## What This Project Is

Brain.md is a **Claude Code skill** that converts books (PDF, EPUB, DOCX) into structured, AI-searchable Agent Skills for Claude Desktop.

It executes a 7-phase pipeline: Convert → Brain → Notes → Connections → Indexing → Search → Package.

## Project Structure

```
brainmd/
├── SKILL.md                        ← Entry point (read this first)
├── CLAUDE.md                       ← This file (project context)
├── README.md                       ← GitHub project page
├── LICENSE                         ← MIT License
├── THIRD_PARTY_NOTICES.md          ← Dependency attribution
├── convert_to_markdown.py          ← Main Python conversion script
├── scripts/                        ← Python modules (normalize, convert, validate, split)
├── references/                     ← Detailed phase documentation (loaded on demand)
│   ├── phase-1-convert-to-markdown.md
│   ├── phase-2-create-Brain.md
│   ├── phase-3-create-notes.md
│   ├── phase-4-connections.md
│   ├── phase-5-indexing.md
│   ├── phase-6-search.md
│   ├── phase-7-package.md
│   ├── install-guide.md
│   └── ocr-languages.md
├── templates/                      ← Note templates and syntax references
│   ├── note/                       ← One template per note category
│   ├── syntax-reference.md
│   └── connections-reference.md
└── TMP-brain/                      ← Temporary workspace (created at runtime)
```

## Conventions

- **Language:** All skill instructions and documentation are written in English
- **Naming:** Files use `kebab-case`. Python uses `snake_case`. Generated skill folders and skill names also use `kebab-case`
- **Notes:** Markdown with Wikilinks (`[[name|Display]]`), not standard Markdown links
- **Categories:** 5 fixed categories: `concept`, `framework`, `model`, `principle`, `technique`
- **Levels:** 4 fixed levels: `basic`, `intermediate`, `advanced`, `expert`
- **Tags:** Every note requires exactly 5 tags: `category`, `level`, `general-topic`, `specific-subtopic`, `application-domain`

## Key Rules

1. **Never modify the original file.** All work happens in `TMP-brain/`
2. **Phases execute in strict order.** No skipping, no reordering
3. **`book_context.md` max 500,000 characters.** Compact intelligently if exceeded
4. **Search: max 5-10 notes per operation, max 2 levels of connection depth**
5. **Scripts are stdlib-only.** No external Python dependencies beyond MarkItDown/OCRmyPDF
6. **Templates are read-only references.** Never modify template files during pipeline execution
7. **Final generated book folders must be portable skills.** They must use `SKILL.md` (uppercase) with valid YAML frontmatter: `name` max 64 chars (kebab-case), `description` max 1024 chars (third person)

## Tech Stack

- **Python 3.8+** — Main scripting language
- **MarkItDown** (Microsoft) — Document to Markdown conversion
- **OCRmyPDF** — OCR for scanned PDFs
- **Tesseract OCR** — OCR engine (system dependency)
- **Markdown + Wikilinks** — Output format with Wikilinks, frontmatter YAML, callouts
