---
name: decision-brief-generator
description: Turns any topic, problem, or open question into a structured executive decision brief — Situation, Options, Trade-offs, Recommendation — delivered as a PowerPoint slide, always for the user's review and approval rather than as an auto-executed decision. Use this skill whenever the user asks to "brief," "summarize the decision," "lay out the options," "prepare a recommendation," or brings a genuine open decision, dilemma, or fork-in-the-road situation (technical, staffing, vendor, strategic, or operational) and wants it framed for leadership review. Also trigger when the user asks to turn analysis, notes, or a discussion into something "presentable" or "ready for leadership," even if they don't say "decision brief" explicitly.
compatibility: Requires the pptx skill for final slide generation. Pairs well with evaluation-framework-builder when the decision has 2+ scoreable options — pull its weighted totals into the Trade-offs section rather than re-deriving them.
---

# Executive Decision Brief Generator

A skill for compressing a decision into one clean, leadership-ready slide — always presenting a recommendation for approval, never framing it as a decision already made.

## Fixed Structure

Every brief follows this order, with no exceptions or reordering:

1. **Situation** — 2-3 sentences: what's happening, why it matters now, and what triggered the need for a decision. No options or opinions here — pure context.
2. **Options** — the viable paths forward, typically 2-4. Each gets a short label and one-line description. If the user has more than 4 real options, group weaker ones or ask which to feature — a brief with 6+ options isn't a brief anymore.
3. **Trade-offs** — for each option (or for the top 2-3 if there are more), state the key upside and the key cost/risk in parallel structure ("Faster but costlier," "Cheaper but higher integration risk"). If a weighted scoring matrix already exists (e.g., from the evaluation-framework-builder skill or supplied by the user), pull the totals in here rather than re-scoring from scratch.
4. **Recommendation** — one clear statement of which option the brief leans toward and why, in 1-2 sentences, plus what approval or next step is being requested. This is a recommendation for the user's decision, not an executed action — phrase it as "Recommend proceeding with X, pending your approval" not "We will proceed with X."

## Core Workflow

1. **Gather the situation** — Ask for (or extract from the conversation) enough context to write the Situation section factually. Don't invent triggers, dates, or stakeholders not provided.
2. **Confirm the option set** — If the user has already named options, use them. If they've described a problem without naming options, propose 2-4 plausible ones and confirm before proceeding — do not build a full brief around options the user hasn't validated.
3. **Draft trade-offs** — Keep each trade-off to one upside/one cost, in parallel phrasing across options so they're easy to compare at a glance.
4. **State the recommendation with a stated confidence level** — If the evidence clearly favors one option, say so plainly. If it's genuinely close, say that too ("Both options are close; recommend X primarily on [single deciding factor]") rather than manufacturing false confidence.
5. **Generate the slide** — Hand off to the pptx skill's pptxgenjs workflow for a single, clean slide with four visually distinct sections (see `references/brief-slide-layout.md` for the layout spec). Keep total text tight — this is a brief, not a report; if content is running long, suggest a 2-slide version (Situation+Options / Trade-offs+Recommendation) rather than cramming one dense slide.
6. **Always flag it as a recommendation, not a decision** — Include a small footer or closing line noting this is prepared for review/approval, consistent with a review-first standard — nothing in this skill sends, executes, or communicates the decision on the user's behalf.

## Quality Checks Before Finalizing

- Situation section contains no options or opinions.
- Every option has exactly one upside and one cost/risk stated in the Trade-offs section (not a wall of bullets).
- Recommendation names a specific option, states the deciding factor, and does not overstate certainty when the evidence is close.
- No fabricated data, dates, names, or figures — use placeholders like `[BUDGET FIGURE]` if the user hasn't supplied a number that's needed.

## Reference Files

- `references/brief-slide-layout.md` — Slide layout spec (positions, sizing, visual hierarchy) for rendering the four-part structure as one clean PowerPoint slide
