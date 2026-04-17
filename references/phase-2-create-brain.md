# Phase 2: Create Brain — Generate Intelligent Book Context

## Description

This phase is the **next step** after running `Phase 1 (Convert)`. Once the file has been converted to Markdown and split into parts (`part_1.md`, `part_2.md`, ..., `part_N.md`) inside `TMP-brain/`, this phase handles:

1. **Extracting the book info** (bibliographic metadata).
2. **Reading and deeply understanding** each part of the book.
3. **Generating a `book_context.md` file** that works as a compact "brain": an exhaustive, deep summary that captures the book's complete content, teachings, themes, and the author's essence.
4. **Creating the reference structure** (`reference/`) with folders organized by level and category, ready to be populated with content extracted from the book.

> **Prerequisite:** Phase 1 (Convert) must have been completed successfully. `TMP-brain/` must contain the files `part_1.md`, `part_2.md`, etc.

> **This file will be read by artificial intelligence, not by humans.** The generated context must be dense, precise, and optimized for AI comprehension.

---

## Expected Structure

### Before running this skill:

```
TMP-brain/
├── part_1.md
├── part_2.md
├── part_3.md
└── ... (N parts)
```

### After running this skill:

```
TMP-brain/
├── book_context.md
└── reference/
    ├── book_info.md
    ├── concept/
    │   ├── basic/
    │   ├── intermediate/
    │   ├── advanced/
    │   └── expert/
    ├── framework/
    │   ├── basic/
    │   ├── intermediate/
    │   ├── advanced/
    │   └── expert/
    ├── model/
    │   ├── basic/
    │   ├── intermediate/
    │   ├── advanced/
    │   └── expert/
    ├── principle/
    │   ├── basic/
    │   ├── intermediate/
    │   ├── advanced/
    │   └── expert/
    └── technique/
        ├── basic/
        ├── intermediate/
        ├── advanced/
        └── expert/
```

---

## Execution Instructions

### Step 0: Book Info (BEFORE deleting the full .md)

> **⚠️ IMPORTANT:** This step should be executed during `Phase 1 (Convert)`, **right after successful validation and BEFORE deleting the full `.md` file** (i.e., before splitting into parts). It's included here as a reference for what should have been done.
>
> If for some reason the book info was not created during conversion, try to extract it from `part_1.md`, but the data may be less complete.

**What to do:**

1. Read the full `.md` file (the one generated before splitting into parts).
2. Extract all possible bibliographic metadata and create a book info block.
3. Save the book info as the first section of `book_context.md` in `TMP-brain/`.
4. **After** saving the book info, proceed with deleting the full `.md` and splitting into parts (as indicated by `Phase 1 (Convert)`).

**Data to extract for the book info** (include all that are found):

```markdown
# Book Information

- **Title:** [book name]
- **Author(s):** [author name(s)]
- **Publisher:** [publisher name]
- **Publication year:** [year]
- **Edition:** [edition number if applicable]
- **ISBN:** [if found]
- **Original language:** [language]
- **Translator(s):** [if applicable]
- **Number of pages:** [if found]
- **Category/Genre:** [thematic category of the book]
- **Country of origin:** [if found]
- **Collection/Series:** [if part of one]
```

> If any data is not found in the text, omit that line (do not put "Not available" or "Unknown").

---

### Step 1: Deep Reading and Understanding — Part by Part

This is the most important phase of the entire process. **The quality of `book_context.md` depends directly on how well you read and understand each part.**

#### Process for EACH part (`part_1.md`, `part_2.md`, ..., `part_N.md`):

**Step 1.1: Read the entire part.**
- Read the complete part file using `view_file`.
- If the part is very large, read it in blocks of 800 lines until complete.
- **Do NOT summarize while reading.** First read ALL the content of that part.

**Step 1.2: Understand deeply.**
- After reading the entire part, reflect on:
  - What are the **main teachings** the author conveys?
  - What are the **topics and subtopics** covered?
  - What are the **key concepts** the author introduces or explains?
  - What are the **arguments and reasoning** the author uses?
  - Are there **examples, cases, stories, or anecdotes** that illustrate key points?
  - What are the **conclusions or key takeaways** from this section?
  - Are there **methodologies, frameworks, principles, or models** the author proposes?
  - What are the **relevant data, statistics, or references**?
  - How does this part **connect** to previous parts (if any)?

**Step 1.3: Generate the part summary.**
- Create an exhaustive and dense summary of that part.
- The summary must be **complete enough** that someone reading it (an AI) can perfectly understand everything the author said, taught, and expressed in that section.
- **Include specific teachings**, not vague generalizations.
- If the author gives a list of 10 principles, include all 10 principles.
- If the author presents a framework or model, describe it in detail.
- If there are important direct quotes, include them in quotation marks.
- Organize content with headings and bullet points for easy AI reading.

**Step 1.4: Append to `book_context.md`.**
- **Open** the `book_context.md` file that already has the book info.
- **Append** to the end (NEVER edit or modify existing content).
- Use a clear heading to separate each part:

```markdown
---

## Part [N]: [Descriptive title of this part's content]

[Exhaustive summary of the part here]
```

**Step 1.5: Repeat** for the next part.

---

### Step 2: Size Control — 500,000 Character Limit

The `book_context.md` file has a **strict limit of 500,000 characters** (including spaces). This limit applies to the COMPLETE file (book info + all parts).

#### Size management strategy:

**During the process (before adding each new part):**

1. Before adding a new part's summary, check the current size of `book_context.md`.
2. Calculate how many characters you can use for the new part.
3. If remaining space is limited, adjust the summary density:

| Remaining parts | Strategy |
|----------------|----------|
| Many parts left and space shrinking | Compact future sections: fewer examples, more pure key concepts |
| Last 1-2 parts and little space left | Ultra-compact: only essential teachings and conclusions |

**If the 500,000 character limit is reached:**

When the file approaches or reaches the limit, execute an **intelligent compaction** process:

1. Read the complete `book_context.md`.
2. **Do NOT delete** the book info (always keep it intact).
3. **Identify** redundancies between sections:
   - Remove repeated content between parts
   - Merge related topics that appear in multiple parts
   - Remove redundant examples (keep only the most representative)
4. **Compact** sections while maintaining:
   - ✅ All of the author's key teachings
   - ✅ All important concepts and frameworks
   - ✅ Main conclusions from each section
   - ✅ Central arguments
   - ✅ Relevant data and figures
   - ✅ Impactful direct quotes (the most important ones)
   - ❌ Remove redundant explanations
   - ❌ Remove duplicate examples
   - ❌ Condense long context/setting descriptions
   - ❌ Remove non-essential narrative transitions
5. **Rewrite** the complete `book_context.md` file (this is the ONLY time overwriting is allowed).
6. Verify the result still contains **all essential information**.
7. Continue processing remaining parts.

> **Quality criterion:** If an AI read the final `book_context.md`, it should be able to:
> - Explain what the book is about with total precision.
> - List and explain each of the author's teachings.
> - Describe the arguments and reasoning used.
> - Answer detailed questions about any topic in the book.
> - Understand the author's perspective and philosophy.

---

### Step 3: Creating the Reference Structure

Once `book_context.md` is complete with all parts processed, create the reference folder structure.

#### Step 3.1: Create `book_info.md`

1. Create the file `book_info.md` (it will be placed at the root of `reference/`).
2. This file must contain:
   - The **complete book info** (same data as in `book_context.md`).
   - A **brief summary** of the book (2-4 paragraphs max): what it's about, what the author's central thesis is, and what value it provides to the reader.
   - The **book index** (table of contents) if it was possible to extract from the parts. If the book had an index/table of contents, reproduce it here. If there wasn't an explicit one, construct one based on the topics identified during reading.

**Format of the `book_info.md` file:**

```markdown
# [Book Title]

## Book Information

- **Title:** [book name]
- **Author(s):** [name(s)]
- **Publisher:** [publisher]
- **Publication year:** [year]
[... other fields found ...]

## Summary

[Brief summary of 2-4 paragraphs about the book]

## Table of Contents

1. [Chapter/Section 1]
2. [Chapter/Section 2]
3. [Chapter/Section 3]
[...]
```

#### Step 3.2: Create the folder structure

Create the `reference/` folder at the root of `TMP-brain/` and within it the entire category and level structure.

**Categories** (5 category folders):
- `concept/` — Theoretical concepts and definitions
- `framework/` — Work frameworks and structured systems
- `model/` — Mental models, diagrams, and representations
- `principle/` — Principles, rules, and laws from the author
- `technique/` — Practical techniques, exercises, and applicable methods

**Levels** (4 subfolders inside EACH category):
- `basic/` — Basic/introductory level content
- `intermediate/` — Intermediate level content
- `advanced/` — Advanced content
- `expert/` — Expert/mastery level content

**Complete structure to create:**

```
TMP-brain/reference/
├── book_info.md
├── concept/
│   ├── basic/
│   ├── intermediate/
│   ├── advanced/
│   └── expert/
├── framework/
│   ├── basic/
│   ├── intermediate/
│   ├── advanced/
│   └── expert/
├── model/
│   ├── basic/
│   ├── intermediate/
│   ├── advanced/
│   └── expert/
├── principle/
│   ├── basic/
│   ├── intermediate/
│   ├── advanced/
│   └── expert/
└── technique/
    ├── basic/
    ├── intermediate/
    ├── advanced/
    └── expert/
```

#### Step 3.3: Move `book_info.md` to `reference/`

Move the `book_info.md` file to the root of `TMP-brain/reference/`.

---

### Step 4: Final Verification

Once the reference structure is created:

1. **Do NOT delete** the `part_*.md` files — they're needed for `Phase 3 (Notes)`.
2. **Do NOT delete** `book_context.md` — it will be used until `Phase 5 (Indexing)`.
3. Verify that `TMP-brain/` contains: `book_context.md`, `part_*.md`, and the `reference/` folder.
4. Show a final summary:

```
============================================================
  ✅ BRAIN CREATED SUCCESSFULLY
============================================================
  Context:
    File: book_context.md
    Size: [N] characters ([N] KB)
    Limit: [N] / 500,000
    Parts processed: [N] of [N]

  Reference structure:
    reference/book_info.md      ✅
    reference/concept/          ✅ (4 levels)
    reference/framework/        ✅ (4 levels)
    reference/model/            ✅ (4 levels)
    reference/principle/        ✅ (4 levels)
    reference/technique/        ✅ (4 levels)

  Location: TMP-brain/
============================================================
```

---

## Critical Rules

1. **NEVER edit content already written** in `book_context.md` during Step 1 (only append to the end). The ONLY exception is compaction in Step 2.

2. **Read EACH part COMPLETELY** before summarizing. Do not summarize "on-the-fly" while reading. Comprehension comes first.

3. **Do not invent content.** Everything you write in the context must be backed by what you read in the parts. Do not add interpretations the author did not express.

4. **Maintain the author's voice.** If the author uses specific terms, proprietary frameworks, or has a particular style, reflect it in the context.

5. **The 500,000 character limit is STRICT.** Never exceed it. It's better to compact intelligently than to exceed the limit.

6. **This file is for AI consumption.** It doesn't need to be "pretty." It needs to be dense, precise, complete, and well-structured. Use headings, bullets, and lists to organize. Don't use filler phrases or literary transitions.

7. **Parts are processed in strict order:** part_1, part_2, part_3, ..., part_N. Never skip a part or change the order.

8. **If a part has irrelevant content** (legal pages, indexes, extensive bibliographies), mention it briefly but don't waste context space on it.

---

## Example of Resulting `book_context.md`

```markdown
# Book Information

- **Title:** The 7 Habits of Highly Effective People
- **Author(s):** Stephen R. Covey
- **Publisher:** Free Press
- **Publication year:** 1989
- **Edition:** 25th Anniversary Edition
- **ISBN:** 978-1-4516-3961-0
- **Original language:** English
- **Category/Genre:** Personal Development / Leadership

---

## Part 1: Paradigms and Principles — The Foundations of Character

### Main teaching: The Character Ethic vs. The Personality Ethic

Covey argues that in the last 50 years, success literature has migrated from the **Character Ethic** (integrity, humility, fidelity, temperance, courage, justice, patience, simplicity, modesty) to the **Personality Ethic** (public image, attitudes, behaviors, skills, techniques).

His central thesis: the problems we experience are not solved with superficial techniques, but with a deep paradigm shift...

### Key concept: Paradigms

A paradigm is "the way we see the world." Not in visual terms, but in terms of perceiving, understanding, and interpreting...

[continues with density and depth]

---

## Part 2: Private Victory — The First Three Habits

### Habit 1: Be Proactive

**Principle:** Between stimulus and response, human beings have the freedom to choose...

[etc.]
```

---

## Next Step: Create Notes

Once this skill is complete, the next step is to extract high-value individual notes from each part of the book.

**See Phase 3 (Notes)** for the complete instructions for the next step, which includes:

1. Iterative reading of `book_context.md` + each part.
2. Identification of concepts, frameworks, models, principles, and techniques.
3. Creation of notes in Markdown format with Wikilinks, with 5 mandatory sections.
4. Classification and placement in `reference/[category]/[level]/`.

**Complete skill chain:**
1. `Phase 1 (Convert)` — Convert file to Markdown
2. **`Phase 2 (Brain)`** — Generate intelligent book context (this skill)
3. `Phase 3 (Notes)` — Create individual notes
4. `Phase 4 (Connections)` — Interconnect notes + delete `part_*.md`
5. `Phase 5 (Indexing)` — Create navigation indexes + delete `book_context.md`
6. `Phase 6 (Search)` — Define intelligent search protocol
7. `Phase 7 (Package)` — Create final skill + rename folder + deliver to user

> **Important:** Do NOT delete the parts (`part_*.md`) or `book_context.md`. Parts are deleted in `Phase 4 (Connections)` and book context is deleted in `Phase 5 (Indexing)`.
