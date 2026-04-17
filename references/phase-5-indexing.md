# Phase 5: Indexing — Creating Navigation Indexes for AI

## Description

This phase is the **second-to-last step** after running `Phase 4 (Connections)`. Once all notes have been created and interconnected, this phase handles:

1. **Creating `index.md` files** in each folder of the `reference/` structure.
2. **Generating optimized indexes** so an AI agent can efficiently navigate to the right content.
3. **Including human search examples** so the agent can map colloquial questions to specific notes.
4. **Deleting `book_context.md`** when done (no longer needed).

> **Prerequisite:** Phase 4 (Connections) must have been completed successfully. `TMP-brain/reference/` must contain the interconnected notes. The file `TMP-brain/book_context.md` must exist.

> **Core purpose:** These indexes exist to **save tokens**. An AI agent should not have to read all notes to find what it's looking for — with indexes it can navigate directly to the right note.

---

## Index Structure to Create

```
TMP-brain/reference/
├── index.md                          ← MASTER INDEX
├── book_info.md
├── concept/
│   ├── index.md                      ← CATEGORY INDEX
│   ├── basic/
│   │   ├── index.md                  ← LEVEL INDEX
│   │   └── [notes...]
│   ├── intermediate/
│   │   ├── index.md
│   │   └── [notes...]
│   ├── advanced/
│   │   ├── index.md
│   │   └── [notes...]
│   └── expert/
│       ├── index.md
│       └── [notes...]
├── framework/
│   ├── index.md
│   ├── basic/index.md
│   ├── intermediate/index.md
│   ├── advanced/index.md
│   └── expert/index.md
├── model/
│   ├── index.md
│   └── [same structure...]
├── principle/
│   ├── index.md
│   └── [same structure...]
└── technique/
    ├── index.md
    └── [same structure...]
```

> **⚠️ Empty folders:** If a level folder has NO notes (e.g., `model/expert/` is empty), **do NOT create its `index.md`**. Only create indexes where there is actual content.

---

## The 3 Types of Index

### Type 1: MASTER INDEX (`reference/index.md`)

**Purpose:** Main entry point. An AI agent reads ONLY this file first to know where to navigate.

**Data source:** `TMP-brain/book_context.md` + reading the existing notes.

**Mandatory content:**

```markdown
# Index — [Book Title]

## About this Knowledge Base

[2-3 compressed paragraphs describing: what the book is about, what the author's
central thesis is, what type of knowledge this knowledge base contains, and who it's useful for.]

## Available categories

### Concepts (`concept/`)
[1-2 lines: what type of content is here]
Topics: [brief list of all concepts, separated by commas]

### Frameworks (`framework/`)
[1-2 lines: what type of content is here]
Topics: [brief list of all frameworks, separated by commas]

### Models (`model/`)
[1-2 lines: what type of content is here]
Topics: [brief list of all models, separated by commas]

### Principles (`principle/`)
[1-2 lines: what type of content is here]
Topics: [brief list of all principles, separated by commas]

### Techniques (`technique/`)
[1-2 lines: what type of content is here]
Topics: [brief list of all techniques, separated by commas]

## Search guide

### If asked about a specific concept or definition
→ Start at `concept/` → read its `index.md`

### If asked about a system, methodology, or complete process
→ Start at `framework/` → read its `index.md`

### If asked about a mental model or way of thinking
→ Start at `model/` → read its `index.md`

### If asked about a rule, law, or fundamental truth
→ Start at `principle/` → read its `index.md`

### If asked how to do something step by step
→ Start at `technique/` → read its `index.md`

## Contextual Analysis of User Situations

Before searching the indexes, the AI agent MUST analyze the user's situation following this process:

1. **Identify the TYPE of interaction:** Is the user asking for advice? An analysis? A lesson? A comparison? A solution?
2. **Analyze the problem context:** What topics does it touch? What knowledge areas does it involve?
3. **Map to categories:** Which knowledge base categories are relevant? (can be more than one)
4. **Identify possible solutions:** What type of response is needed? Conceptual? Methodological? Practical?
5. **Trace navigation routes:** Go to the relevant indexes, read the applicable notes, and combine the knowledge.

> [!important] Not just questions — ALL possible situations
> A human doesn't always ask direct questions. They may describe a problem, request an analysis, ask for a comparison, request a top list, ask you to evaluate something, request lessons, etc. Examples must cover ALL these variants.

## Situation and search examples

> **⚠️ MINIMUM 20-30 examples.** Must cover ALL possible interaction types, not just direct questions. Each example must be specific to the book's actual content.

| User situation | Interaction type | Agent analysis | Probable category(ies) | Suggested route(s) |
|----------------|-----------------|----------------|----------------------|-------------------|
| **DIRECT QUESTIONS** | | | | |
| "What is [concept X]?" | Definition | Search for pure definition | concept | concept/index.md |
| "How does [framework Y] work?" | Explanation | Break down methodology | framework | framework/index.md |
| "What does [author] say about [topic]?" | Reference | Search by topic and source | concept/principle | concept/index.md, principle/index.md |
| "What's the difference between [A] and [B]?" | Comparison | Search both topics and contrast | concept/model | concept/index.md, model/index.md |
| **ASKING FOR ADVICE** | | | | |
| "I have this problem in my company, what do you recommend?" | Situational advice | Analyze problem → identify themes → search applicable frameworks and techniques → offer combined solution | framework + technique | framework/index.md, technique/index.md |
| "I feel stuck in my career, what can I do?" | Personal advice | Identify area (growth, productivity) → search mental models and principles | model + principle | model/index.md, principle/index.md |
| "What should I do first if I want to improve at [topic]?" | Prioritization advice | Search basic techniques and prioritization principles | technique + principle | technique/index.md, principle/index.md |
| "I'm a beginner at [topic], where do I start?" | Introductory advice | Search basic-level notes in relevant category | concept/technique (basic) | [category]/basic/index.md |
| **ANALYSIS AND EVALUATION** | | | | |
| "Analyze this situation: [case description]" | Case analysis | Decompose case → identify themes → search applicable analysis frameworks and mental models | framework + model | framework/index.md, model/index.md |
| "Evaluate if this strategy is good: [strategy]" | Critical evaluation | Identify evaluation criteria → search relevant principles and models | principle + model | principle/index.md, model/index.md |
| "What's failing in my approach to [topic]?" | Diagnosis | Analyze approach → compare with frameworks and principles → identify gaps | framework + principle | framework/index.md, principle/index.md |
| "I have these data/results, what do they mean?" | Interpretation | Search models and concepts that explain observed patterns | model + concept | model/index.md, concept/index.md |
| **PROBLEM SOLVING** | | | | |
| "My team isn't performing, what do I do?" | Problem resolution | Diagnose → search leadership frameworks + management techniques | framework + technique | framework/index.md, technique/index.md |
| "I can't stay consistent with [habit], how do I fix it?" | Personal problem resolution | Search habit formation techniques + consistency principles | technique + principle | technique/index.md, principle/index.md |
| "My business isn't growing, what can I change?" | Strategic resolution | Analyze possible causes → search strategic frameworks + growth models | framework + model | framework/index.md, model/index.md |
| "I need to make a tough decision about [topic]" | Decision making | Search decision-making models + applicable principles | model + principle | model/index.md, principle/index.md |
| **REQUESTING LESSONS** | | | | |
| "Teach me about [topic] in a simple way" | Basic teaching | Go directly to basic-level notes | concept (basic) | concept/basic/index.md |
| "I want to deeply understand [advanced topic]" | Deep teaching | Search advanced/expert level notes | concept/model (advanced) | concept/advanced/index.md, model/advanced/index.md |
| "Explain step by step how to do [process]" | Practical teaching | Search techniques with step-by-step instructions | technique | technique/index.md |
| "I want to learn everything about [broad topic]" | Complete learning | Traverse multiple categories and levels related to the topic | all categories | index.md (master) → filter by topic |
| **TOPS, RANKINGS, AND RECOMMENDATIONS** | | | | |
| "Give me the 3 most effective methods for [result]" | Top/Ranking | Search techniques and frameworks ordered by impact | technique + framework | technique/index.md, framework/index.md |
| "What's the most important principle for [goal]?" | Prioritized recommendation | Search principles and evaluate which has the greatest impact | principle | principle/index.md |
| "Recommend something to improve at [skill]" | Open recommendation | Analyze the skill → search applicable techniques and concepts | technique + concept | technique/index.md, concept/index.md |
| "What's the most important thing I should know about [topic]?" | Knowledge prioritization | Search fundamental principles + key concepts | principle + concept | principle/index.md, concept/index.md |
| **COMPARISONS AND RELATIONSHIPS** | | | | |
| "How are [A] and [B] similar?" | Similarity comparison | Read both notes → extract common points | depends on topic | Search both topics in indexes |
| "What's the relationship between [topic A] and [topic B]?" | Relationship analysis | Check both notes' connections | depends on topic | Read both notes + their connections |
| "How do [framework X] and [technique Y] complement each other?" | Integrative synthesis | Read both notes → create practical synthesis | framework + technique | framework/index.md, technique/index.md |
| **APPLYING TO SPECIFIC SITUATIONS** | | | | |
| "I'm starting a business, what do I need to know?" | Situational application | Search business frameworks + entrepreneurship principles + basic techniques | framework + principle + technique | Multiple indexes |
| "I have a difficult meeting tomorrow, how do I prepare?" | Urgent application | Search communication/negotiation techniques + influence models | technique + model | technique/index.md, model/index.md |
| "I want to implement [concept] in my life, give me a plan" | Implementation plan | Combine theoretical concept + practical technique | concept + technique | concept/index.md, technique/index.md |
| **SUMMARY AND SYNTHESIS** | | | | |
| "Summarize the main ideas of the book for me" | Global summary | Read master index + category indexes | all | index.md (master) |
| "Give me the 5 key lessons from the book" | Synthesis | Identify highest-impact principles and concepts | principle + concept | principle/index.md, concept/index.md |
[The above examples are templates. **REPLACE THEM with real, specific situations from the book**, using the topics and notes that actually exist.]
```

**Rules for the Master Index:**
- **Compressed:** Don't repeat information already in the notes. Routing only.
- **MINIMUM 20-30 situations:** Cover ALL interaction types: direct questions, advice, analysis, evaluations, problem solving, lessons, tops/rankings, comparisons, situational application, and synthesis.
- **Not just questions:** Include complete situations where the user describes problems, requests analysis, asks for recommendations, or seeks guidance.
- **Multi-route:** Many situations require navigating to MULTIPLE categories. Indicate all relevant routes.
- **Book-specific:** Examples must be relevant to the book's actual content, not generic. The templates above are GUIDES; replace them with real situations.
- **Agent analysis:** Each example must show how the agent decomposes the situation to arrive at the correct route(s).
- **Don't mention levels here:** Levels (basic/intermediate/etc.) are handled in the Category Index.

---

### Type 2: CATEGORY INDEX (`reference/[category]/index.md`)

**Purpose:** Once the agent arrives at a category, this index tells it which levels exist, how to choose the right level, and what notes are in each.

**Data source:** Reading all notes within that category.

**Mandatory content:**

```markdown
# Index — [Category Name] ([Concepts/Frameworks/Models/Principles/Techniques])

## What you'll find here

[1-2 paragraphs describing what type of content is in this category,
specific to the book's topics. Not generic.]

## Available levels

### Basic (`basic/`) — [N] notes
For: general queries, definitions, introductions.
Notes:
- [[note-1|Note 1 Title]] — [what it teaches in 1 line]
- [[note-2|Note 2 Title]] — [what it teaches in 1 line]

### Intermediate (`intermediate/`) — [N] notes
For: queries with context, practical application, deeper exploration.
Notes:
- [[note-3|Note 3 Title]] — [what it teaches in 1 line]

### Advanced (`advanced/`) — [N] notes
For: specialized queries, integration of multiple ideas, analysis.
Notes:
- [[note-4|Note 4 Title]] — [what it teaches in 1 line]

### Expert (`expert/`) — [N] notes
For: mastery-level insights, original synthesis, non-obvious applications.
Notes:
- [[note-5|Note 5 Title]] — [what it teaches in 1 line]

## How to choose the right level

| Signal in the user's question | Suggested level |
|-------------------------------|----------------|
| Simple question, definition, "what is?" | Basic |
| Question with context, "how do I apply?" | Intermediate |
| Complex question, integrates ideas, "why does it work?" | Advanced |
| Mastery-level question, edge case, synthesis | Expert |
| Not clear | Start with Basic, then go up |

## Situation and search examples

> **⚠️ MINIMUM 12-15 situations per category.** Not just direct questions — include all forms of interaction.

| User situation | Interaction type | Suggested note(s) | Level |
|----------------|-----------------|-------------------|-------|
| "What is [topic in this category]?" | Definition | [[note-X]] | basic |
| "Explain [topic] as if I were a beginner" | Basic teaching | [[note-X]] | basic |
| "I have this problem: [description]" | Problem solving | [[note-Y]] | intermediate |
| "Give me advice to improve at [aspect]" | Advice | [[note-Y]] | intermediate |
| "Analyze why [situation] happens" | Analysis | [[note-Z]] | advanced |
| "Compare [topic A] with [topic B]" | Comparison | [[note-A]], [[note-B]] | depends |
| "Give me the most effective method for [result]" | Recommendation | [[note-W]] | intermediate |
| "Evaluate if my approach to [topic] is correct" | Evaluation | [[note-Z]] | advanced |
| "I want to apply [concept] to my [situation]" | Application | [[note-Y]] | intermediate |
| "Summarize the most important things about [sub-area]" | Synthesis | [[note-X]], [[note-W]] | basic |
| "How is [topic A] related to [topic B]?" | Relationship | [[note-A]], [[note-B]] | advanced |
| "I want to master [advanced topic]" | Deep learning | [[note-Z]] | advanced |
[...replace with real, specific situations from the notes that exist in this category]
```

**Rules for the Category Index:**
- **Omit empty levels:** If `advanced/` has no notes, don't include that section.
- **Useful descriptions:** The "what it teaches" line for each note must be sufficient to decide if it's relevant without reading it.
- **Complete situational examples:** Not just direct questions — include advice, analysis, comparisons, evaluations, applications, problems, and synthesis.
- **MINIMUM 12-15 situations per category:** Cover the full diversity of possible interactions.
- **Use Wikilinks:** Notes are linked with `[[file-name|Title]]`.

---

### Type 3: LEVEL INDEX (`reference/[category]/[level]/index.md`)

**Purpose:** List ALL notes in that folder with enough detail for the agent to choose the right one without opening each one.

**Data source:** Reading all notes in that level folder.

**Mandatory content:**

```markdown
# Index — [Category] / [Level]

[N] notes in this folder.

## Notes

### [[note-name-1|Note 1 Title]]
- **What it is:** [1 line: ultra-brief definition]
- **What it teaches:** [1-2 lines: what you learn by reading it]
- **What problem it solves:** [1 line: what it's useful for]
- **Related searches:** "[query 1]", "[query 2]", "[query 3]"

### [[note-name-2|Note 2 Title]]
- **What it is:** [1 line]
- **What it teaches:** [1-2 lines]
- **What problem it solves:** [1 line]
- **Related searches:** "[query 1]", "[query 2]", "[query 3]"

[...for each note in the folder]
```

**Rules for the Level Index:**
- **All notes:** Do not omit any note from the folder.
- **Brevity:** Each entry should be as short as possible while remaining informative.
- **Related searches:** 3-5 ways a human would search for that information. Include not just questions but also situations like: "I have this problem...", "I need advice about...", "Analyze my situation with...", "Recommend something for..."
- **No duplicate content:** Don't repeat note content — only give enough to know if it's the right note.

---

## Execution Process — Step by Step

### Step 0: Preparation

1. **Verify** that `TMP-brain/book_context.md` exists.
2. **Verify** that `TMP-brain/reference/` exists and has notes.
3. **List** all categories and levels that have notes (ignore empty folders).
4. **Read `TMP-brain/book_context.md`** completely — you'll need this context for the Master Index.

---

### Step 1: Create LEVEL INDEX (bottom-up)

**Order:** Level indexes are created first because category indexes need them as reference.

For EACH category (concept → framework → model → principle → technique):
  For EACH level (basic → intermediate → advanced → expert):

  1. **List** the `.md` files in `TMP-brain/reference/[category]/[level]/`.
  2. If the folder is **empty** → **skip** (do NOT create index).
  3. **Read ALL notes** in that folder.
  4. **Create** `TMP-brain/reference/[category]/[level]/index.md` with Type 3 format.
  5. **Move to the next level.**

---

### Step 2: Create CATEGORY INDEX

For EACH category (concept → framework → model → principle → technique):

  1. **Check** which levels have notes (and therefore Level Index).
  2. If the entire category is empty (no level has notes) → **skip** (do NOT create index).
  3. **Read** all Level Indexes just created for that category.
  4. **Read** the notes briefly if you need more context for search examples.
  5. **Create** `TMP-brain/reference/[category]/index.md` with Type 2 format.
  6. **Move to the next category.**

---

### Step 3: Create MASTER INDEX

1. **Read `TMP-brain/book_context.md`** completely (if not read recently, reread).
2. **Read** all Category Indexes just created.
3. **Create** `TMP-brain/reference/index.md` with Type 1 format.

---

### Step 4: Final Cleanup

1. **Delete** `TMP-brain/book_context.md`.
2. **Verify** that `TMP-brain/` only contains the `reference/` folder.
3. **Show** a final summary:

```
============================================================
  ✅ INDEXING COMPLETE
============================================================
  Book: [Book Title]
  Author: [Author]

  Indexes created:
    Master Index:     reference/index.md  ✅

    Category Index:
      concept/index.md      ✅ ([N] notes indexed)
      framework/index.md    ✅ ([N] notes indexed)
      model/index.md        ✅ ([N] notes indexed)
      principle/index.md    ✅ ([N] notes indexed)
      technique/index.md    ✅ ([N] notes indexed)

    Level Index:
      concept/basic/index.md           ✅ ([N] notes)
      concept/intermediate/index.md    ✅ ([N] notes)
      concept/advanced/index.md        ⏭️ (empty, skipped)
      concept/expert/index.md          ⏭️ (empty, skipped)
      [... all folders ...]

  Total indexes created: [N]
  Total notes indexed: [N]

  Cleanup:
    book_context.md  🗑️ deleted

```

---

## Critical Rules

1. **Do NOT create index in empty folders.** If a folder has no notes, don't create its `index.md`. This is normal — not all books produce notes at every level and category.

2. **Compressed format.** Indexes must be as short as possible without losing usefulness. The goal is to save tokens, not create exhaustive documentation.

3. **Situational examples are MANDATORY and EXTENSIVE.** The Master Index MUST have a minimum of **20-30 situations**. The Category Indexes MUST have a minimum of **12-15 situations** each. Without extensive examples, the index loses most of its value.

4. **Cover ALL interaction types.** Not just direct questions. Examples MUST include:
   - **Direct questions:** "What is X?", "How does Y work?"
   - **Advice requests:** "I have this problem, what do you recommend?"
   - **Analysis and evaluation:** "Analyze this situation", "Evaluate if my approach is correct"
   - **Problem solving:** "My team isn't performing", "I can't stay consistent"
   - **Lessons:** "Teach me about...", "I want to learn..."
   - **Tops and rankings:** "Give me the 3 best methods for...", "What's the most important?"
   - **Comparisons:** "What's the difference between A and B?", "How do they complement each other?"
   - **Situational application:** "I'm starting a business...", "I have a difficult meeting..."
   - **Recommendations:** "Recommend something for...", "What's the most important thing I should know?"
   - **Synthesis and summaries:** "Summarize the main ideas", "Give me the key lessons"
   - **Diagnosis:** "What's failing in my approach?", "Why isn't it working?"
   - **Action plans:** "I want to implement this, give me a plan"

5. **Multi-route is mandatory.** Many situations require consulting multiple categories. ALWAYS indicate all relevant routes, not just one. The agent should combine knowledge from multiple notes.

6. **Contextual analysis.** Each example in the Master Index should show how the agent decomposes the situation: what themes it identifies, what categories it searches, and why it chooses those routes.

7. **Use Wikilinks.** All note references must use `[[file-name|Title]]`.

8. **Level Indexes are created FIRST.** Then Category Indexes (which use Level Indexes as reference). Finally the Master Index (which uses Category Indexes).

9. **Read `book_context.md` for the Master Index.** It's the main source for the book summary and general situation examples.

10. **Delete `book_context.md` when done.** Once all indexes are created, the book context is no longer needed.

11. **Each note entry must answer 3 questions:** What is it? What does it teach? What problem does it solve? This is the minimum to decide if it's worth reading the note.

12. **Book-specific.** Don't use generic examples. Each example must be related to the actual content of the book and the notes that exist. Template situations are GUIDES — always replace them with real book-specific situations.

13. **Note tags help with indexing.** Use each note's 5 tags (category, level, general topic, specific subtopic, application domain) to enrich search examples and improve situation-to-note mapping.

---

## File Reference

| File | Location | Purpose |
|------|----------|---------|
| `book_context.md` | `TMP-brain/` | Main source for the Master Index (deleted at the end) |
| Existing notes | `TMP-brain/reference/[category]/[level]/` | Source for Level and Category Index |
| `book_info.md` | `TMP-brain/reference/` | Bibliographic data (NOT deleted) |

---

## Next Step: Define Search Protocol

Once indexing is complete, the next step is to define the intelligent search protocol that will be integrated into the final `SKILL.md`.

**See Phase 6 (Search)** for the complete instructions for the next step, which includes:

1. Definition of the multi-level search protocol (Level 1 → Level 2 → Level 3).
2. Satisfaction evaluation rules before responding.
3. Notes-per-search limits and connection depth.

**Complete skill chain:**
1. `Phase 1 (Convert)` — Convert file to Markdown
2. `Phase 2 (Brain)` — Generate intelligent book context
3. `Phase 3 (Notes)` — Create individual notes
4. `Phase 4 (Connections)` — Interconnect notes + delete `part_*.md`
5. **`Phase 5 (Indexing)`** — Create navigation indexes (this phase)
6. `Phase 6 (Search)` — Define intelligent search protocol
7. `Phase 7 (Package)` — Create final skill + rename folder + deliver to user

> **Important:** Do NOT rename the folder or package the final skill yet. That's done in `Phase 7 (Package)`.
