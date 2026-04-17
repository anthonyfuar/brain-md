# Phase 3: Create Notes — Knowledge Extraction from the Book

## Description

This phase is the **next step** after running `Phase 2 (Brain)`. Once `book_context.md` exists and the parts (`part_1.md`, `part_2.md`, ...) are still in `TMP-brain/`, this phase handles:

1. **Deeply analyzing** the book context and each part.
2. **Identifying** all high-value topics: concepts, frameworks, models, principles, and techniques.
3. **Creating individual notes** in Markdown format with Wikilinks for each identified topic.
4. **Classifying** each note by category and difficulty level.
5. **Placing** each note in the correct folder within `reference/`.

> **Prerequisite:** Phase 2 (Brain) must have been completed successfully. `TMP-brain/` must contain `book_context.md`, the `reference/` folder with its structure, and the `part_*.md` files.

> **Mandatory reference files:** Before creating any note, you must read and understand the reference files in `templates/`:
> - `templates/syntax-reference.md` — Complete Markdown + Wikilinks syntax
> - `templates/note/` — Examples for each note type

---

## Note Structure

Each note must follow this exact structure. **Do not omit any section.**

### File Name

> **CRITICAL RULE:** The file name **MUST NEVER** contain the book title or author name.

- The name must be **short, descriptive, and clear**.
- It must refer to the **topic or concept** the note explains.
- Use lowercase with hyphens as separators.
- No special characters, no accents.

**Correct examples:**
```
compound-interest.md
eisenhower-matrix.md
circle-of-competence.md
pareto-principle.md
pomodoro-technique.md
deep-work.md
first-principles-thinking.md
```

**INCORRECT examples:**
```
❌ 7-habits-habit-1.md               (contains book reference)
❌ covey-proactivity.md              (contains author name)
❌ chapter-3-principle-5.md          (references book structure)
❌ important-note.md                 (doesn't describe the topic)
```

### Properties (Frontmatter)

All notes MUST have this properties block at the beginning:

```yaml
---
title: "Full Descriptive Title of the Topic"
aliases: [alias-1, alias-2, alternative name]
tags:
  - [tag-1: category → concept/framework/model/principle/technique]
  - [tag-2: level → basic/intermediate/advanced/expert]
  - [tag-3: general-topic → broad thematic area of the content]
  - [tag-4: specific-subtopic → particular aspect the note covers]
  - [tag-5: application-domain → context or field where it applies]
type: [concept | framework | model | principle | technique]
level: [basic | intermediate | advanced | expert]
book: "Book Title"
author: "Author Name"
chapter: "Chapter or section where it appears (if applicable)"
page: "Page number or range (if applicable)"
source_part: "part_N.md"
created: YYYY-MM-DD
status: draft
connections: []
---
```

> **⚠️ 5 MANDATORY TAGS RULE:** Each note MUST have exactly **5 tags**. No more, no less. The 5 tags follow this scheme:

| # | Name | Description | Example (Compound Interest note) |
|---|------|-------------|----------------------------------|
| 1 | **Category** | Note type: `concept`, `framework`, `model`, `principle`, `technique` | `concept` |
| 2 | **Level** | Difficulty: `basic`, `intermediate`, `advanced`, `expert` | `basic` |
| 3 | **General topic** | Broad thematic area the content belongs to | `finance` |
| 4 | **Specific subtopic** | Particular aspect or vertical the note covers | `compound-interest` |
| 5 | **Application domain** | Context, field, or practical area where this knowledge applies | `long-term-investing` |

**Complete tags example:**
```yaml
tags:
  - concept
  - basic
  - finance
  - compound-interest
  - long-term-investing
```

**Another example (Pomodoro Technique):**
```yaml
tags:
  - technique
  - basic
  - productivity
  - time-management
  - focus-and-concentration
```

**Tag rules:**
- Always in **lowercase**, no accents, separated by hyphens.
- The **general topic** tag should be broad (e.g., `productivity`, `leadership`, `finance`, `psychology`, `negotiation`).
- The **specific subtopic** tag should directly name the note's topic (e.g., `compound-interest`, `eisenhower-matrix`).
- The **application domain** tag should indicate WHERE or HOW it's used (e.g., `decision-making`, `team-management`, `daily-habits`).

**Mandatory fields:** `title`, `tags` (exactly 5), `type`, `level`, `book`, `author`, `source_part`, `created`, `status`
**Optional fields (include if the info exists):** `aliases`, `chapter`, `page`, `connections`

### Note Body — Mandatory Sections

Each note MUST have exactly these 5 sections, in this order:

---

#### Section 1: `## What It Is`

Clear and precise definition of the concept, framework, model, principle, or technique.

**Rules:**
- Written in direct format, no beating around the bush.
- 1-3 paragraphs maximum.
- If the author has a direct quote definition, include it as a blockquote: `> "author's quote"`.
- If it's a technical concept, include the formal definition.

**Example:**
```markdown
## What It Is

Compound interest is the **interest calculated on both the initial principal and the accumulated interest** from previous periods. Unlike simple interest (calculated only on the principal), compound interest grows exponentially over time.

> "Compound interest is the eighth wonder of the world." — Attributed to Albert Einstein
```

---

#### Section 2: `## Why It Matters`

This is the **most important** section of the note. Here you explain the relevance, impact, and implications of the topic.

**Rules:**
- **Don't be brief.** This section deserves depth.
- Explain the real impact: what changes in the life, business, or mindset of someone who understands this?
- Include the author's reasons for why this topic is relevant.
- If there are data or statistics supporting its importance, include them.
- If the author argues consequences of ignoring this, mention it.
- You can use callouts to highlight key points.
- 3-6 paragraphs is a good range.

**Example:**
```markdown
## Why It Matters

Compound interest is not just a financial concept — it's a **universal principle of exponential growth** that applies to knowledge, relationships, health, and skills.

In finance, the difference between understanding and not understanding compound interest is literally the difference between wealth and financial mediocrity. A person who invests $500 per month from age 25 accumulates significantly more than someone who invests $1,000 per month from age 35, simply because of the effect of time on compound growth.

> [!important] The most powerful variable
> In the compound interest formula, **time** is the exponent. This means time has an exponentially greater impact than the amount invested. Starting early beats starting with more.

The author emphasizes that this principle extends beyond money:
- **Compound knowledge:** Everything you learn multiplies with what you already know.
- **Compound habits:** 1% daily improvements generate 37x growth in a year.
- **Compound relationships:** Accumulated trust generates opportunities that superficial networking will never produce.

Ignoring compound interest means **underestimating the long term** and overestimating the short term — one of the most costly cognitive biases that exist.
```

---

#### Section 3: `## How to Apply`

Practical, actionable instructions on how to implement this knowledge.

**Rules:**
- Concrete steps, numbered or bulleted.
- If the author gives a method or process, follow their structure.
- If it's an abstract principle or concept, provide guides on how to apply it in real life.
- Include specific contexts: in what situations should this be used?
- If there are tools, metrics, or resources that help apply it, mention them.

**Example:**
```markdown
## How to Apply

1. **Start as early as possible.** Time is the most powerful multiplier. Even small amounts generate enormous results if you start early.

2. **Always reinvest.** Compounding only works if returns are reinvested, not spent. This applies to both money and knowledge.

3. **Be consistent.** Frequency matters more than individual amount. Investing $200 every month for 20 years outperforms investing $50,000 all at once.

4. **Minimize interruptions.** Every time you withdraw capital (or drop a habit), you reset part of the compound effect. Consistency is key.

5. **Seek sustainable high returns.** A 2% difference in annual return rate, compounded over 30 years, can mean hundreds of thousands in difference.

> [!tip] Rule of 72
> Divide 72 by the annual return rate to estimate how many years it takes to double your investment. At 8% = 9 years to double.
```

---

#### Section 4: `## Example`

A concrete example that illustrates the concept in action.

**Rules:**
- Can be an example from the book or your own that is representative.
- If the author gives a case study, story, or anecdote, use it.
- Include numbers, data, or specific scenarios when possible.
- Can use callouts, tables, or formulas if they help clarity.

**Example:**
```markdown
## Example

> [!example] Warren Buffett and the snowball
> Warren Buffett bought his first stock at age 11. By 30, he had $1 million. By 56, he had $1.4 billion. By 90, he had over $100 billion.
>
> The remarkable thing: **99% of his wealth was obtained after age 50.** This is compound interest in action. It wasn't that Buffett became a better investor at 50 — it's that his returns had been compounding for decades.
>
> If Buffett had started investing at 30 instead of 11, with the same historical returns, his total wealth would be approximately 75% less.
```

---

#### Section 5: `## Related`

Connections to other notes. **Leave empty during initial creation.** It will be filled in `Phase 4 (Connections)` after all notes exist.

```markdown
## Related

%% Connections pending — will be filled in Phase 4 (Connections) %%
```

> **⚠️ Do NOT fill this section manually.** Note interconnection has its own dedicated skill (`Phase 4 (Connections)`) that follows a hierarchical process to create quality connections.

---

## Recommended Optional Sections

In addition to the 5 mandatory sections, the following sections **are recommended** when the content justifies them. Add them between `## Example` and `## Related`.

### `## Common Mistakes`

Frequent misunderstandings or traps about the topic.

```markdown
## Common Mistakes

> [!warning] Don't confuse with...
> - **Mistake 1:** Believing compound interest only applies to money (it applies to habits, knowledge, relationships).
> - **Mistake 2:** Thinking the initial amount matters more than time (time is exponentially more powerful).
> - **Mistake 3:** Ignoring the reverse effect: debt compounds too.
```

### `## Key Quote`

The most representative phrase from the author about this topic.

```markdown
## Key Quote

> "The first rule of compounding: never interrupt it unnecessarily." — Charlie Munger
```

### `## Diagram`

Visual representation using Mermaid if it helps understanding.

```markdown
## Diagram

​```mermaid
graph LR
    A[Initial Capital] --> B[Year 1 Return]
    B --> C[Capital + Return]
    C --> D[Year 2 Return]
    D --> E[Capital + Compound Return]
    E --> F[...]
    F --> G[Exponential Growth]
​```
```

### `## Formula`

If the topic has a central mathematical formula.

```markdown
## Formula

$$
A = P \left(1 + \frac{r}{n}\right)^{nt}
$$
```

---

## Creation Process — Step by Step

### GOLDEN RULE: ALWAYS read before creating.

The process follows a strict cycle for each part of the book. **Do not skip steps.**

---

### Step 0: Preparation (only once, at the beginning)

1. **Read completely** `templates/syntax-reference.md` — understand all Markdown + Wikilinks syntax.
2. Read each example in `templates/note/`:
   - `concept-template.md`
   - `framework-template.md`
   - `model-template.md`
   - `principle-template.md`
   - `technique-template.md`

---

### Step 1: Read `book_context.md` (before EACH part)

> **⚠️ THIS IS DONE BEFORE EACH PART, NOT JUST AT THE BEGINNING.**

1. **Read `TMP-brain/book_context.md`** completely, from start to finish.
2. Analyze: what are the book's central topics? What is the author's thesis? What teachings have you already extracted from previous parts?
3. Keep this context active while processing the part.

**Why reread each time?** Because as you process new parts, your understanding of the book evolves. Rereading the context ensures that:
- You don't repeat notes on already-covered topics.
- You connect new ideas with previous ones.
- You maintain coherence in level and classification.

---

### Step 2: Read the current part

1. **Read `TMP-brain/part_N.md`** completely, from start to finish.
2. If it's very large, read it in blocks of 800 lines, but **do NOT start creating notes** until you've read EVERYTHING.
3. Analyze:
   - What new topics does this part introduce?
   - What concepts, frameworks, models, principles, or techniques does the author teach?
   - Which ones have enough substance for an independent note?

---

### Step 3: Identify notes to create

Before writing any note, make an **inventory** of all topics you'll extract from this part.

For each identified topic, determine:

| Field | Question |
|-------|----------|
| **Title** | What is this topic called? (without book/author name) |
| **Category** | Is it a concept, framework, model, principle, or technique? |
| **Level** | Is it basic, intermediate, advanced, or expert? |
| **Substance** | Is there enough content for the 5 mandatory sections? |

**Criteria for deciding the category:**

| Category | What is it? | Guiding question |
|----------|------------|------------------|
| `concept` | An idea, definition, or theoretical concept | Does this explain *what* something is? |
| `framework` | A structured system or complete methodology | Does this provide a *complete system* for doing something? |
| `model` | A mental representation or simplification of reality | Does this provide a *model* for understanding something? |
| `principle` | A rule, law, or fundamental truth | Does this establish a *universal rule*? |
| `technique` | A practical method, exercise, or applicable process | Does this tell *how to do* something step by step? |

**Criteria for deciding the level:**

| Level | Criteria |
|-------|----------|
| `basic` | Fundamental concepts anyone can understand without prior knowledge |
| `intermediate` | Requires understanding of basic concepts, has more depth and nuance |
| `advanced` | Content that requires prior experience, integrates multiple ideas, greater complexity |
| `expert` | Mastery-level insight, original synthesis by the author, non-obvious applications |

---

### Step 4: Create each note

For EACH note identified in Step 3:

1. **Reread** `templates/syntax-reference.md` (the first time for each part; after that only if you need a reminder).
2. **Read the example** corresponding to the note type in `templates/note/`:
   - If it's a concept → read `concept-template.md`
   - If it's a framework → read `framework-template.md`
   - If it's a model → read `model-template.md`
   - If it's a principle → read `principle-template.md`
   - If it's a technique → read `technique-template.md`
3. **Create the note** with the 5 mandatory sections + optional sections if applicable.
4. **Place the note** in its corresponding folder:
   ```
   TMP-brain/reference/[category]/[level]/[note-name].md
   ```
   
   Example:
   ```
   TMP-brain/reference/concept/basic/compound-interest.md
   TMP-brain/reference/framework/intermediate/eisenhower-matrix.md
   TMP-brain/reference/principle/basic/pareto-principle.md
   TMP-brain/reference/technique/basic/pomodoro-technique.md
   TMP-brain/reference/model/advanced/circle-of-competence.md
   ```

---

### Step 5: Repeat for the next part

Once a part is finished:

1. Go back to **Step 1** → Read `book_context.md` completely again.
2. **Step 2** → Read the next part `part_N+1.md` completely.
3. **Step 3** → Identify new notes (without repeating already-covered topics).
4. **Step 4** → Create the notes.
5. Repeat until all parts are done.

---

### Step 6: Final summary

When all parts are finished, show a summary:

```
============================================================
  ✅ NOTES CREATED SUCCESSFULLY
============================================================
  Book: [Book Title]
  Author: [Author]
  Parts processed: [N] of [N]

  Notes by category:
    concept/    [N] notes
    framework/  [N] notes
    model/      [N] notes
    principle/  [N] notes
    technique/  [N] notes
    ─────────────────────
    Total:      [N] notes

  Notes by level:
    basic/         [N]
    intermediate/  [N]
    advanced/      [N]
    expert/        [N]

  Location: TMP-brain/reference/
============================================================
```

---

## Critical Rules

1. **The file name NEVER contains the book title or author name.** Only the topic name.

2. **Always read `book_context.md` BEFORE each part.** No exceptions. This maintains complete context.

3. **Read the part COMPLETELY before creating notes.** Do not generate notes "on-the-fly" while reading.

4. **Do not create junk notes.** Each note must have relevant, substantial, high-value content. If a topic doesn't warrant the 5 mandatory sections, it doesn't deserve an individual note — mention that topic within a broader note.

5. **Do not invent content.** Everything must be backed by what the author wrote. You can rephrase and organize, but do not add information that's not in the book.

6. **The "Related" section is left empty.** It will be filled in `Phase 4 (Connections)` when all notes exist. Do NOT try to create connections during note creation.

7. **Read the corresponding reference example** for the note type before creating each note (at least the first of each type per part).

8. **Do not repeat notes.** If a topic was already covered in a previous part, do not create a duplicate note. If the new part adds depth, update the existing note by appending to the end (never rewrite the entire note).

9. **Use Markdown with Wikilinks format correctly.** Callouts, headings, YAML properties, tags — everything must follow the syntax documented in `templates/syntax-reference.md`.

10. **Classify honestly.** If you're unsure about the level, prefer a lower level. It's better to have a note classified as "basic" that turns out to be intermediate, than the reverse.

11. **Exactly 5 tags per note.** Each note MUST have 5 tags: category, level, general topic, specific subtopic, and application domain. No more, no less. Tags are fundamental for indexing and search — without them the system loses navigation capability.

---

## File Reference

| File | Location | Purpose |
|------|----------|---------|
| `book_context.md` | `TMP-brain/` | Complete book context (reread before each part) |
| `part_N.md` | `TMP-brain/` | Book parts to process |
| `syntax-reference.md` | `templates/` | Complete Markdown + Wikilinks syntax |
| `concept-template.md` | `templates/note/` | Example of concept-type note |
| `framework-template.md` | `templates/note/` | Example of framework-type note |
| `model-template.md` | `templates/note/` | Example of model-type note |
| `principle-template.md` | `templates/note/` | Example of principle-type note |
| `technique-template.md` | `templates/note/` | Example of technique-type note |
| `book_info.md` | `TMP-brain/reference/` | Bibliographic data for the book |

---

## Next Step: Create Connections

Once all notes are created, the next step is to interconnect them to create a rich and navigable knowledge graph.

**See Phase 4 (Connections)** for the complete instructions for the next step, which includes:

1. Intra-level connections (within each difficulty folder).
2. Inter-level connections (between levels of the same category).
3. Inter-category connections (between concept, framework, model, principle, and technique).
4. Deletion of `part_*.md` (no longer needed after connections).

**Complete skill chain:**
1. `Phase 1 (Convert)` — Convert file to Markdown
2. `Phase 2 (Brain)` — Generate intelligent book context
3. **`Phase 3 (Notes)`** — Create individual notes (this skill)
4. `Phase 4 (Connections)` — Interconnect notes + delete `part_*.md`
5. `Phase 5 (Indexing)` — Create navigation indexes + delete `book_context.md`
6. `Phase 6 (Search)` — Define intelligent search protocol
7. `Phase 7 (Package)` — Create final skill + rename folder + deliver to user

> **Important:** Do NOT delete notes, parts, or `book_context.md`. Parts are deleted in `Phase 4 (Connections)` and book context is deleted in `Phase 5 (Indexing)`.
