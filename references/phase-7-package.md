# Skill: Package — Final Skill Creation

## Description

This skill is the **final step** of the pipeline. Once `Phase 6 (Search)` has defined the search protocol, this skill handles:

1. **Creating the `SKILL.md` file** at the root of `TMP-brain/` with valid YAML frontmatter per Anthropic's rules.
2. **Integrating the contents of `book_info.md`** into `SKILL.md` and **deleting** `book_info.md`.
3. **Integrating the search protocol** defined in Phase 6 into `SKILL.md`.
4. **Renaming the `TMP-brain/` folder** to the normalized book name.
5. **Informing the user** of the path where the skill was saved and asking if they want to move it.

> **Prerequisite:** Phase 6 (Search) must have been completed successfully. `TMP-brain/` must contain the `reference/` folder with all indexes, notes, and `reference/book_info.md`.

---

## Structure

### Before running this skill:

```
TMP-brain/
└── reference/
    ├── index.md                    ← Master Index
    ├── book_info.md                ← Book data (will be moved)
    ├── concept/
    │   ├── index.md
    │   ├── basic/index.md + notes
    │   ├── intermediate/index.md + notes
    │   ├── advanced/index.md + notes
    │   └── expert/index.md + notes
    ├── framework/
    │   └── [same structure...]
    ├── model/
    │   └── [same structure...]
    ├── principle/
    │   └── [same structure...]
    └── technique/
        └── [same structure...]
```

### After running this skill:

```
[book-name]/                        ← Previously TMP-brain/
├── SKILL.md                        ← Complete skill: book info + search protocol
└── reference/
    ├── index.md
    ├── concept/
    │   ├── index.md
    │   ├── basic/index.md + notes
    │   └── [...]
    ├── framework/
    │   └── [...]
    ├── model/
    │   └── [...]
    ├── principle/
    │   └── [...]
    └── technique/
        └── [...]
```

> **Note:** `book_info.md` no longer **exists** as a separate file. Its content has been integrated into `SKILL.md`.

---

## Execution Process — Step by Step

### Step 1: Create `SKILL.md` with frontmatter

1. **Read** `TMP-brain/reference/book_info.md` completely.
2. **Create** the file `TMP-brain/SKILL.md` with the following content:

> **⚠️ MANDATORY FRONTMATTER:** The `SKILL.md` file MUST start with a valid YAML frontmatter block. Without it, Claude will not recognize the knowledge base as a skill.

```markdown
---
name: book-[book-name-in-kebab-case]
description: "[Concise description of the knowledge base in third person. Must explain what it contains, which book it comes from, and when to use it. Include search keywords.]"
---

# [Book Title] — Knowledge Base

## Usage

Type `/book-[book-name]` in Claude Desktop to activate this knowledge base, then ask your question.

**Example:**
```
/book-atomic-habits
What are the four laws of behavior change?
```

---

## Book Information

[PASTE HERE THE ENTIRE CONTENT OF book_info.md: title, author, publisher, year,
summary, table of contents — EVERYTHING, as-is, without modifying or omitting anything]

---

## About this Knowledge Base

This directory contains a complete knowledge base extracted from the book **[Title]** by **[Author]**.
It is organized into individual notes classified by category and difficulty level,
interconnected with each other and with indexes optimized for efficient navigation.

### Structure

```
reference/
├── index.md           ← Main entry point (START HERE)
├── concept/           ← Theoretical concepts and definitions
├── framework/         ← Structured systems and work frameworks
├── model/             ← Mental models and representations
├── principle/         ← Principles, rules, and laws
└── technique/         ← Practical techniques and methods
```

Each category has subfolders by level: `basic/`, `intermediate/`, `advanced/`, `expert/`.
Each folder with notes has its own `index.md` for navigation.

### How Indexes Work

Indexes are navigation files that help find the right note without reading all of them:

1. **Master Index** (`reference/index.md`): Entry point. Describes available categories and has search examples to know where to go.
2. **Category Index** (`reference/[category]/index.md`): Lists available levels and notes at each level with brief descriptions.
3. **Level Index** (`reference/[category]/[level]/index.md`): Lists ALL notes in that folder with enough detail to choose the right one.

---

## Search Instructions

[PASTE HERE THE COMPLETE SEARCH PROTOCOL DEFINED IN PHASE 6:
including LEVEL 1, LEVEL 2, LEVEL 3, RESPOND, search rules,
visual flow, and "What Must NEVER Happen". Copy EXACTLY as it is
in references/phase-6-search.md, section "Search Protocol".]
```

3. **Delete** the file `TMP-brain/reference/book_info.md`.

---

### Step 2: Verify structure

Verify that `TMP-brain/` has this structure:

```
TMP-brain/
├── SKILL.md            ✅ (new)
└── reference/
    ├── index.md        ✅
    ├── concept/        ✅
    ├── framework/      ✅
    ├── model/          ✅
    ├── principle/      ✅
    └── technique/      ✅
```

> **`book_info.md` must NOT exist.** Its content is already in `SKILL.md`.

---

### Step 3: Rename the folder

1. **Get the book name** from `SKILL.md` content (Title field from the book info).
2. **Normalize the name for the folder:**
   - All lowercase
   - No accents (`é` → `e`, `ñ` → `n`, etc.)
   - Spaces replaced with underscores `_`
   - No special characters (only `a-z`, `0-9`, `_`)
   - Remove optional initial articles ("el", "la", "los", "las", "the", "a", "an")

   **Folder name examples:**
   ```
   "The 7 Habits of Highly Effective People" → 7_habits_of_highly_effective_people
   "Thinking, Fast and Slow"                 → thinking_fast_and_slow
   "The Art of War"                          → art_of_war
   "Atomic Habits"                           → atomic_habits
   ```

3. **Rename** the folder from `TMP-brain/` to `[normalized_name]/`.

---

### Step 4: Inform the user and ask about location

Once the previous steps are completed, show the user the final summary and ask where they want to place the skill:

```
============================================================
  ✅ SKILL FINALIZED
============================================================
  Book: [Book Title]
  Author: [Author]

  Files:
    SKILL.md                     ✅ (complete skill with book info + search)
    reference/index.md           ✅ (Master Index)
    reference/concept/           ✅ ([N] notes)
    reference/framework/         ✅ ([N] notes)
    reference/model/             ✅ ([N] notes)
    reference/principle/         ✅ ([N] notes)
    reference/technique/         ✅ ([N] notes)

  Cleanup:
    book_info.md      🗑️ integrated into SKILL.md and deleted
    TMP-brain/        📁 renamed to [normalized_name]/

  📂 Current skill location:
     [FULL ABSOLUTE PATH of the renamed folder]

============================================================
  🎉 PIPELINE COMPLETE — 7 PHASES EXECUTED
============================================================
  Chain executed:
    1. ✅ Phase 1 (Convert)
    2. ✅ Phase 2 (Brain)
    3. ✅ Phase 3 (Notes)
    4. ✅ Phase 4 (Connections)
    5. ✅ Phase 5 (Indexing)
    6. ✅ Phase 6 (Search)
    7. ✅ Phase 7 (Package)
============================================================
```

**After the summary, ASK the user:**

> 🗂️ The skill is ready at: `[ABSOLUTE PATH]`
>
> Would you like to move it to another location? If so, tell me the destination path.
> If not, the skill stays where it is and you can start using it immediately.

**If the user provides a destination path:**
1. **Move** the complete `[normalized_name]/` folder to the indicated path.
2. **Verify** that the structure remains intact after the move.
3. **Confirm** the new location to the user.

**If the user does NOT want to move it:**
1. Confirm the skill is ready to use at its current location.

---

## Critical Rules

1. **The content of `book_info.md` is integrated COMPLETELY into `SKILL.md`.** Do not omit anything: title, author, publisher, summary, table of contents — everything goes inside `SKILL.md`.

2. **`book_info.md` is DELETED** after moving its content to `SKILL.md`. It must not remain as a separate file.

3. **The folder is renamed to the book name.** `TMP-brain/` ceases to exist. Its new name is the normalized book title.

4. **`SKILL.md` is the skill's entry file.** Any agent that wants to use this knowledge base must read `SKILL.md` first.

5. **The Phase 6 search protocol is copied COMPLETELY** into `SKILL.md`. Do not summarize or omit any section of the protocol.

6. **The normalized name** follows normalization rules: lowercase, no accents, underscores, no special characters.

7. **Always show the absolute path** of the skill to the user and ask if they want to move it.

8. **The YAML frontmatter of `SKILL.md` is MANDATORY** and must comply with Anthropic's official rules:

    | Field | Limit | Rules |
    |-------|-------|-------|
    | `name` | **Maximum 64 characters** | Only lowercase, numbers, and hyphens (`kebab-case`). No accents, no spaces, no underscores. Cannot contain the reserved words "anthropic" or "claude". |
    | `description` | **Maximum 1024 characters** | Written in **third person**. Must explain what the skill does and when to use it. Include keywords that match actual user requests. No XML tags. |

    **Example of generated `name`:**
    ```
    "The 7 Habits of Highly Effective People" → name: book-7-habits-highly-effective-people
    "Thinking, Fast and Slow"                 → name: book-thinking-fast-and-slow
    "The Art of War"                          → name: book-art-of-war
    "Atomic Habits"                           → name: book-atomic-habits
    ```

    **Example of generated `description`:**
    ```yaml
    description: "Complete knowledge base from the book 'Atomic Habits' by James Clear. Contains notes on habit formation, systems vs goals, and behavioral change techniques. Use when asking about habits, productivity, behavior change, or continuous improvement. Activate with /book-atomic-habits."
    ```

---

## File Reference

| File | Location | Purpose |
|------|----------|---------|
| `book_info.md` | `TMP-brain/reference/` | Source of bibliographic data (integrated into `SKILL.md` and deleted) |
| `index.md` (Master) | `TMP-brain/reference/` | Entry point for searches |
| Search protocol | `references/phase-6-search.md` | Protocol integrated into `SKILL.md` |
| Notes + indexes | `TMP-brain/reference/[category]/[level]/` | Complete knowledge base |

---

## Complete Skill Chain

This is the final step of the pipeline:

1. `Phase 1 (Convert)` — Convert file to Markdown
2. `Phase 2 (Brain)` — Generate intelligent book context
3. `Phase 3 (Notes)` — Create individual notes
4. `Phase 4 (Connections)` — Interconnect notes + delete `part_*.md`
5. `Phase 5 (Indexing)` — Create navigation indexes + delete `book_context.md`
6. `Phase 6 (Search)` — Define intelligent search protocol
7. **`Phase 7 (Package)`** — Create final skill + rename folder + deliver to user (this skill)
