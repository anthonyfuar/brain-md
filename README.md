<div align="center">

<img src="https://emoji.aranja.com/emojis/apple/1f9e0.png" width="120" alt="Brain.md">

# Brain.md

**turn book into brain. no bloat. no vector db. just organized knowledge.**

A Claude Code skill that converts any book (PDF, EPUB, DOCX) into a portable **Agent Skill**<br>for Claude Desktop or Claude Code — no scripts, no vector DB, no dependencies.<br>Just drop the folder and start asking questions.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8+-green.svg)](https://www.python.org/)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-Compatible-blueviolet.svg)](https://github.com/anthropics/skills)
[![Claude Code](https://img.shields.io/badge/Claude_Code-Skill-orange.svg)](https://docs.anthropic.com/en/docs/claude-code)

[Why Brain.md?](#why-brainmd) • [How It Works](#how-it-works) • [Note Anatomy](#anatomy-of-a-note) • [Search Algorithm](#the-search-algorithm) • [Install](#install) • [Usage](#usage) • [Disclaimer](#disclaimer)

</div>

---

## Why Brain.md?

You have a 400-page book. You want Claude to answer questions about it. You have three options:

### ❌ Option 1: Dump the full book in context

Paste the entire book into the conversation. Claude reads everything — every time.

- 🔴 **Massive token consumption** — the full book is loaded into context on every query
- 🔴 **Slow responses** — Claude has to wade through irrelevant content
- 🔴 **Context window limit** — most books won't even fit

### ❌ Option 2: RAG (Retrieval-Augmented Generation)

Chunk the book, embed it into a vector database, and use a retrieval model to find relevant chunks.

- 🔴 **Infrastructure overhead** — you need a vector DB, an embedding model, and a re-ranker
- 🔴 **Higher cost** — three models running per query instead of one
- 🔴 **Blind retrieval** — returns the top-K chunks, which may omit critical context further down
- 🔴 **No structure** — chunks are arbitrary text slices, not organized knowledge
- 🔴 **No connections** — chunk A has no idea it's related to chunk B

### ✅ Option 3: Brain.md

Deconstruct the book into a **portable Agent Skill** — organized, interconnected knowledge that Claude can navigate like an expert. No scripts, no database, no infrastructure.

- 🟢 **Minimal token usage** — Claude reads only the index + the relevant notes, not the whole book
- 🟢 **Structured knowledge** — categorized by type (concept, framework, model, principle, technique) and difficulty level (basic → expert)
- 🟢 **Smart navigation** — hierarchical indexes tell Claude exactly where to look
- 🟢 **Connected knowledge** — Wikilinks between notes let Claude follow relationships and build complete answers
- 🟢 **Zero infrastructure** — the output is a folder. Drop it into your skills directory and it works

```
┌─────────────────────────────────────────────┐
│           TOKEN EFFICIENCY                  │
│                                             │
│  Full book in context   ████████████  100%  │
│  RAG pipeline           ██████░░░░░░   55%  │
│  Brain.md               ██░░░░░░░░░░   15%  │
│                                             │
│  Same answer. Fewer tokens. Zero infra.     │
└─────────────────────────────────────────────┘
```

> ⭐ **If this sounds useful, consider giving Brain.md a star** — it helps others discover the project.

---

## How It Works

Brain.md doesn't just slice your book into chunks — it **understands** it and reorganizes it into a navigable knowledge base.

### The Knowledge Architecture

Every book is broken down into **atomic notes** — self-contained units of knowledge, each categorized and leveled:

```
📚 atomic-habits/
├── SKILL.md                          ← Claude reads this first
└── reference/
    ├── index.md                      ← Master navigation index
    │
    ├── concept/                      ← What things ARE
    │   ├── basic/                    ← Entry-level definitions
    │   ├── intermediate/             ← Applied understanding
    │   ├── advanced/                 ← Deep analysis
    │   └── expert/                   ← Mastery-level synthesis
    │
    ├── framework/                    ← Complete SYSTEMS and methodologies
    ├── model/                        ← MENTAL MODELS and representations
    ├── principle/                    ← RULES, laws, and truths
    └── technique/                    ← Step-by-step HOW-TOs
```

### 5 Categories × 4 Levels = Precision

| Category | What it contains | Example |
|----------|-----------------|---------|
| **Concept** | Definitions, ideas, building blocks | "What is a habit loop?" |
| **Framework** | Complete systems and methodologies | "The 4 Laws of Behavior Change" |
| **Model** | Mental models, ways of thinking | "Identity-Based vs Outcome-Based Habits" |
| **Principle** | Rules, laws, universal truths | "The Plateau of Latent Potential" |
| **Technique** | Practical, step-by-step methods | "Habit Stacking implementation" |

Each category has 4 difficulty levels: `basic` → `intermediate` → `advanced` → `expert`. Claude navigates to the right level based on the complexity of your question.

### Every Note is Connected

Notes aren't isolated — they're linked with **Wikilinks** so Claude can follow relationships:

```
Habit Loop (concept/basic)
  ├── links to → 4 Laws of Behavior Change (framework/intermediate)
  ├── links to → Habit Stacking (technique/basic)
  └── links to → Identity-Based Habits (model/intermediate)
        └── links to → The Plateau of Latent Potential (principle/advanced)
```

When Claude reads a note, it can see what's connected and decide if following those connections will help answer your question. **This is what RAG can't do.**

### Anatomy of a Note

Every note generated by Brain.md follows a precise structure. Each section exists for a reason:

```yaml
---
title: "Habit Stacking"                    # Human-readable name
aliases: [habit chain, routine stacking]   # Alternative names for search matching
tags:
  - technique                              # 1. Category
  - intermediate                           # 2. Difficulty level
  - habit-formation                        # 3. General topic
  - behavior-chaining                      # 4. Specific subtopic
  - daily-routines                         # 5. Application domain
author: "James Clear"
source: "Atomic Habits"
level: intermediate
category: technique
---
```

**Why the frontmatter matters:** The 5 tags are not arbitrary. They form a classification system that the indexes use to map user questions to the right note. When someone asks *"how do I build a morning routine?"*, the tags `daily-routines` and `behavior-chaining` help the index point directly here.

```markdown
# Habit Stacking

## Definition / Overview
  What it is — a clear, self-contained explanation.
  An AI reading only this note should fully understand the concept.

## How to Apply / Steps
  Practical application — step-by-step instructions.
  This is what makes the note actionable, not just theoretical.

## Example
  A concrete, real-world illustration from the book.
  Grounds the concept in something tangible.

## Connections
  - Related concept: [[Habit Loop]]
  - Based on principle: [[Neurons That Fire Together Wire Together]]
  - Advanced: [[Implementation Intentions]]

## Tags
  #habit-stacking #behavior-chaining #daily-routines
```

**Why each section matters:**

| Section | Purpose | Why it's critical |
|---------|---------|-------------------|
| **Frontmatter** | Metadata for classification and search | Indexes use this to map questions → notes |
| **Definition** | Self-contained explanation | The note must make sense *without* reading the full book |
| **How to Apply** | Actionable steps | Turns theory into practice — what the user actually needs |
| **Example** | Concrete illustration | Grounds abstract ideas in real situations |
| **Connections** | Wikilinks to related notes | Lets Claude build multi-note answers by following relationships |
| **Tags** | Inline searchable labels | Enables cross-cutting searches across categories and levels |

> **Key insight:** Brain.md doesn't copy-paste text from the book. Each note is a **reformulated, self-contained knowledge unit** — the AI reads the book, understands it, and generates original explanations in a structured format.

---

## The Search Algorithm

This is where Brain.md really shines. Instead of blind vector similarity, Claude follows a **3-level intelligent search**:

### Level 1 → Read the Master Index

Claude reads `reference/index.md` — a compact navigation file with situational search examples. This tells Claude **which category** to look in based on your question type:

```
"What is X?"              → concept/
"How do I do X?"          → technique/
"Give me a system for X"  → framework/
"Why does X happen?"      → principle/ + model/
```

### Level 2 → Read the Category & Level Index

Claude navigates to the right category and reads its index. Each note is listed with a one-line summary — enough to decide if it's relevant without opening it.

### Level 3 → Read Only the Relevant Notes

Claude opens **only the notes it needs** (max 5-10 per search). No wasted tokens on irrelevant content.

If a note has connections to other notes that might help, Claude follows them — but **never more than 2 levels deep**. This prevents infinite rabbit holes while still capturing related knowledge.

```
┌─────────────────────────────────────────────────────────────┐
│  Your question                                              │
│       ↓                                                     │
│  Master Index (reads once)          ~200 tokens             │
│       ↓                                                     │
│  Category Index                     ~150 tokens             │
│       ↓                                                     │
│  Level Index                        ~100 tokens             │
│       ↓                                                     │
│  Relevant note (1 of 3)            ~300 tokens              │
│       ↓                                                     │
│  Connected note (if needed)        ~300 tokens              │
│       ↓                                                     │
│  Answer                                                     │
│                                                             │
│  Total: ~1,050 tokens vs full book in context: ~200,000+    │
└─────────────────────────────────────────────────────────────┘
```

---

## Install

Clone or download this repository into your Claude Code skills directory:

```bash
# Global skill (available in all projects)
git clone https://github.com/anthonyfuar/brain-md.git ~/.claude/skills/brain

# Or project-specific skill
git clone https://github.com/anthonyfuar/brain-md.git .claude/skills/brain
```

That's it. No manual dependency installation needed — the pipeline detects and installs anything missing automatically during execution. See [references/install-guide.md](references/install-guide.md) for details.

### Recommended Model

| Setting | Value |
|---------|-------|
| **Model** | Opus 4.7 |
| **Effort** | High |
| **Provider** | Anthropic |

> **⚠️ Important:** Brain.md has only been tested with Anthropic models. Other providers (OpenAI GPT, Google Gemini, etc.) have **not** been tested and may produce inconsistent results during skill generation.
>
> This applies **only to the pipeline** (generating the skill from a book). The generated book skills are standard Agent Skills and can be used with any compatible model or provider.

---

## Usage

### Step 1: Generate a skill from a book

Type `/brain` in Claude Code:

```
/brain
Convert this book: ~/Documents/books/atomic-habits.pdf
```

Claude handles everything — conversion, analysis, note extraction, connections, indexing, search protocol, and packaging. At the end, you get a self-contained skill folder like:

```
atomic_habits/
├── SKILL.md              ← Claude reads this first
└── reference/
    ├── index.md          ← Master navigation
    ├── concept/          ← Concepts organized by level
    ├── framework/        ← Frameworks and systems
    ├── model/            ← Mental models
    ├── principle/        ← Rules and laws
    └── technique/        ← Practical methods
```

### Step 2: Install the generated skill

The output folder **is the skill**. To use it, just move it into your skills directory:

**For Claude Desktop:**
```bash
# Move the generated folder to Claude Desktop's skills directory
mv atomic_habits/ ~/.claude/skills/book-atomic-habits
```

**For Claude Code:**
```bash
# Global (available in all projects)
mv atomic_habits/ ~/.claude/skills/book-atomic-habits

# Or project-specific
mv atomic_habits/ .claude/skills/book-atomic-habits
```

> **That's it.** No scripts to run, no dependencies to install, no database to configure. The skill is just a folder with Markdown files.

### Step 3: Start asking questions

Once installed, activate the book skill with its trigger:

```
/book-atomic-habits
What are the four laws of behavior change?
```

Claude reads the `SKILL.md`, navigates the indexes, finds the relevant notes, follows connections, and gives you a grounded answer — using only ~1,000 tokens instead of the full book.

> **Naming convention:** every generated skill uses `/book-<book-name>` in kebab-case:
> - `/book-atomic-habits`
> - `/book-thinking-fast-and-slow`
> - `/book-art-of-war`

---

## Supported Formats

| Format | Extensions | Method |
|--------|-----------|--------|
| PDF (with text) | `.pdf` | MarkItDown |
| PDF (scanned) | `.pdf` | OCRmyPDF → MarkItDown |
| Word | `.docx` | MarkItDown |
| EPUB | `.epub` | MarkItDown |
| PowerPoint | `.pptx` | MarkItDown |
| Excel | `.xlsx` | MarkItDown |
| HTML | `.html` | MarkItDown |

---

## Project Structure

```
brainmd/
├── SKILL.md                         ← Entry point for Claude Code (/brain)
├── CLAUDE.md                        ← Project context for Claude
├── README.md                        ← You are here
├── LICENSE                          ← MIT License
├── THIRD_PARTY_NOTICES.md           ← Dependency attribution
│
├── convert_to_markdown.py           ← Conversion orchestrator (Phase 1)
├── scripts/                         ← Python modules (Phase 1 only)
│
├── references/                      ← Phase documentation (loaded on demand)
│   ├── phase-1 through phase-7      ← One doc per pipeline phase
│   ├── install-guide.md             ← Dependency auto-detection & install
│   └── ocr-languages.md            ← OCR language reference
│
└── templates/                       ← Note format references (read-only)
    ├── note/                        ← One template per category
    ├── syntax-reference.md          ← Markdown + Wikilink syntax
    └── connections-reference.md     ← Connection types guide
```

---

## The Pipeline

Brain.md runs a 7-phase pipeline. Phase 1 uses Python; Phases 2-7 are fully AI-driven.

| Phase | Name | What Happens |
|-------|------|-------------|
| 1 | **Convert** | OCR + Markdown conversion + file splitting |
| 2 | **Brain** | Deep reading + book context extraction |
| 3 | **Notes** | Atomic knowledge extraction into categorized notes |
| 4 | **Connections** | 3-pass Wikilink interlinking between notes |
| 5 | **Indexing** | Master, category, and level index creation |
| 6 | **Search** | Intelligent search protocol definition |
| 7 | **Package** | Final `SKILL.md` creation + folder delivery |

Full documentation for each phase is in [references/](references/).

---

## Dependencies & Acknowledgments

Brain.md relies on the following open-source projects for Phase 1 (file conversion):

- **[MarkItDown](https://github.com/microsoft/markitdown)** by Microsoft — Document to Markdown conversion (MIT License)
- **[OCRmyPDF](https://github.com/ocrmypdf/OCRmyPDF)** by James R. Barlow — OCR for scanned PDFs (MPL-2.0 License)
- **[Tesseract OCR](https://github.com/tesseract-ocr/tesseract)** by Google — OCR engine (Apache 2.0 License)

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for full attribution.

---

## Agent Skills Compatibility

Brain.md follows the [Agent Skills](https://github.com/anthropics/skills) open standard:

- **Claude Code** — runs Brain.md itself (`/brain`)
- **Claude Desktop** — runs the generated book skills (`/book-<name>`)
- Any agent supporting the Agent Skills specification

## Disclaimer

### Copyright & Responsible Use

Brain.md is a knowledge extraction tool. **The user is solely responsible** for ensuring they have the legal right to process any book or document with this tool.

- 📗 **Recommended:** Use Brain.md with **public domain** books, books you have authored, or books where you have explicit permission from the copyright holder.
- ⚠️ **Not recommended:** Processing copyrighted books without authorization from the author or publisher.
- 🚫 **Brain.md does not encourage or facilitate piracy.** This tool is not designed for use with unauthorized copies of copyrighted material.

By using Brain.md, you accept full responsibility for the legality of the content you process.

### What Brain.md Actually Generates

Brain.md **does not copy-paste** text from books. The generated knowledge base contains:

- **Reformulated explanations** — the AI reads and understands the book, then creates original explanations in its own words
- **Structured knowledge** — concepts are reorganized by category and difficulty level, not reproduced verbatim
- **Original indexes and connections** — the navigation system, search examples, and Wikilink network are entirely generated content

The output is **new, derivative content** — not a reproduction of the original text. Brain.md transforms a book into organized knowledge, similar to how a student takes notes: the information is absorbed, processed, and expressed in a new format.

---

## Contributing

Contributions are welcome! Whether it's a bug fix, new feature, documentation improvement, or translation — all help is appreciated.

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

---

## License

This project is licensed under the **MIT License** — see [LICENSE](LICENSE) for details.

---

<p align="center">
  <b>If Brain.md helped you, consider giving it a ⭐</b><br>
  It helps others discover the project and motivates continued development.
</p>
