# Note Syntax — Complete Technical Reference

This document covers **every syntax element** used in Brain.md notes, including standard Markdown (CommonMark), GitHub Flavored Markdown (GFM) extensions, and Wikilink-based syntax.

> **Scope:** This reference is meant for AI agents and humans who need to produce notes that are 100% compatible with the Brain.md format. Follow these rules exactly.

---

## 1. Properties (Frontmatter / YAML Metadata)

Properties are **structured metadata** placed at the very top of a note. They MUST be the first thing in the file — no blank lines before them.

### Syntax

```yaml
---
key: value
---
```

### Supported Property Types

| Type | Example |
|------|---------|
| **Text** | `title: "My Note"` |
| **List** | `tags: [concept, framework]` or multiline with `- item` |
| **Number** | `priority: 3` |
| **Checkbox** | `reviewed: true` |
| **Date** | `created: 2026-04-16` |
| **Date & Time** | `modified: 2026-04-16T15:30:00` |

### Reserved Property Keys

| Key | Purpose |
|-----|---------|
| `tags` | Assigns tags to the note (equivalent to inline `#tag`) |
| `aliases` | Alternative names for the note (used in link suggestions) |
| `cssclasses` | Applies custom CSS classes to the note in reading view |
| `publish` | Controls visibility (`true`/`false`) |

### Complete Example

```yaml
---
title: "Compound Interest"
aliases: [interés compuesto, compound growth]
tags:
  - concept
  - finance
  - basic
author: "Warren Buffett"
source: "The Intelligent Investor"
level: basic
category: concept
created: 2026-04-16
reviewed: false
---
```

### Rules

- The `---` delimiters MUST be on their own lines.
- No content before the opening `---`.
- YAML keys are case-sensitive.
- Strings with special characters should be quoted: `title: "Note: Advanced"`.
- Lists can use bracket syntax `[a, b, c]` or multiline with `- item`.

---

## 2. Headings

```markdown
# Heading 1
## Heading 2
### Heading 3
#### Heading 4
##### Heading 5
###### Heading 6
```

### Rules

- Only **one `# Heading 1`** per note (typically the note title).
- A space is required after `#`.
- Headings are used as link targets: `[[Note#Heading 2]]`.
- Heading IDs are auto-generated from the heading text.

---

## 3. Text Formatting

| Format | Syntax | Result |
|--------|--------|--------|
| **Bold** | `**bold text**` | **bold text** |
| *Italic* | `*italic text*` or `_italic_` | *italic text* |
| ***Bold + Italic*** | `***bold and italic***` | ***bold and italic*** |
| ~~Strikethrough~~ | `~~deleted text~~` | ~~deleted text~~ |
| ==Highlight== | `==highlighted text==` | ==highlighted text== |
| `Inline code` | `` `code` `` | `code` |

### Wikilink-Specific

| Format | Syntax |
|--------|--------|
| Comment (hidden) | `%% This is hidden in reading view %%` |
| Comment (block) | `%% multiline hidden comment %%` |

> **Comments** (`%% ... %%`) are invisible in reading/preview mode but visible in edit mode. Use them for internal notes, TODOs, or metadata that shouldn't render.

---

## 4. Links

### 4.1 Internal Links (Wikilinks)

This is the **default and preferred** link format for Brain.md notes.

```markdown
[[Note Name]]
[[Note Name|Display Text]]
[[Note Name#Heading]]
[[Note Name#^block-id]]
[[#Heading in same note]]
```

| Syntax | What it does |
|--------|--------------|
| `[[Note]]` | Link to a note by filename (without `.md`) |
| `[[Note\|Custom Text]]` | Link with custom display text |
| `[[Note#Section]]` | Link to a specific heading in another note |
| `[[Note#^abc123]]` | Link to a specific block in another note |
| `[[#Local Heading]]` | Link to a heading in the current note |
| `[[Folder/Note]]` | Link to a note in a specific folder |

### 4.2 Standard Markdown Links

```markdown
[Display Text](Note%20Name.md)
[Display Text](https://example.com)
```

> Both formats are supported. Wikilinks are recommended for internal note links.

### 4.3 External Links

```markdown
[Google](https://www.google.com)
<https://www.google.com>
```

---

## 5. Embeds (Transclusion)

Embeds display the content of another file **inline** within the current note.

### Syntax

```markdown
![[Note Name]]
![[Note Name#Heading]]
![[Note Name#^block-id]]
![[image.png]]
![[image.png|400]]
![[image.png|400x300]]
![[document.pdf]]
![[document.pdf#page=3]]
![[audio.mp3]]
![[video.mp4]]
```

| Syntax | What it embeds |
|--------|----------------|
| `![[Note]]` | Entire note content |
| `![[Note#Heading]]` | Only the content under that heading |
| `![[Note#^block-id]]` | Only that specific block/paragraph |
| `![[image.png]]` | Image at full width |
| `![[image.png\|400]]` | Image at 400px width |
| `![[image.png\|400x300]]` | Image at 400×300px |
| `![[file.pdf]]` | Embedded PDF viewer |
| `![[file.pdf#page=3]]` | PDF opened at page 3 |
| `![[audio.mp3]]` | Audio player |
| `![[video.mp4]]` | Video player |

### Rules

- Embedded notes are **read-only** — changes to the source update all embeds.
- You can embed a note into itself (but it won't recurse infinitely).
- Embeds work with any file type the renderer can process.

---

## 6. Block References

A "block" is any discrete unit of content: a paragraph, a list item, a blockquote, a table, a code block, etc.

### Creating a Block ID

Add ` ^block-id` at the end of any block (paragraph, list item, etc.):

```markdown
This is a paragraph that I want to reference. ^my-important-point

- List item with a reference ^list-ref
```

### Linking to a Block

```markdown
[[Note Name#^my-important-point]]
[[Note Name#^my-important-point|Click here]]
```

### Embedding a Block

```markdown
![[Note Name#^my-important-point]]
```

### Rules

- Block IDs must be alphanumeric with hyphens: `^valid-id-123`.
- Block IDs must be unique within a file.
- The `^id` must be at the **end** of the block, separated by a space.
- Block IDs can be auto-generated when typing `[[Note#^` and selecting a block.

---

## 7. Tags

### Inline Tags

```markdown
#tag
#parent/child
#parent/child/grandchild
```

### Rules

- Tags start with `#` and have **no space** after it.
- Tags can contain: letters, numbers, underscores `_`, hyphens `-`, and forward slashes `/`.
- Tags **cannot** contain spaces (use hyphens or underscores).
- Tags **cannot** start with a number: `#123` is NOT a valid tag.
- Nested tags use `/`: `#finance/investing/basics`.
- Tags in frontmatter `tags:` field work the same as inline tags.
- Tags are **case-insensitive** for searching: `#Finance` = `#finance`.

---

## 8. Lists

### Unordered Lists

```markdown
- Item 1
- Item 2
  - Nested item
    - Deeper nested
```

### Ordered Lists

```markdown
1. First item
2. Second item
   1. Nested ordered
```

### Task Lists (Checkboxes)

```markdown
- [ ] Incomplete task
- [x] Completed task
- [/] In progress (custom, requires CSS/plugin)
- [-] Cancelled (custom, requires CSS/plugin)
```

### Rules

- Indent with **2 or 4 spaces** (or 1 tab) for nesting.
- You can mix ordered and unordered lists.
- Task checkboxes are clickable in reading view.

---

## 9. Blockquotes

```markdown
> This is a blockquote.
> It can span multiple lines.
>
> And have multiple paragraphs.

> Nested blockquotes:
>> Level 2
>>> Level 3
```

---

## 10. Callouts

Callouts are **styled blockquotes** with a type identifier. They use the `> [!type]` syntax extension.

### Basic Syntax

```markdown
> [!type] Optional Title
> Content of the callout.
> Can span multiple lines.
```

### All Built-in Callout Types

| Type | Aliases | Color |
|------|---------|-------|
| `note` | — | Blue |
| `abstract` | `summary`, `tldr` | Cyan |
| `info` | — | Blue |
| `todo` | — | Blue |
| `tip` | `hint`, `important` | Cyan |
| `success` | `check`, `done` | Green |
| `question` | `help`, `faq` | Yellow |
| `warning` | `caution`, `attention` | Orange |
| `failure` | `fail`, `missing` | Red |
| `danger` | `error` | Red |
| `bug` | — | Red |
| `example` | — | Purple |
| `quote` | `cite` | Gray |

### Foldable Callouts

```markdown
> [!tip]+ Expanded by default
> This content is visible but can be collapsed.

> [!warning]- Collapsed by default
> This content is hidden until the user expands it.
```

- `+` after the type = **expanded by default** (foldable).
- `-` after the type = **collapsed by default** (foldable).
- No `+` or `-` = **not foldable** (always visible).

### Nested Callouts

```markdown
> [!question] Can callouts be nested?
> > [!success] Yes!
> > Callouts can be nested inside other callouts.
```

### Markdown Inside Callouts

You can use **any Markdown** inside callouts: links, lists, code blocks, images, bold, italic, etc.

```markdown
> [!example] Complex Callout
> Here is a list:
> - Item 1
> - Item 2
>
> And a link: [[Another Note]]
>
> And **bold text** with `inline code`.
```

---

## 11. Code Blocks

### Inline Code

```markdown
Use `inline code` for short references.
```

### Fenced Code Blocks

````markdown
```language
code goes here
```
````

### Supported Languages (Common)

`python`, `javascript`, `typescript`, `html`, `css`, `json`, `yaml`, `bash`, `powershell`, `sql`, `java`, `cpp`, `c`, `csharp`, `go`, `rust`, `ruby`, `php`, `swift`, `kotlin`, `markdown`, `diff`, `mermaid`, `dataview`, `dataviewjs`

---

## 12. Tables

```markdown
| Column A | Column B | Column C |
|----------|:--------:|---------:|
| Left     | Center   | Right    |
| aligned  | aligned  | aligned  |
```

- `|---|` = default (left-aligned)
- `|:---:|` = center-aligned
- `|---:|` = right-aligned

---

## 13. Horizontal Rules

```markdown
---
***
___
```

Any of these create a horizontal divider. Use `---` most commonly.

> **Caution:** `---` at the very top of a file starts a frontmatter block. Only use `---` as a divider AFTER the first line of content.

---

## 14. Footnotes

```markdown
This is a sentence with a footnote.[^1]

Another footnote reference.[^note]

[^1]: This is the footnote content.
[^note]: Footnotes can have any label, not just numbers.
```

### Rules

- Footnote references use `[^identifier]`.
- Footnote definitions can be placed anywhere in the file (they are rendered at the bottom).
- Footnote content can span multiple lines if indented.

---

## 15. Mathematical Formulas (LaTeX / MathJax)

### Inline Math

```markdown
The formula $E = mc^2$ is well known.
```

### Block Math

```markdown
$$
\int_{0}^{\infty} e^{-x^2} dx = \frac{\sqrt{\pi}}{2}
$$
```

### Rules

- Uses **MathJax** rendering engine.
- Inline: single `$...$`.
- Block: double `$$...$$` on separate lines.
- Supports standard LaTeX syntax: `\frac{}{}`, `\sqrt{}`, `\sum`, `\int`, `\begin{matrix}`, etc.

---

## 16. Mermaid Diagrams

Mermaid diagrams are natively rendered in code blocks.

### Flowchart

````markdown
```mermaid
graph TD
    A[Start] --> B{Decision}
    B -->|Yes| C[Do this]
    B -->|No| D[Do that]
    C --> E[End]
    D --> E
```
````

### Sequence Diagram

````markdown
```mermaid
sequenceDiagram
    Alice->>Bob: Hello Bob
    Bob-->>Alice: Hi Alice
    Alice->>Bob: How are you?
```
````

### Supported Types

- `graph` / `flowchart` — Flowcharts
- `sequenceDiagram` — Sequence diagrams
- `gantt` — Gantt charts
- `classDiagram` — Class diagrams
- `stateDiagram-v2` — State diagrams
- `pie` — Pie charts
- `mindmap` — Mind maps

---

## 17. Dataview (Community Plugin)

Dataview turns your vault into a queryable database. It uses frontmatter properties and inline fields.

### Inline Fields

```markdown
Rating:: 5
Author:: Stephen Covey
Status:: Complete
```

### Query Types

````markdown
```dataview
TABLE author, rating, status
FROM "reference/concept/basic"
WHERE status = "Complete"
SORT rating DESC
```
````

````markdown
```dataview
LIST
FROM #concept AND #basic
SORT file.name ASC
```
````

````markdown
```dataview
TASK
FROM "projects"
WHERE !completed
```
````

### DataviewJS

````markdown
```dataviewjs
const pages = dv.pages("#concept")
dv.table(
  ["Name", "Rating"],
  pages.map(p => [p.file.link, p.rating])
)
```
````

---

## 18. Images

### From Vault

```markdown
![[image.png]]
![[image.png|300]]
![[image.png|300x200]]
![[folder/image.jpg]]
```

### From URL

```markdown
![Alt text](https://example.com/image.png)
```

---

## 19. Audio and Video

```markdown
![[recording.mp3]]
![[video.mp4]]
![[speech.webm]]
```

---

## 20. PDF Embeds

```markdown
![[document.pdf]]
![[document.pdf#page=5]]
![[document.pdf#page=5&height=400]]
```

---

## 21. Comments

```markdown
%% This is a single-line comment %%

%%
This is a
multi-line comment
that will NOT render in reading view
%%
```

---

## 22. Escaping Special Characters

Use backslash `\` to escape Markdown syntax:

```markdown
\*not italic\*
\#not a heading
\[\[not a link\]\]
\- not a list item
```

---

## 23. Line Breaks

- **Paragraph break:** Leave a blank line between paragraphs.
- **Soft line break:** End a line with two spaces `  ` or use `<br>`.
- **Strict line breaks:** Can be toggled in Settings → Editor.

---

## 24. HTML Support

The following HTML subset is supported:

```markdown
<details>
<summary>Click to expand</summary>

Hidden content here.

</details>

<center>Centered text</center>

<mark>Highlighted text</mark>

<sub>subscript</sub> and <sup>superscript</sup>

<kbd>Ctrl</kbd> + <kbd>C</kbd>
```

---

## Quick Reference Card

| Feature | Syntax |
|---------|--------|
| Internal link | `[[Note]]` |
| Link with alias | `[[Note\|Text]]` |
| Link to heading | `[[Note#Heading]]` |
| Link to block | `[[Note#^id]]` |
| Embed note | `![[Note]]` |
| Embed heading | `![[Note#Heading]]` |
| Embed block | `![[Note#^id]]` |
| Embed image | `![[img.png\|400]]` |
| Tag | `#tag/subtag` |
| Highlight | `==text==` |
| Comment | `%% hidden %%` |
| Callout | `> [!type] Title` |
| Foldable callout | `> [!type]+ Title` or `> [!type]- Title` |
| Block ID | `text ^my-id` |
| Footnote ref | `[^1]` |
| Footnote def | `[^1]: content` |
| Inline math | `$formula$` |
| Block math | `$$formula$$` |
| Frontmatter | `---` yaml `---` |
| Inline field | `Key:: Value` |
