---
name: knowledge-base-builder
description: Converts a long document, transcript, book, report, or regulation into a structured, searchable knowledge base — with a document identity card, knowledge map, granular knowledge units, keyword index, glossary, Q&A base, tiered summaries, concept-relationship map, entities table, and ready-made query commands, all cross-referenced back to source location. Use this skill when the user wants to turn a long text into something usable by a Q&A bot, search index, database, or retrieval system, or asks to "build a knowledge base," "structure this document," "make this searchable," "extract everything from this text," or "organize this into a reference." Also trigger when the user uploads a lengthy document (book, research paper, meeting minutes, training manual, legal file, regulation) and asks for comprehensive extraction/organization rather than a simple summary.
compatibility: Uses the docx skill or xlsx skill for final file generation, depending on the user's chosen output format.
---

# Knowledge Base Builder

A skill for transforming long-form text into a comprehensive, structured, and auditable knowledge base — not a summary, but a full information-architecture pass suitable for feeding a Q&A bot, search index, or knowledge archive.

## Non-Negotiable Working Rules

These apply throughout the entire workflow, with no exceptions:

1. Read the full text analytically before beginning any classification — do not extract piecemeal without first understanding the whole.
2. Never fabricate information not present in the source text.
3. Where information is implied but not stated, mark it explicitly: "Not mentioned in the text."
4. Do not draw on outside knowledge to fill gaps unless the user explicitly asks for that.
5. Preserve original terminology exactly as it appears in the source — don't silently modernize, simplify, or translate technical/legal/administrative terms.
6. Reference every extracted item back to its source location — page number or heading if present, otherwise an internal reference scheme ("Segment 1," "Segment 2," ...) applied consistently.
7. Keep these categories distinct and never blend them: explicit facts, direct conclusions, recommendations, definitions, examples, figures/statistics, names/entities.
8. Keep summarization and analysis clearly separated — a summary restates what the text says; analysis draws inferences. Label which is which.
9. Use tables for structured output wherever the content has repeating fields (this is most of the output).

## Core Workflow

1. **Gather setup context** — before processing, confirm: content type (book/research/report/meeting minutes/regulation/manual/legal/educational/other), purpose of the knowledge base (quick search/Q&A bot/summarization/academic analysis/training/archiving/other), target audience, and output language. If the user hasn't specified these and they're not obvious from context, ask briefly rather than assuming.
2. **Read the full source text** before producing any output — this is required by the working rules above, not optional even for long documents.
3. **Build each component in order**, per the detailed specs in `references/kb-component-specs.md`:
   1. Document Identity Card
   2. General Knowledge Map
   3. Knowledge Units table
   4. Searchable Keyword Index
   5. Glossary of Terms (only if the text contains technical/legal/academic terminology)
   6. Q&A Knowledge Base
   7. Hierarchical Summary (executive / medium / detailed-by-theme)
   8. Concept Relationships table
   9. Key Entities table
   10. Navigational Search Index
   11. Ready-Made Query Commands
   12. Quality Notes & Methodological Caveats
4. **Confirm output format** — ask the user whether they want the finished knowledge base as a Word document, an Excel workbook (recommended when Knowledge Units or Q&A tables run long — one tab per component keeps it navigable), or delivered inline in chat for shorter documents. Don't assume; this varies by document size and downstream use.
5. **Generate the file** — hand off to the docx skill or xlsx skill per the confirmed format. For Excel, use one worksheet per component (Identity Card, Knowledge Map, Knowledge Units, Keyword Index, Glossary, Q&A, Summaries, Relationships, Entities, Navigation Index, Query Commands, Quality Notes). For Word, use clear section headers matching the 12-part order above.
6. **Close with quality notes** — always end with an honest assessment: is the source text clear, are there knowledge gaps or undefined terms, are there unsupported claims within it, does it need reorganizing before becoming a Q&A bot's data source, and what would improve it. This is a required component, not optional polish.

## Handling Long or Multi-Part Documents

If the source text is long enough to risk incomplete processing in one pass, process it in logical sections (chapters, major headings) and merge the component tables at the end rather than truncating — completeness matters more than speed for this skill. Tell the user if you're processing in sections so they understand the approach.

## Reference Files

- `references/kb-component-specs.md` — Full field-by-field specification for all 12 output components, including exact table columns and required question types for the Q&A section
