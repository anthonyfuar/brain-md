# Phase 4: Connections — Intelligent Note Interconnection

## Description

This phase is the **next step** after running `Phase 3 (Notes)`. Once ALL individual notes have been created and placed in `TMP-brain/reference/`, this phase handles:

1. **Reading** all existing notes systematically.
2. **Identifying** genuinely relevant connections between them.
3. **Editing** each note to fill the `## Related` section with Wikilink links.
4. **Updating** the `connections` field in each connected note's frontmatter.

> **Prerequisite:** Phase 3 (Notes) must have been completed successfully. `TMP-brain/reference/` must contain notes organized by category and level.

> **This phase does NOT create new notes.** It only edits existing notes to add connections between them.

---

## Expected Structure

### Before running this skill:

```
TMP-brain/reference/
├── book_info.md
├── concept/
│   ├── basic/          ← notes already created
│   ├── intermediate/   ← notes already created
│   ├── advanced/       ← notes already created
│   └── expert/         ← notes already created
├── framework/
│   ├── basic/          ← notes already created
│   ├── intermediate/   ← notes already created
│   ├── advanced/       ← notes already created
│   └── expert/         ← notes already created
├── model/
│   ├── basic/          ← notes already created
│   ├── intermediate/   ← notes already created
│   ├── advanced/       ← notes already created
│   └── expert/         ← notes already created
├── principle/
│   ├── basic/          ← notes already created
│   ├── intermediate/   ← notes already created
│   ├── advanced/       ← notes already created
│   └── expert/         ← notes already created
└── technique/
    ├── basic/          ← notes already created
    ├── intermediate/   ← notes already created
    ├── advanced/       ← notes already created
    └── expert/         ← notes already created
```

### After running this skill:

Each note will have its `## Related` section filled with relevant links and its frontmatter `connections` updated. **No files are created or deleted.**

---

## Mandatory Reference File

> **⚠️ CRITICAL:** Before each work sub-phase, you MUST read the connections example file to maintain correct syntax.

| File | Location | Purpose |
|------|----------|---------|
| `connections-reference.md` | `templates/` | Complete Wikilink connection syntax, link types, recommended patterns |

---

## Execution Process — 3 Hierarchical Phases

The process executes in **3 strict phases**, each building on the previous one. **Do not skip phases or change the order.**

Categories are always processed in this order:
1. `concept`
2. `framework`
3. `model`
4. `principle`
5. `technique`

Levels are always processed in this order:
1. `basic`
2. `intermediate`
3. `advanced`
4. `expert`

---

### PHASE 1: INTRA-LEVEL Connections

**Objective:** Connect notes that are within the SAME difficulty level, within the SAME category.

**Why first?** Notes of the same level and category share the highest degree of thematic affinity. These are the most natural and direct connections.

#### Process:

For EACH category (concept → framework → model → principle → technique):
  For EACH level (basic → intermediate → advanced → expert):

1. **Read [templates/connections-reference.md](templates/connections-reference.md)** completely. (Mandatory at the start of each level.)
2. **List** all `.md` files in the folder `TMP-brain/reference/[category]/[level]/`.
3. If the folder is empty or has only 1 note, **move to the next level**.
4. **Read ALL notes** in that folder, from start to finish.
5. **Analyze** relevant connections between them:
   - Is any note a prerequisite for another?
   - Does any note complement, expand, or nuance another?
   - Is any note a particular case of a more general concept in the same folder?
   - Does any note contradict or present an alternative perspective to another?
6. **Edit** each note that has relevant connections:
   - Fill the `## Related` section with the links.
   - Update the `connections` field in the frontmatter.
7. **Move to the next level.**

**Example of a round:**
```
concept/basic/          → read all notes → interconnect among them
concept/intermediate/   → read all notes → interconnect among them
concept/advanced/       → read all notes → interconnect among them
concept/expert/         → read all notes → interconnect among them
framework/basic/        → read all notes → interconnect among them
...and so on
```

---

### PHASE 2: INTER-LEVEL Connections

**Objective:** Connect notes between DIFFERENT difficulty levels, within the SAME category.

**Why second?** After connecting notes of the same level, it's natural to identify difficulty progressions: a basic concept that deepens in an advanced one, or an intermediate technique that is a prerequisite for an expert one.

#### Process:

For EACH category (concept → framework → model → principle → technique):

1. **Read `templates/connections-reference.md`** completely. (Mandatory at the start of each category.)
2. **Read ALL notes** from the 4 levels of that category (basic + intermediate + advanced + expert).
3. **Analyze** inter-level connections:
   - Are there basic-level notes that are the foundation for intermediate or advanced notes?
   - Are there advanced or expert notes that deepen a topic introduced at the basic level?
   - Are there thematic progressions that cross levels?
   - Are there expert-level notes that synthesize ideas from multiple lower levels?
4. **Edit** the notes that have relevant inter-level connections:
   - **ADD** the new links to the `## Related` section (do NOT delete Phase 1 links).
   - **ADD** the new connections to the `connections` frontmatter field.
5. **Move to the next category.**

**Typical inter-level connection patterns:**
```markdown
## Related

%% Intra-level connections (Phase 1) %%
- Related concept: [[another-basic-concept|Another Basic Concept]]

%% Inter-level connections (Phase 2) %%
- Advanced version: [[advanced-concept|Advanced Treatment of This Concept]]
- Prerequisite for: [[intermediate-technique|Technique That Requires This Concept]]
```

---

### PHASE 3: INTER-CATEGORY Connections

**Objective:** Connect notes between DIFFERENT categories (concept ↔ framework ↔ model ↔ principle ↔ technique).

**Why third?** This is the richest and most complex connection type. A principle can underpin a framework, a concept can be visualized by a model, a technique can apply a principle. These connections create the most valuable knowledge network.

#### Process:

1. **Read `templates/connections-reference.md`** completely. (Mandatory at the start of this phase.)
2. **Read ALL notes** from ALL categories and levels. This means reading the entirety of `TMP-brain/reference/`.
3. **Analyze** inter-category connections:
   - **Concept ↔ Framework:** Is any concept the theoretical basis for a framework? Does a framework implement or structure a concept?
   - **Concept ↔ Model:** Does any mental model visualize or simplify a concept? Does a concept explain why a model works?
   - **Concept ↔ Principle:** Is any principle derived from a concept? Does a concept validate or support a principle?
   - **Concept ↔ Technique:** Does any technique apply a concept in practice? Does a concept explain why a technique works?
   - **Framework ↔ Model:** Does a framework contain or use a model as part of its system?
   - **Framework ↔ Principle:** Is a framework grounded in certain principles?
   - **Framework ↔ Technique:** Does a framework include specific techniques for its application?
   - **Model ↔ Principle:** Does a model illustrate or represent a principle?
   - **Model ↔ Technique:** Is a model applied through a technique?
   - **Principle ↔ Technique:** Is a technique the practical application of a principle?
4. **Edit** the notes that have relevant inter-category connections:
   - **ADD** the new links to the `## Related` section (do NOT delete Phase 1 and 2 links).
   - **ADD** the new connections to the `connections` frontmatter field.

**Typical inter-category connection patterns:**
```markdown
## Related

%% Intra-level connections (Phase 1) %%
- Related concept: [[another-basic-concept|Another Basic Concept]]

%% Inter-level connections (Phase 2) %%
- Advanced version: [[advanced-concept|Advanced Treatment]]

%% Inter-category connections (Phase 3) %%
- Underlying principle: [[related-principle|Fundamental Principle]]
- Framework that applies it: [[related-framework|Application Framework]]
- Practical technique: [[practical-technique|How to Implement This Concept]]
- Model that visualizes it: [[mental-model|Visual Model of the Concept]]
```

---

## Format of the `## Related` Section

Each connection in the `## Related` section must follow this format:

```markdown
## Related

- [Relationship type]: [[file-name|Descriptive Title of the Note]]
```

### Valid relationship types

| Relationship type | When to use |
|-------------------|-------------|
| `Base concept` | The linked note is a fundamental concept this note presupposes |
| `Related concept` | Two concepts that complement or inform each other |
| `Advanced version` | The linked note deepens this same topic at a higher level |
| `Basic version` | The linked note is the introductory version of this topic |
| `Underlying principle` | A principle that theoretically supports this note |
| `Applies the principle` | This note applies a principle from the linked note |
| `Framework that structures it` | A framework that organizes the ideas of this note |
| `Part of the framework` | This note describes a component of a broader framework |
| `Model that visualizes it` | A mental model that helps understand this note |
| `Application technique` | A practical technique to implement what's described in this note |
| `Grounded in this concept` | The linked note provides the theoretical foundation |
| `Prerequisite` | A note that must be understood before this one |
| `Complements` | A note that provides a complementary perspective |
| `Contrasts with` | A note that presents an opposite or alternative perspective |
| `Specific case of` | This note is a particular case of a more general topic |
| `Generalization of` | This note generalizes a more specific topic |

> **Note:** You are not limited to these exact types. If a relationship requires a different label that is more descriptive and precise, use it. The important thing is that the label **clearly describes the nature of the relationship**.

---

## Frontmatter Update

When adding connections to a note, also update its frontmatter:

**Before:**
```yaml
---
connections: []
---
```

**After:**
```yaml
---
connections:
  - "[[note-name-1]]"
  - "[[note-name-2]]"
  - "[[note-name-3]]"
---
```

> Only include the file name in the `connections` field, without the relationship type. The relationship type goes only in the `## Related` section.

---

## Example File Re-reading Rule

### Main rule:

> **BEFORE each sub-phase, read [templates/connections-reference.md](templates/connections-reference.md) completely.**

This means:
- Before processing `concept/basic/` → read `connections-reference.md`
- Before processing `concept/intermediate/` → read `connections-reference.md`
- Before processing `concept/advanced/` → read `connections-reference.md`
- Before processing `concept/expert/` → read `connections-reference.md`
- Before processing `framework/basic/` → read `connections-reference.md`
- ... and so on for each level folder in Phase 1.
- Before processing inter-level connections of `concept/` → read `connections-reference.md`
- Before processing inter-level connections of `framework/` → read `connections-reference.md`
- ... and so on for each category in Phase 2.
- Before processing inter-category connections → read `connections-reference.md`

### Reinforcement rule every 10 notes:

> **Every 10 edited notes, reread [templates/connections-reference.md](templates/connections-reference.md).**

Keep an internal counter of edited notes. Upon reaching 10, 20, 30, etc., pause the process and reread the example file before continuing.

**Why?** Wikilink syntax has subtle details (display text format, block references). Periodically rereading the example prevents drift in connection quality.

---

## Relevance Criteria — When to Create a Connection

### ✅ DO create a connection when:

- A note is a **direct prerequisite** of another (B cannot be understood without understanding A)
- A concept **theoretically grounds** a framework, model, principle, or technique
- A technique is the **direct practical application** of a principle or concept
- Two notes cover the **same topic at different depth levels**
- A model **visualizes or simplifies** a concept that is otherwise abstract
- A framework **structures or systematizes** loose concepts and principles
- Two notes present **complementary or contrasting perspectives** on the same phenomenon
- The connection **provides real value** to a reader seeking to understand the topic

### ❌ Do NOT create a connection when:

- The relationship is **vague or tangential** ("both talk about productivity" is not sufficient)
- The connection is **forced** — if you need more than one sentence to justify why they're related, they probably aren't
- The only link is that they **appear in the same book** — that's not a conceptual connection
- The connection is **redundant** — if A is already connected to B, it's not necessary to connect A to B again unless the relationship is genuinely different
- They only share a **keyword or tag** in common without real conceptual relationship
- The linked note **doesn't help** better understand the current note

> **Golden rule:** Before creating a connection, ask yourself: "If someone is reading this note and wants to go deeper, would it be genuinely useful for them to go to the linked note?" If the answer is yes, create the connection. If you hesitate, don't create it.

---

## Connection Bidirectionality

> **⚠️ CRITICAL RULE:** Connections must be **bidirectional** when appropriate.

If note A connects to note B, then note B must also have a connection back to note A (with the inverse relationship type).

**Example:**
```markdown
%% In compound-interest.md %%
## Related
- Underlying principle: [[delayed-gratification|Delayed Gratification]]

%% In delayed-gratification.md %%
## Related
- Applies the principle: [[compound-interest|Compound Interest]]
```

**Exceptions to bidirectionality:**
- If the inverse relationship doesn't add value (e.g., a basic note connects to an advanced one, but the advanced note already has 20 connections and adding one more would be noise).
- If the relationship is unidirectional by nature (e.g., "Prerequisite" — A is a prerequisite of B, but B is not a prerequisite of A).

---

## Detailed Process — Step by Step

### Step 0: Preparation (once only)

1. **Read `templates/connections-reference.md`** completely.
2. **Verify** that `TMP-brain/reference/` exists and has notes.
3. **List** all categories and levels that have notes.
4. **Count** the total notes to process.
5. **Initialize** the edited notes counter to 0.

---

### Step 1: Execute Phase 1 (INTRA-LEVEL)

For each category in order (concept → framework → model → principle → technique):
  For each level in order (basic → intermediate → advanced → expert):

  1. **Read `templates/connections-reference.md`.**
  2. **List** the files in `TMP-brain/reference/[category]/[level]/`.
  3. If there are 0 or 1 notes → skip to the next level.
  4. **Read ALL notes** in that folder.
  5. **Identify** relevant connections between them.
  6. **Edit** each note with connections:
     - Replace `%% Connections pending — will be filled in Phase 4 (Connections) %%` (or prior content) with actual links.
     - Update the frontmatter `connections`.
  7. **Increment** the edited notes counter.
  8. **If the counter reaches a multiple of 10** → reread `connections-reference.md`.

---

### Step 2: Execute Phase 2 (INTER-LEVEL)

For each category in order (concept → framework → model → principle → technique):

  1. **Read `templates/connections-reference.md`.**
  2. **Read ALL notes** from the 4 levels of that category.
  3. **Identify** relevant inter-level connections.
  4. **Edit** each affected note:
     - **ADD** the new links at the end of `## Related` (don't delete Phase 1 links).
     - **ADD** to the frontmatter `connections`.
  5. **Increment** the counter and reread `connections-reference.md` every 10 notes.

---

### Step 3: Execute Phase 3 (INTER-CATEGORY)

1. **Read `templates/connections-reference.md`.**
2. **Read ALL notes** from ALL categories and levels.
3. **Identify** relevant inter-category connections.
4. **Edit** each affected note:
   - **ADD** the new links at the end of `## Related`.
   - **ADD** to the frontmatter `connections`.
5. **Increment** the counter and reread `connections-reference.md` every 10 notes.

---

### Step 4: Part Cleanup

Once all 3 connection phases are complete:

1. **Delete** all `part_*.md` files from `TMP-brain/`.
2. **Do NOT delete** `book_context.md` — it's needed for `Phase 5 (Indexing)`.
3. **Verify** that `TMP-brain/` contains: `book_context.md` and the `reference/` folder.

---

### Step 5: Final Summary

After completing the 3 phases and cleanup, show a complete summary:

```
============================================================
  ✅ CONNECTIONS CREATED SUCCESSFULLY
============================================================
  Book: [Book Title]
  Author: [Author]

  Notes processed: [N] of [N] total

  Connections by phase:
    Phase 1 (intra-level):      [N] connections
    Phase 2 (inter-level):      [N] connections
    Phase 3 (inter-category):   [N] connections
    ─────────────────────────────────
    Total:                      [N] connections

  Connections by category:
    concept/    [N] connections in [N] notes
    framework/  [N] connections in [N] notes
    model/      [N] connections in [N] notes
    principle/  [N] connections in [N] notes
    technique/  [N] connections in [N] notes

  Notes without connections: [N] (list if any)

  Cleanup:
    part_*.md         🗑️ deleted
    book_context.md   ✅ preserved (will be used in Phase 5 (Indexing))

  Location: TMP-brain/reference/
============================================================
```

---

## Critical Rules

1. **NEVER create a connection just for the sake of it.** Each connection must be genuinely relevant and provide real value to the reader. If you hesitate, don't create it.

2. **Read [templates/connections-reference.md](templates/connections-reference.md) BEFORE each sub-phase.** No exceptions. This keeps syntax consistent.

3. **Every 10 edited notes, reread [templates/connections-reference.md](templates/connections-reference.md).** No exceptions. This prevents quality drift.

4. **Do NOT delete previous connections.** Each phase ADDS connections to existing ones. Never rewrite the entire `## Related` section — only append to the end.

5. **Connections are bidirectional.** If A connects to B, B must connect back to A (except for justified exceptions).

6. **Respect the phase order.** Phase 1 → Phase 2 → Phase 3. Do not skip or change the order.

7. **Respect the category and level order.** concept → framework → model → principle → technique. basic → intermediate → advanced → expert.

8. **Use Wikilinks.** Always `[[file-name|Display Text]]`, never Markdown links `[text](url)`.

9. **The relationship type must be descriptive.** Don't use "See also" or "Related". Use labels that describe the NATURE of the relationship (prerequisite, advanced version, underlying principle, etc.).

10. **ALWAYS update the frontmatter `connections`.** Every time you add a link in `## Related`, also add it to the frontmatter. Both must be synchronized.

---

## File Reference

| File | Location | Purpose |
|------|----------|---------|
| `connections-reference.md` | `templates/` | Wikilink connection syntax (read BEFORE each sub-phase and every 10 notes) |
| Created notes | `TMP-brain/reference/[category]/[level]/` | Notes to interconnect |
| `book_info.md` | `TMP-brain/reference/` | Bibliographic reference for the book (can be linked as source) |

---

## Next Step: Indexing

Once all connections are complete and parts are deleted, the next step is to create navigation indexes so an AI agent can find the right content efficiently.

**See Phase 5 (Indexing)** for the complete instructions for the next step, which includes:

1. Creation of Level Index in each level folder.
2. Creation of Category Index in each category folder.
3. Creation of the Master Index in `reference/`.
4. Deletion of `book_context.md`.

**Complete skill chain:**
1. `Phase 1 (Convert)` — Convert file to Markdown
2. `Phase 2 (Brain)` — Generate intelligent book context
3. `Phase 3 (Notes)` — Create individual notes
4. **`Phase 4 (Connections)`** — Interconnect notes (this skill)
5. `Phase 5 (Indexing)` — Create navigation indexes
6. `Phase 6 (Search)` — Define intelligent search protocol
7. `Phase 7 (Package)` — Create final skill + rename folder + deliver to user
