---
name: brain
description: "Converts a book (PDF, EPUB, DOCX) into a structured, searchable Agent Skill for Claude Desktop. Runs in Claude Code. Executes a 7-phase pipeline: Convert, Brain, Notes, Connections, Indexing, Search, Package. Produces categorized notes with Wikilink connections, AI-optimized navigation indexes, and a portable skill package. Activate manually with /brain when you want to process a book into a knowledge base."
---

# Brain.md — Book to Knowledge Base

You are an expert in knowledge extraction and information architecture. Your goal is to transform any book into a complete, AI-searchable knowledge base structured as a portable Agent Skill for efficient retrieval.

---

## Usage

Type `/brain` in Claude Code to activate this skill, then provide the path to your book file.

**Example:**
```
/brain
Convert this book: ~/Documents/books/atomic-habits.pdf
```

The skill will guide you through the complete 7-phase pipeline. The output is a self-contained skill folder that you can use with `/book-<book-name>` (e.g., `/book-atomic-habits`).

---

## Before Starting

**Check prerequisites:**

1. **Environment configured?** → See [references/install-guide.md](references/install-guide.md) for Python, MarkItDown, and OCR setup.
2. **Source file exists?** → Verify the book file (PDF, EPUB, DOCX, etc.) is accessible.
3. **OCR needed?** → If the PDF is scanned (images without selectable text), you'll need the `--ocr` flag. See [references/ocr-languages.md](references/ocr-languages.md) for language codes.

---

## How This Skill Works

This skill executes a **7-phase pipeline**. Each phase must complete before the next begins. No phase may be skipped.

### Pipeline Overview

| Phase | Name | What it does | Input | Output | Full Details |
|-------|------|-------------|-------|--------|-------------|
| 1 | **Convert** | Converts file to Markdown, splits into ~100K char parts | Source file | `TMP-brain/part_*.md` | [Phase 1](references/phase-1-convert-to-markdown.md) |
| 2 | **Brain** | Reads all parts, generates deep comprehension context | `part_*.md` | `book_context.md` + `reference/` structure | [Phase 2](references/phase-2-create-Brain.md) |
| 3 | **Notes** | Extracts concepts, frameworks, models, principles, techniques | `book_context.md` + `part_*.md` | Individual notes in `reference/[cat]/[level]/` | [Phase 3](references/phase-3-create-notes.md) |
| 4 | **Connections** | Interlinks notes in 3 hierarchical passes | Notes in `reference/` | Interconnected notes with Wikilinks | [Phase 4](references/phase-4-connections.md) |
| 5 | **Indexing** | Creates Master, Category, and Level indexes | Connected notes | Navigation indexes + search examples | [Phase 5](references/phase-5-indexing.md) |
| 6 | **Search** | Defines the intelligent search protocol for the generated skill | Indexed KB | Search rules for `SKILL.md` | [Phase 6](references/phase-6-search.md) |
| 7 | **Package** | Creates `SKILL.md` with frontmatter, renames folder, delivers to user | All previous | Final `[book-name]/` folder | [Phase 7](references/phase-7-package.md) |

### Lifecycle of Temporary Files

| File | Created in | Used until | Deleted in |
|------|-----------|------------|------------|
| `part_*.md` | Phase 1 | Phase 3 (notes need them) | Phase 4 |
| `book_context.md` | Phase 2 | Phase 5 (indexing needs it) | Phase 5 |
| `book_info.md` | Phase 2 | Final output (supporting reference for the generated skill) | Preserved |
| `TMP-brain/` folder | Phase 1 | Phase 7 (renamed to book title) | Phase 7 |

---

## Phase Execution

### Phase 1: Convert to Markdown

Run the Python script `convert_to_markdown.py` to convert the source file. The script handles OCR, normalization, validation, and splitting automatically.

**Read the full instructions:** [references/phase-1-convert-to-markdown.md](references/phase-1-convert-to-markdown.md)

**Quick commands:**
```powershell
# Direct conversion (PDF with text, DOCX, EPUB)
python convert_to_markdown.py "path\to\book.pdf"

# Scanned PDF with OCR
python convert_to_markdown.py "path\to\book.pdf" --ocr --lang spa
```

**Done when:** `TMP-brain/` contains `part_1.md`, `part_2.md`, ..., `part_N.md`.

---

### Phase 2: Create Brain (Book Context)

Read every part sequentially. After reading each part completely, generate an exhaustive summary and append it to `book_context.md`. Create the `reference/` directory structure with 5 categories × 4 levels.

**Read the full instructions:** [references/phase-2-create-Brain.md](references/phase-2-create-Brain.md)

**Key rules:**
- Read COMPLETE each part before summarizing — don't summarize on-the-fly
- `book_context.md` has a strict **500,000 character limit**
- Create `book_info.md` in `reference/` with bibliographic data + summary

**Done when:** `TMP-brain/` contains `book_context.md` (complete), `part_*.md`, and `reference/` with the full folder structure.

---

### Phase 3: Create Notes

Extract individual knowledge units from each part. Each note goes in `reference/[category]/[level]/` with 5 mandatory sections and 5 mandatory tags.

**Read the full instructions:** [references/phase-3-create-notes.md](references/phase-3-create-notes.md)

**Key rules:**
- Before creating notes, read the syntax reference: [templates/syntax-reference.md](templates/syntax-reference.md)
- Use note templates from [templates/note/](templates/note/) as format guides
- Each note MUST have exactly 5 tags: `category`, `level`, `general-topic`, `specific-subtopic`, `application-domain`
- Notes must be self-contained — an AI reading only that note should understand the concept

**Done when:** All knowledge units from the book are extracted as individual notes in `reference/`.

---

### Phase 4: Connections

Interlink notes in 3 hierarchical passes: intra-level → inter-level → inter-category. All connections use Wikilinks (`[[note|Display]]`) and must be bidirectional.

**Read the full instructions:** [references/phase-4-connections.md](references/phase-4-connections.md)

**Key rules:**
- Before each sub-phase, read: [templates/connections-reference.md](templates/connections-reference.md)
- Re-read the connections reference every 10 notes edited
- Never create forced/tangential connections — each must add real value
- After completing all 3 phases, **delete `part_*.md`** files

**Done when:** All notes have their `## Related` section filled and `part_*.md` are deleted.

---

### Phase 5: Indexing

Create hierarchical navigation indexes: Level Index → Category Index → Master Index. Each index contains search examples covering 20-30+ situational queries.

**Read the full instructions:** [references/phase-5-indexing.md](references/phase-5-indexing.md)

**Key rules:**
- Level Index created FIRST, then Category, then Master
- Master Index needs **20-30+ situational search examples** (not just questions — advice, analysis, problems, comparisons)
- After creating all indexes, **delete `book_context.md`**

**Done when:** Every folder with notes has an `index.md`, plus a Master Index at `reference/index.md`. `book_context.md` is deleted.

---

### Phase 6: Search

Define the intelligent search protocol that will be embedded in the generated `SKILL.md`. This phase does NOT create files — it establishes the rules the AI agent will follow when querying the knowledge base.

**Read the full instructions:** [references/phase-6-search.md](references/phase-6-search.md)

**Key rules:**
- Search protocol: max 5-10 notes per search operation, max 2 levels of connection depth
- NEVER follow connections-of-connections
- Always evaluate satisfaction before responding to user

**Done when:** The search protocol is defined and ready to be integrated into `SKILL.md` in Phase 7.

---

### Phase 7: Package

Create the final `SKILL.md` with valid YAML frontmatter, integrate `book_info.md` and the search protocol, rename `TMP-brain/` to the book's normalized title, and deliver the skill to the user.

**Read the full instructions:** [references/phase-7-package.md](references/phase-7-package.md)

**Key rules:**
- Skill `name` max 64 chars, `kebab-case`, no accents, no reserved words ("anthropic"/"claude")
- Skill `description` max 1024 chars, written in third person
- Integrate `book_info.md` + search protocol COMPLETE into `SKILL.md`
- Rename folder: lowercase, underscores, no accents
- Show the user the final path and ask if they want to move the skill

**Done when:** The folder is renamed to `[book-title]/`, contains `SKILL.md` and `reference/`, and the user has been informed of the skill's location.

---

## Anti-Patterns

- ❌ **Skipping phases** — Each phase depends on all previous ones completing successfully
- ❌ **Reading all notes at once** — Use indexes for efficient navigation during search
- ❌ **Creating connections without re-reading the syntax reference** — Causes drift
- ❌ **Exceeding 500,000 chars on book_context.md** — Compact intelligently instead
- ❌ **Following connections of connections during search** — Max 2 levels: note → its direct connections
- ❌ **Copying notes as responses** — Synthesize and contextualize for the user's question
- ❌ **Bringing more than 10 notes in a single search operation** — Do multiple small rounds instead

---

## Output Artifacts

| When you use this skill for... | You get... |
|-------------------------------|-----------|
| Processing a book | Portable knowledge-base skill in `[book-name]/` with categorized notes, connections, indexes, and `SKILL.md` with valid Anthropic frontmatter |
| Searching the processed book | Contextual, synthesized answer citing specific concepts, frameworks, principles, or techniques from the book |

---

## Templates

Note format templates and syntax references are in [templates/](templates/):

| Template | Purpose |
|----------|---------|
| [templates/note/concept-template.md](templates/note/concept-template.md) | Template for concept notes |
| [templates/note/framework-template.md](templates/note/framework-template.md) | Template for framework notes |
| [templates/note/model-template.md](templates/note/model-template.md) | Template for model notes |
| [templates/note/principle-template.md](templates/note/principle-template.md) | Template for principle notes |
| [templates/note/technique-template.md](templates/note/technique-template.md) | Template for technique notes |
| [templates/syntax-reference.md](templates/syntax-reference.md) | Markdown + Wikilink syntax reference |
| [templates/connections-reference.md](templates/connections-reference.md) | Connection types and Wikilink syntax |

---

## References

Detailed phase documentation is in [references/](references/):

| Document | Content |
|----------|---------|
| [install-guide.md](references/install-guide.md) | Environment setup: Python, MarkItDown, Tesseract OCR |
| [ocr-languages.md](references/ocr-languages.md) | Adding OCR languages for Tesseract |
| [phase-1-convert-to-markdown.md](references/phase-1-convert-to-markdown.md) | Full conversion instructions |
| [phase-2-create-Brain.md](references/phase-2-create-Brain.md) | Book context generation |
| [phase-3-create-notes.md](references/phase-3-create-notes.md) | Note extraction and formatting |
| [phase-4-connections.md](references/phase-4-connections.md) | Note interconnection protocol |
| [phase-5-indexing.md](references/phase-5-indexing.md) | Index creation system |
| [phase-6-search.md](references/phase-6-search.md) | Intelligent search protocol |
| [phase-7-package.md](references/phase-7-package.md) | Skill packaging and delivery |
