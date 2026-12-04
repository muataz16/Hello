---
name: brand-asset-generator
description: Generates on-brand, PowerPoint/slide-ready visual assets — title slides, section dividers, banners, campaign kits, logo-adjacent graphics — using a fully configurable brand system (colors, fonts, motifs, tone) supplied per request. Use this skill whenever the user mentions branding, visual identity, campaign kits, logos, banners, brand consistency, or asks to design something that needs to "look on-brand" for a company, team, or initiative, even if they don't explicitly say "branding." Also trigger for requests to reuse, update, or extend a previously defined brand kit across new assets. This skill defines the brand parameters and slide content; it hands off actual .pptx file creation to the pptx skill, so always consult that skill in tandem when the final deliverable is a PowerPoint file.
compatibility: Requires the pptx skill for final file generation. Benefits from frontend-design skill guidance for visual polish on any HTML preview assets.
---

# Brand Asset Generator

A skill for producing on-brand, slide-ready visual assets against a brand system that is captured fresh (or reused) per request — not hardcoded to any single company's palette.

## Core Workflow

1. **Establish the brand system** — Before generating anything, confirm or capture:
   - **Colors**: primary, secondary, one accent (hex codes if the user has them, otherwise propose a palette matching their description)
   - **Fonts**: heading + body (use safe PowerPoint-compatible fonts unless the user has custom ones)
   - **Motif**: one distinctive repeating visual element (e.g., circuit-line accents, rounded tech frames, a specific icon style) — see `references/brand-motif-patterns.md`
   - **Tone**: e.g., "premium enterprise tech," "playful startup," "government/compliance formal"
   - If the user references a brand kit used earlier in this conversation or previously saved (see Managing Brand Kits below), reuse it instead of re-asking.
2. **Confirm scope** — Ask what asset(s) are needed this round (there is no fixed asset list — let the user specify: title slide, section divider, banner, full campaign deck, closing slide, etc.). Don't assume a "full kit" is wanted unless they say so.
3. **Draft the content plan** — For each asset, outline the text/layout content before generating (headline, subhead, any body copy, image/motif placement). Present this plan briefly for confirmation on anything with more than 2-3 assets — this is a review-first skill; multi-asset campaigns get sign-off before generation, single simple assets can proceed directly.
4. **Generate via the pptx skill** — Once brand system + content plan are set, invoke the pptx skill's "Creating from Scratch" (pptxgenjs) workflow, translating the brand system into: a bold, content-informed color palette per the pptx skill's design guidance, one dominant color (60-70% weight), the chosen motif repeated across every slide, and dark/light contrast per the pptx skill's title/content/closing structure. Do not duplicate pptx-skill mechanics here — read `pptxgenjs.md` in the pptx skill for the actual generation code patterns.
5. **Deliver and offer to save the brand kit** — Present the generated file. Ask if the user wants this brand system saved for reuse on future assets (see below). Never save automatically.

## Managing Brand Kits

Similar to a prompt library, but for brand systems:

- **Location**: `/mnt/user-data/outputs/brand-kits.md` (or wherever the user prefers) — a running Markdown file of named brand systems.
- **Format per entry**:
  ```markdown
  ## Brand Kit: [Name, e.g. "RES Dark Tech"]
  *Saved: YYYY-MM-DD*
  - Primary: #hex | Secondary: #hex | Accent: #hex
  - Fonts: [Heading] / [Body]
  - Motif: [description]
  - Tone: [description]
  ```
- **Reuse**: If the user says "use the RES branding" or similar, check this file (or conversation history) before asking the interview questions again.
- **Never overwrite silently** — append new kits; confirm before editing an existing one.

## Output Presentation Rules

- Always state the brand parameters being used at the top of the response (2-3 lines) so the user can catch a mismatch before seeing the full asset.
- For single, simple assets (one banner, one title slide), generate directly without a separate approval step — this keeps the skill fast for quick requests.
- For multi-asset campaign kits (3+ assets), present the content plan for approval before generating all assets, consistent with a review-first approach — avoid burning generation time on a direction the user didn't confirm.
- Never present a generated asset as final/production-ready without noting it's a draft for the user's review — especially logo-adjacent graphics, which often need brand/legal sign-off beyond this skill's scope.

## Reference Files

- `references/brand-motif-patterns.md` — Library of motif ideas by industry/tone (tech, industrial/automation, corporate, creative), with do's and don'ts
