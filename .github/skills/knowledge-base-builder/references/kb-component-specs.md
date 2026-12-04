# Knowledge Base Component Specifications

Field-by-field specs for each of the 12 output components. Build in this order; every table should reference source location per the working rules in SKILL.md.

## 1. Document Identity Card

A single table (not a list of rows — one document, one card) with these fields:
- Document title (if available)
- Document type
- Field of knowledge
- Main topic
- Sub-topics
- Target audience
- Level of specialization
- Overall purpose of the document
- Key general keywords
- Notes on the text's structure and quality

## 2. General Knowledge Map

Table columns: Theme number | Main theme name | Brief description | Sub-topics within it | Importance level (High/Medium/Low) | Location in text (page/paragraph/segment) | Associated keywords

## 3. Knowledge Units Table

The most granular breakdown — one row per distinct idea/fact/procedure. Columns:
Unit number | Brief title | Main classification | Sub-classification | Core idea | Brief explanation | Supporting text/key phrase from source | Page/paragraph/segment number | Keywords | Entities mentioned (people/places/organizations/concepts/dates) | Information type (definition/fact/procedure/result/recommendation/example/figure/opinion) | Confidence level (High/Medium/Low, based on text clarity) | Questions this unit can answer

## 4. Searchable Keyword Index

Columns: Word/term | Definition per the text | Associated theme | Locations of occurrence | Related/synonymous words | Research questions this term can help answer

## 5. Glossary of Terms

Only build this section if the text contains scientific, technical, administrative, legal, or academic terminology. Columns: Term | Definition from the text | Simplified explanation | Context of use | Example from the text (if available) | Location in text

## 6. Q&A Knowledge Base

Columns: Question number | Likely user question | Precise answer from the text | Supporting text/reference | Associated theme | Keywords | Question type | Confidence level | Note if further verification is needed

**Question type coverage** — the Q&A set must include a mix of:
- Direct questions
- Definitional questions
- Comparative questions
- Analytical questions
- Cause-and-effect questions
- Procedural/step-based questions
- Questions about figures and data
- Questions about people, organizations, or concepts (where applicable)

## 7. Hierarchical Summary

Three tiers, all required:
1. Executive summary — 150 words maximum
2. Medium summary — 300-500 words
3. Detailed summary — organized by main theme (mirrors the Knowledge Map themes)

## 8. Concept Relationships Table

Columns: First concept | Second concept | Relationship type (cause-and-effect / part-to-whole / comparison / contradiction / sequence / dependency / influence) | Explanation of the relationship | Evidence from the text | Location in text

## 9. Key Entities Table

Columns: Entity name | Entity type (person/organization/place/date/concept/system/product/procedure) | Description per the text | Relationship to the main topic | Locations mentioned | Key questions related to it

## 10. Navigational Search Index

A short reference list (not a table) formatted as:
- To search for definitions: use these words — [list]
- To search for procedures: use these words — [list]
- To search for results: use these words — [list]
- To search for recommendations: use these words — [list]
- To search for figures and statistics: use these words — [list]
- To search for names and entities: use these words — [list]
- To search for relationships between concepts: use these words — [list]

## 11. Ready-Made Query Commands

A list of commands the user can paste back into a chat interface to query this knowledge base, e.g.:
1. What are the most important ideas presented in this text?
2. Extract all information related to [term].
3. Give me a summary of theme number [X].
4. What questions does this text answer?
5. Extract only the definitions.
6. Extract only the recommendations.
7. Extract only the procedures and steps.
8. Compare [concept 1] and [concept 2] according to the text.
9. What evidence or statements support this answer?
10. Where does this information appear in the text?

## 12. Quality Notes & Methodological Caveats

Close every knowledge base with an honest assessment covering:
- Is the source text clear?
- Are there knowledge gaps?
- Is information missing?
- Are there undefined terms?
- Are there unsupported claims within the text itself?
- Does the text need reorganizing?
- Is this knowledge base suitable for building a Q&A bot as-is?
- What improvements are recommended before converting it into a database or search system?

## Output File Structure

**If Word**: use the 12 sections above as top-level headings, in order, with each table rendered as a proper Word table.

**If Excel**: one worksheet per component (12 tabs), named to match the section titles, so the workbook can be filtered/sorted per component independently — this is the better choice when Knowledge Units or Q&A tables are large.
