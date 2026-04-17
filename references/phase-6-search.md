# Skill: Search — Intelligent Search Protocol

## Description

This skill defines the **search protocol** that will be integrated into the `SKILL.md` generated in Phase 7. It does not create files or modify the structure — it only establishes the exact rules an AI agent must follow to search and respond to queries using the knowledge base.

> **Prerequisite:** Phase 5 (Indexing) must have been completed successfully. `TMP-brain/` must contain the `reference/` folder with all indexes and notes.

---

## Search Protocol

> **⚠️ MOST IMPORTANT RULE IN THE ENTIRE SYSTEM:**
> Before responding to the user, the agent MUST analyze whether the gathered information
> COMPLETELY satisfies the user's query, question, advice request, doubt, or need.
> If it does not, the agent MUST search for more information before responding.

### Complete Search and Response Protocol

When a user makes a query, asks a question, requests advice, asks for an analysis,
a lesson, a recommendation, or ANY type of interaction, follow this protocol:

---

### LEVEL 1: Initial Search

**1.1. Analyze the user's query:**
- What type of interaction is it? (question, advice, analysis, teaching, comparison, etc.)
- What topics does it touch?
- What knowledge areas does it involve?
- What type of response is needed? (conceptual, methodological, practical, analytical)

**1.2. Navigate the indexes:**
- Read `reference/index.md` (Master Index).
- Identify the relevant category(ies).
- Read the `index.md` of the identified category(ies).
- Identify the level and the most relevant note(s).
- Read the level's `index.md` if necessary.

**1.3. Read the note (maximum 5-10 notes per search):**
- Read the complete note.
- Understand its content in depth.

**1.4. Evaluate: Does the note satisfy the user's query?**

- **YES** → Go to **RESPOND** (see section below).
- **NO** → Go to **LEVEL 2**.

---

### LEVEL 2: Explore the Note's Connections

> **This is the ONLY allowed depth level for connections.**
> Do NOT follow connections of connections (no recursive sublevels).

**2.1. Review the `## Related` section of the note that was read.**

**2.2. Read the TITLES of the interconnected notes.**
- Do NOT fetch all connected notes.
- Only fetch those whose title appears **directly relevant** to the query topic.
- Fetch a **maximum of 5-10 relevant notes**.

**2.3. Read the selected notes.**

**2.4. Evaluate: With this new context, is the query satisfied?**

- **YES** → Go to **RESPOND**.
- **NO** → Go to **LEVEL 3**.

---

### LEVEL 3: New Search (avoid already-analyzed notes)

> **⚠️ NEVER follow connections from Level 2 notes.**
> If Level 1 notes and their direct connections (Level 2) don't satisfy,
> go back to searching from the indexes, do NOT go deeper into connections.

**3.1. Save context:**
- Make a **brief summary** of what has been learned so far.
- Maintain a **list of already-analyzed notes** (to avoid repeating them).

**3.2. Return to the indexes:**
- Read `reference/index.md` or the Category/Level Indexes again.
- Search for DIFFERENT notes from those already analyzed.
- **Maximum 5-10 new notes per search.**

**3.3. Read the new notes.**

**3.4. Evaluate: Does it satisfy the query?**

- **YES** → Go to **RESPOND**.
- **NO** → Explore connections of THESE new notes (Level 2 of this round), following the same rules: only direct connections, only relevant ones by title, maximum 5-10.

**3.5. Evaluate again: Does it satisfy?**

- **YES** → Go to **RESPOND**.
- **NO** → Add to context (summary + list of analyzed notes) and return to **3.2** for another round.

**3.6. Repeat** until:
- The query is satisfied, OR
- Relevant notes in the knowledge base are exhausted.

---

### RESPOND: Generate the Response

> **⚠️ CRITICAL:** The response is NOT copy-pasting the content of the notes.

**Rules for generating the response:**

1. **Match the query format:** If the user asked for advice, respond with advice. If they asked for an analysis, respond with an analysis. If they asked for a lesson, teach. The response must be in the format and tone the user expects.

2. **Synthesize, don't copy:** Combine the knowledge from the notes read with the user's specific situation to create an original, useful, and specific response.

3. **Apply to the user's context:** If the user says "I have this problem in my company," the response must address their problem, not the concept in the abstract.

4. **Cite sources:** When using information from a specific note, mention it comes from the book and the concept/framework/principle/technique in question. No need to give file paths — just concept names.

5. **Be complete but concise:** Answer everything the user needs to know, but without padding with irrelevant information.

---

## Search Rules — Executive Summary

### Strict Limits

| Rule | Limit |
|------|-------|
| Notes per search | **Maximum 5-10** |
| Connection levels | **Maximum 2** (original note → its direct connections) |
| Connection recursion | **FORBIDDEN** (do not follow connections of connections) |
| Search rounds | **No limit**, but each round adds to context and avoids already-read notes |

### Visual Flow

```
┌─────────────────────────────────────────────┐
│  USER QUERY                                 │
└─────────────────┬───────────────────────────┘
                  ▼
┌─────────────────────────────────────────────┐
│  LEVEL 1: Search indexes → Read notes       │
│  (max 5-10 notes)                           │
└─────────────────┬───────────────────────────┘
                  ▼
           Satisfied?
          /           \
        YES            NO
        ▼               ▼
   RESPOND     ┌────────────────────────────┐
               │  LEVEL 2: Read direct      │
               │  connections of the notes  │
               │  (only relevant, max 5-10) │
               └─────────────┬──────────────┘
                             ▼
                      Satisfied?
                     /           \
                   YES            NO
                   ▼               ▼
              RESPOND     ┌──────────────────────────┐
                          │  LEVEL 3: Save context    │
                          │  + New search in indexes  │
                          │  (avoid already-analyzed  │
                          │  notes, max 5-10)         │
                          └───────────┬──────────────┘
                                      ▼
                               Satisfied?
                              /           \
                            YES            NO
                            ▼               ▼
                       RESPOND      Explore connections
                                   of THESE new notes
                                   (Level 2 of this round)
                                          ▼
                                   Satisfied?
                                  /           \
                                YES            NO
                                ▼               ▼
                           RESPOND      Save context
                                        → Return to LEVEL 3
                                        (new round)
```

### What Must NEVER Happen

1. **Never follow connections of connections.** If note A connects to B, and B connects to C, do NOT read C through that path. If C is relevant, it will be found in a new index search.

2. **Never fetch more than 10 notes in a single operation.** Better to do several small rounds than one massive one.

3. **Never repeat notes.** Always maintain the list of already-analyzed notes. If a note was already read, skip it.

4. **Never copy and paste notes as a response.** The response must be generated, contextualized, and adapted to what the user asked.

5. **Never respond without evaluating satisfaction.** ALWAYS ask yourself: "Does this completely answer what the user asked?" before generating the response.

---

## Critical Rules

1. **The search protocol is STRICT.** The depth levels, notes-per-search limits, and satisfaction evaluation are not optional.

2. **Never follow connections of connections.** Maximum 2 depth levels: original note → its direct connections. If that's not enough, new search through indexes.

3. **Maximum 5-10 notes per search operation.** This prevents context saturation for the agent.

4. **The response is GENERATED, not copied.** The agent must synthesize information in the context of what the user asked.

5. **Evaluate satisfaction BEFORE responding.** Always ask whether the gathered information completely answers the query.

---

## Complete Skill Chain

1. `Phase 1 (Convert)` — Convert file to Markdown
2. `Phase 2 (Brain)` — Generate intelligent book context
3. `Phase 3 (Notes)` — Create individual notes
4. `Phase 4 (Connections)` — Interconnect notes + delete `part_*.md`
5. `Phase 5 (Indexing)` — Create navigation indexes + delete `book_context.md`
6. **`Phase 6 (Search)`** — Define intelligent search protocol (this skill)
7. `Phase 7 (Package)` — Create final skill + rename folder + deliver to user
