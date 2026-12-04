---
name: evaluation-framework-builder
description: Turns any decision — vendor selection, supplier evaluation, tool/technology choice, candidate comparison, project prioritization — into a weighted scoring matrix delivered as a PowerPoint slide. Use this skill whenever the user mentions evaluating, comparing, scoring, or choosing between options (vendors, suppliers, tools, candidates, technologies, proposals), or asks for a "decision matrix," "scoring framework," or "structured evaluation," even if they don't use those exact words (e.g., "help me decide between these two AMR vendors" or "which of these tools should we go with"). Also trigger for requests to revise weights/criteria on a previously built matrix.
compatibility: Requires the pptx skill for final slide generation.
---

# Evaluation Framework Builder

A skill for converting any multi-option decision into a defensible, weighted scoring matrix — avoiding gut-feel comparisons in favor of a structured, auditable framework.

## Core Workflow

1. **Identify the decision type** — vendor/supplier, tool/technology, candidate/hire, or project/initiative prioritization. If unclear, ask in one line.
2. **Suggest criteria + weights** — Based on the decision type, propose a starting criteria set with suggested weights (percentages summing to 100%). Use `references/criteria-library.md` for the default sets per decision type. Always present this as a *suggestion*, not a final list — the user must confirm or edit before scoring begins. This is a review-first step; do not proceed to scoring on unconfirmed criteria.
3. **Gather scores** — For each option, get a 1-10 score per criterion. If the user has supplied data (quotes, specs, resumes, benchmarks), score from that data and show your reasoning briefly per score. If data is missing for a criterion, mark it "Insufficient data" rather than guessing a number — never fabricate a score.
4. **Calculate weighted totals** — Weighted score per option = Σ(criterion score × criterion weight). Show the math, not just the final number, so the user can audit it.
5. **Flag close calls and risk** — If the top two options are within 5% of each other on weighted total, say so explicitly rather than presenting a false sense of a clear winner. Note any criterion where one option scored very low (≤3/10) even if its total is high — a single critical weakness can outweigh a strong average.
6. **Generate the PowerPoint slide** — Hand off to the pptx skill's pptxgenjs workflow to produce one slide (or a short slide set for complex comparisons): a table with options as rows, criteria as columns, weighted scores highlighted, and a 2-3 sentence recommendation with the quantified gap between top options.
7. **Present as a recommendation, not a decision** — The output is a decision-support artifact for the user's review and approval — this skill never asserts what should be done, only presents the scored comparison and its implication.

## Criteria Suggestion Rules

- Always show weights as percentages that sum to 100%.
- Default to 4-6 criteria — more than 6 dilutes the matrix and makes weights hard to differentiate meaningfully.
- If the user's decision has an unusually dominant factor (e.g., a hard budget ceiling, a regulatory requirement), flag it as a potential gate/filter criterion (pass/fail) rather than folding it into the weighted score — gating criteria and weighted criteria serve different purposes and conflating them produces misleading totals.

## Output Presentation Rules

- Show the confirmed criteria/weights table before scoring begins — this is the checkpoint where the user can redirect before more work is done.
- In the final slide, bold or color-highlight the winning option's total score, and separately call out any gating criteria failures.
- State the numeric gap between the top two options in the recommendation line (e.g., "Vendor A leads by 6.2 points, driven primarily by a 3-point edge on Technical Fit").
- If fewer than 2 options are being compared, note that a scoring matrix isn't the right tool for a single-option go/no-go call, and suggest a simpler pros/cons format instead.

## Reference Files

- `references/criteria-library.md` — Default criteria sets and starting weights for Vendor/Supplier, Tool/Technology, Candidate/Hire, and Project/Initiative decision types, with notes on common gating criteria per type
