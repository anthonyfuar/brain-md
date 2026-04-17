# Note Connections — Complete Guide

This document explains **how notes connect to each other**: the types of connections, syntax, behavior, capabilities, and limitations.

---

## 1. Types of Connections

There are **4 primary connection mechanisms**:

| Type | Direction | Requires Action | Visible In |
|------|-----------|-----------------|------------|
| **Internal Links** (Wikilinks) | Unidirectional (outgoing) | Yes — you type the link | Note content, Graph View |
| **Backlinks** | Bidirectional (automatic) | No — detected automatically | Backlinks pane, Graph View |
| **Embeds** (Transclusion) | Unidirectional (pull content) | Yes — you embed | Note content |
| **Tags** | Grouping (many-to-many) | Yes — you tag | Tags pane, Graph View, Search |

---

## 2. Internal Links (Outgoing Links)

### What They Are

An internal link is a **reference from one note to another**. When you create a link `[[Note B]]` inside Note A, you're saying "Note A references Note B."

### Full Syntax

```markdown
# Basic link
[[Target Note]]

# Link with custom display text
[[Target Note|Click here to read more]]

# Link to a specific heading
[[Target Note#Section Name]]

# Link to a specific block
[[Target Note#^block-id]]

# Link to heading in the same note
[[#Local Heading]]

# Link to a note in a subfolder
[[folder/subfolder/Target Note]]
```

### Behavior

- **Auto-complete:** When you type `[[`, a dropdown shows all notes available.
- **Case-insensitive matching:** `[[my note]]` will match `My Note.md`.
- **File creation:** Linking to a non-existent note creates a "ghost" link. Clicking it creates the file.
- **Rename propagation:** If you rename a note, all links to it update automatically (if enabled in settings).
- **Path resolution:** Links resolve by filename first, then by path. If two notes share a name, use the full path.

### What You CAN Do

- ✅ Link to any `.md` file in the vault
- ✅ Link to specific headings within notes
- ✅ Link to specific blocks (paragraphs, list items, etc.)
- ✅ Use custom display text
- ✅ Link to notes in subfolders
- ✅ Link to non-existent notes (creates ghost links)
- ✅ Use links inside callouts, lists, tables, blockquotes
- ✅ Multiple links to the same note in one file
- ✅ Link from frontmatter (using `"[[Note]]"` in YAML values — limited support)

### What You CANNOT Do

- ❌ Link to a specific line number (only headings and blocks)
- ❌ Link to external files outside the vault (use standard markdown links for URLs)
- ❌ Use Wikilinks inside code blocks (they render as plain text)
- ❌ Use spaces in block IDs: `^my id` is invalid (use `^my-id`)
- ❌ Start a tag with a number: `#123` is not a valid tag

---

## 3. Backlinks (Incoming Links)

### What They Are

Backlinks are the **reverse** of outgoing links. If Note A links to Note B, then Note B has a backlink from Note A. These are tracked **automatically** — you don’t have to do anything.

### Types

| Type | Description |
|------|-------------|
| **Linked mentions** | Notes that explicitly link to this note via `[[...]]` |
| **Unlinked mentions** | Notes that contain the name of this note as plain text (no `[[]]`) |

### How to View

- **Backlinks pane:** Right sidebar → Backlinks tab
- **Inline backlinks:** Can be shown at the bottom of notes (toggle in settings)
- **Graph View:** Visual network showing all connections

### Behavior

- Backlinks are **automatic and real-time** — they update when you add/remove links.
- Unlinked mentions can be converted to linked mentions with one click.
- Backlinks work across the entire vault with no configuration.

### What You CAN Do

- ✅ See all notes that link to the current note
- ✅ See text that mentions the current note's name (unlinked)
- ✅ Filter backlinks by search query
- ✅ Collapse/expand backlinks context
- ✅ Convert unlinked mentions to linked mentions

### What You CANNOT Do

- ❌ Manually create backlinks (they are automatic)
- ❌ Hide specific backlinks (you can only collapse them)
- ❌ Backlinks don't cross vaults (only within a single vault)

---

## 4. Embeds (Transclusion)

### What They Are

Embeds **pull the content of one note into another**. The embedded content is displayed inline as if it were part of the current note, but it stays linked to the source.

### Full Syntax

```markdown
# Embed entire note
![[Note Name]]

# Embed specific heading section
![[Note Name#Heading]]

# Embed specific block
![[Note Name#^block-id]]

# Embed image with dimensions
![[image.png|500]]
![[image.png|500x300]]

# Embed PDF at specific page
![[document.pdf#page=3]]
```

### Behavior

- Embedded content **updates automatically** when the source changes.
- Embeds are **read-only** in the host note — edit them by opening the source.
- You can embed a note into multiple other notes.
- Embeds render within callouts, lists, and other Markdown structures.

### What You CAN Do

- ✅ Embed entire notes
- ✅ Embed specific sections (heading + everything under it)
- ✅ Embed specific blocks (single paragraph, list item, etc.)
- ✅ Embed images, PDFs, audio, and video
- ✅ Set image dimensions
- ✅ Nest embeds (embedded note can itself contain embeds)
- ✅ Embed from subfolders

### What You CANNOT Do

- ❌ Embed content from outside the vault
- ❌ Edit embedded content from the host note
- ❌ Embed only specific lines of a note (use headings or block IDs)
- ❌ Embed with custom styling per instance (styling is global)
- ❌ Embed circular references infinitely (recursion is stopped automatically)

---

## 5. Tags as Connections

### What They Are

Tags are **metadata labels** that group notes by topic, category, or any classification. They create a **many-to-many** relationship — one note can have many tags, and one tag can appear on many notes.

### Syntax

```markdown
# In frontmatter
---
tags:
  - concept
  - finance/investing
  - basic
---

# Inline in text
This relates to #compound-interest and #time-value.

# Nested tags
#finance/investing/stocks
#science/physics/quantum
```

### Behavior

- Tags work both in frontmatter and inline.
- Nested tags use `/` and create a hierarchy.
- Searching `#finance` also finds `#finance/investing`.
- Tags appear in the Tag pane and can be used for graph filtering.

### What You CAN Do

- ✅ Use hierarchical tags: `#level/category/subcategory`
- ✅ Filter Graph View by tags
- ✅ Search by tag across the vault: `tag:#concept`
- ✅ Use tags in Dataview queries: `FROM #concept`
- ✅ Combine tags with links for richer connections
- ✅ Rename tags across the vault (with Tag Wrangler plugin)

### What You CANNOT Do

- ❌ Use spaces in tags: `#my tag` is invalid
- ❌ Start tags with numbers: `#123abc` is invalid
- ❌ Tags don't show in Graph View as nodes (only in filtering)
- ❌ Tags can't have descriptions (they're just labels)

---

## 6. Graph View — Visualizing Connections

### What It Shows

The Graph View displays your entire vault (or a filtered subset) as a **network graph** where:

- **Nodes** = Notes (files)
- **Edges** = Links between notes

### Graph Filters

```
Filter by:
- Tags: tag:#concept
- Paths: path:reference/concept/basic
- File name: file:compound
- Orphans: show/hide unlinked notes
- Attachments: show/hide images/PDFs
```

### Local Graph

Each note has a **Local Graph** that shows only the immediate connections:

- Notes linked **from** the current note (outgoing)
- Notes linking **to** the current note (backlinks/incoming)
- Depth can be adjusted to show 2nd-degree connections

---

## 7. Connection Patterns for This Project

Given the `reference/` directory structure in this project, here are the **recommended connection patterns**:

### Between Levels

```markdown
%% In reference/concept/basic/some_concept.md %%

## Related

- Advanced treatment: [[reference/concept/advanced/some_concept_deep]]
- Related principle: [[reference/principle/basic/core_principle]]
```

### Between Categories

```markdown
%% In reference/framework/intermediate/some_framework.md %%

## Connections

- Based on concept: [[reference/concept/intermediate/underlying_concept]]
- Uses technique: [[reference/technique/intermediate/practical_technique]]
- Model visualization: [[reference/model/intermediate/mental_model]]
```

### Linking to Book Info

```markdown
Source: [[book_info]]
```

### Using Tags for Cross-Cutting Connections

```yaml
---
tags:
  - concept
  - basic
  - finance
  - compound-interest
related:
  - "[[Another Note]]"
  - "[[Yet Another Note]]"
---
```

---

## 8. Best Practices for AI-Generated Notes

1. **Always include frontmatter** with at minimum: `tags`, `aliases`, `created`.
2. **Use Wikilinks** (`[[...]]`) over standard Markdown links for internal references.
3. **Create bidirectional connections** — if Note A links to Note B, consider linking Note B back to Note A.
4. **Use tags AND links** — tags for classification, links for specific relationships.
5. **Use block IDs** for important paragraphs that may be referenced elsewhere.
6. **Keep filenames clean** — lowercase, hyphens or underscores, no special characters.
7. **Use heading links** for long notes instead of linking to the whole note.
8. **Embed sparingly** — embed only when the content should be visible inline. Use links for references.

---

## 9. Summary Table

| Connection Type | Syntax | Direction | Auto? | Graph? |
|----------------|--------|-----------|-------|--------|
| Wikilink | `[[Note]]` | One-way (outgoing) | No | ✅ |
| Backlink | — (automatic) | One-way (incoming) | ✅ | ✅ |
| Embed | `![[Note]]` | One-way (pull) | No | ✅ |
| Tag | `#tag` | N/A (grouping) | No | Filter only |
| Alias | `aliases: [name]` | N/A (discovery) | N/A | N/A |
| Block ref | `[[Note#^id]]` | One-way | No | ✅ |
| Heading ref | `[[Note#Heading]]` | One-way | No | ✅ |
