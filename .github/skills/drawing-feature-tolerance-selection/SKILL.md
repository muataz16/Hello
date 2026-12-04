---
name: drawing-feature-tolerance-selection
description: "Identify feature relationships from 2D drawing dimensions, distinguish geometry from manufacturing operations, select the applicable tooling tolerance-table entry, and explain the result to customers."
---

# Drawing Feature Relationship and Tolerance Selection

## Purpose

Select a drawing tolerance using:

**Governing requirement → referenced features → geometric relationship → process evidence → tooling → approved DIM interval → table value.**

Use for ballooned dimensional classification, tolerance lookup, mapping verification and customer explanations. A balloon number is a traceability identifier, not a classification rule. This skill is a procedure, not deployed recognition software or approval authority.

## Required inputs

- Controlled drawing number, revision, relevant sheets, tables, notes and units.
- User-selected `SOFT` or `HARD` tooling.
- Ballooned characteristics or unambiguous identifiers.
- Drawing-specific category definitions and approved dimension intervals.
- Manufacturing evidence when categories depend on operation relationships.
- Original report template when spreadsheet completion is requested.

Distinguish confirmed inputs from user assumptions. An assumed tooling choice permits a conditional example; it does not establish the production route. Keep confidential drawing content within authorized systems.

## Engineering workflow

### 1. Resolve governing requirements

Read the complete relevant drawing with the available document-analysis workflow. Visually verify geometry and table alignment rather than relying exclusively on OCR.

Follow drawing applicability and precedence. Preserve explicit limits, unilateral/bilateral tolerances and GD&T. Do not assign generic plus/minus tolerances to basic dimensions, reference dimensions or geometric controls. Route non-table requirements to their appropriate evaluation. Conflicting or unreadable requirements require HOLD.

Use written dimensions, never scaled pixel measurements.

### 2. Trace each complete characteristic

1. Verify balloon-to-callout association using its leader or unambiguous placement.
2. Read nominal, units, quantity, symbols and associated tolerance.
3. Follow dimension and extension lines to both referenced entities.
4. Identify hole/slot centers, axes, cut edges, surfaces, bend tangencies or theoretical intersections as specified.
5. Use related orthographic, section, detail and isometric views to establish geometry.
6. Record same flange versus different formed flanges, intervening bends, and flat/formed measurement state.
7. Verify repeated occurrences separately. `2X` identifies two occurrences, not the number of sampled parts.

A projected line crossing alone does not prove an intervening bend. Do not merge occurrences because their values match.

### 3. Separate geometry from manufacturing operations

Maintain independent fields:

```text
geometric_relationship
operation_relationship = SAME | DIFFERENT | UNKNOWN
operation_evidence
evidence_status = DRAWING_VERIFIED | PROCESS_CONFIRMED |
                  USER_ASSUMPTION | UNRESOLVED
```

Never infer:

- same flange = same operation;
- hard tooling = same operation;
- two bends = different operations;
- holes cut together before forming = final spacing unaffected by forming.

Use drawing definitions, controlled routing/tooling information or authorized engineering confirmation. Determine the operation relationship governing the final measured characteristic, not merely the operation that originally created its endpoints.

### 4. Select the exact drawing category

Use the current drawing's definitions. Category numbering is not universal.

Reference drawing **1027817 Rev A, sheet 1 of 1** defines:

| Type | Exact drawing category |
|---:|---|
| 1 | Feature to feature (same operation) |
| 2 | Feature to feature (different operation) |
| 3 | Blank cutouts |
| 4 | Bend to cutout |
| 5 | Bend to bend or cuts w/bend between (same op) |
| 6 | Bend to bend (different operation) |

Require one supported match. Multiple plausible categories require HOLD. Never select the more permissive tolerance to avoid a nonconformance.

### 5. Select tooling and approved DIM interval

Use only the user-selected tooling table. For the reference example:

```text
tooling = HARD
tooling_evidence_status = USER_ASSUMPTION
```

This assumption applies only to the example, not subsequent drawings.

Match the nominal against approved intervals with explicit bounds, inclusive/exclusive rules, units and applicable qualifiers. Do not round up/down, interpolate or extrapolate without an authorized rule.

The reference drawing lists DIM rows **0, 1, 5, 10, 15, 20**, without an explicit interval legend. Obtain an approved interpretation before releasing an automated lookup. Equal adjacent table values may support a conditional illustration, but do not establish the interval convention.

### 6. Retrieve the tolerance and compute limits

```text
tolerance = controlled_table[tooling][approved_DIM_row][feature_type]
```

For a drawing-authorized symmetric tolerance:

```text
lower_limit = nominal - tolerance
upper_limit = nominal + tolerance
```

For asymmetric tolerances use the signed deviations; preserve direct limit dimensions. Use decimal arithmetic, retaining source cell text, units and printed precision separately from parsed numbers.

Do not substitute generic capability values or add a stack-up allowance unless the governing requirements explicitly require it.

## Programming architecture

Separate interpretation from deterministic rules:

- **Interpretation layer:** extract callouts, associate balloons, trace endpoints and identify geometry with evidence.
- **Rule layer:** apply controlled category definitions, process-evidence requirements, tooling tables and approved intervals.

Model confidence is not engineering approval. No-match, multiple-match or conflicting evidence must block release.

### Conceptual pseudocode

Helper functions below define required interfaces; this is not executable production software.

```python
def identify_tolerance(balloon, drawing, tooling, process_evidence, rules):
    characteristic = read_complete_callout(balloon, drawing)
    if characteristic.is_ambiguous:
        return HOLD("Callout or balloon unresolved")

    control = resolve_governing_requirements(characteristic, drawing)
    if control.is_conflicting:
        return HOLD("Conflicting requirements")
    if not control.uses_feature_tolerance_table:
        return route_to_governing_control(control)

    endpoints = trace_referenced_entities(characteristic, drawing.views)
    if not endpoints.verified:
        return HOLD("Referenced entities unresolved")

    geometry = classify_geometry(
        endpoints, drawing.views, characteristic.measurement_state
    )
    category = match_category(
        geometry, process_evidence, rules.category_definitions
    )
    if not category.unique_and_supported:
        return HOLD("Category scope or operation evidence unresolved")

    if tooling.value not in ("SOFT", "HARD"):
        return HOLD("User tooling selection required")

    interval = match_approved_interval(
        characteristic.nominal,
        characteristic.units,
        rules.dimension_intervals
    )
    if not interval.unique_and_supported:
        return HOLD("DIM interval unresolved")

    cell = verified_lookup(
        drawing.tables[tooling.value], interval.row_id, category.type_id
    )
    if not cell.verified:
        return HOLD("Table entry unresolved")

    limits = decimal_limits(
        characteristic.nominal, cell.value, control.tolerance_convention
    )
    record = build_evidence_record(
        characteristic, endpoints, geometry, category,
        tooling, interval, cell, limits
    )
    if record.has_unconfirmed_assumptions:
        return CONDITIONAL(record)
    return REVIEW_READY(record)
```

Exploratory assumed scenarios must remain conditional and must not bypass release gates. Approved status requires documented authorized approval.

## Hard-tool worked example

### Source and status

Source: supplied ballooned **1027817 Rev A, sheet 1 of 1**. Units: inches. Title-block convention: **.XXX ± SEE TABLE**.

Geometry and table entries were visually reviewed. Hard tooling is assumed. Process/category applicability and DIM-interval semantics remain pending confirmation. The source PDF is not bundled with this skill; obtain the controlled drawing before operational reuse.

### Reference hard-tool table

The table below preserves printed cell text. These values are not defaults for other drawings.

| Printed DIM row | Type 1 | Type 2 | Type 3 | Type 4 | Type 5 | Type 6 |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0.005 | 0.007 | 0.003 | 0.010 | 0.010 | .015 |
| 1 | 0.005 | 0.007 | 0.004 | 0.010 | 0.010 | .015 |
| 5 | 0.005 | 0.007 | 0.005 | 0.010 | 0.010 | .015 |
| 10 | 0.005 | 0.007 | 0.005 | 0.010 | 0.010 | .015 |
| 15 | 0.005 | 0.007 | 0.007 | 0.015 | 0.015 | .02 |
| 20 | 0.007 | 0.012 | 0.01 | 0.020 | 0.02 | .025 |

### Balloon 11: 2X 3.741 in

- Measurand: horizontal hole-center spacing within each flange, without an intervening bend.
- Candidate: **Type 1 — Feature to feature (same operation)**.
- Condition: confirm that the same-operation category applies.
- Hard-tool Type 1 values at DIM rows **1 and 5** are both **0.005**.
- Conditional tolerance: **±0.005 in**.
- Calculated limits: **3.736–3.746 in**.

### Balloon 9: 2X 5.580 in

- Measurand: hole-center spacing between opposite formed flanges, spanning bends.
- Endpoints are hole centers, not bend tangencies.
- User-proposed category: **Type 6 — Bend to bend (different operation)**.
- Conditions: confirm different-operation evidence and that Type 6 covers this measured relationship.
- Hard-tool Type 6 values at DIM rows **5 and 10** are both **.015**.
- Conditional tolerance: **±0.015 in**.
- Calculated limits: **5.565–5.595 in**.

If engineering instead confirms **Type 5 — Bend to bend or cuts w/bend between (same op)**, hard-tool values at DIM rows **5 and 10** are both **0.010**. The conditional tolerance becomes **±0.010 in**, giving limits **5.570–5.590 in**.

Select the category using approved scope and process evidence, not tolerance magnitude. Equal adjacent values do not establish the missing interval rule. Verify both occurrences of each `2X` characteristic.

## Customer-facing explanation

### Template

> Balloon [ID] controls [nominal and units] between [entity A] and [entity B] in the [flat/formed] state. The drawing establishes [geometric relationship]. Based on [confirmed process evidence or stated assumption], the applicable category is [exact type and wording]. Using [soft/hard] tooling, [approved interval/row] and [type column], the tolerance is [value and units], giving limits [lower] to [upper]. Status: [conditional/review ready/approved with authority reference]. Outstanding confirmation: [specific item].

### Reference-example wording

> Under the hard-tool assumption, balloon 11 controls 3.741-inch hole-center spacing within each flange. If the same-operation Type 1 classification is confirmed, the illustrated tolerance is ±0.005 inch, giving limits of 3.736 to 3.746 inches.
>
> Balloon 9 controls 5.580-inch hole-center spacing between opposite formed flanges. If engineering confirms Type 6 applicability and the different-operation condition, the illustrated tolerance is ±0.015 inch, giving limits of 5.565 to 5.595 inches. If Type 5 applies instead, the tolerance is ±0.010 inch, giving limits of 5.570 to 5.590 inches.
>
> These are conditional examples, not released acceptance limits. Final assignment requires category/process confirmation and an approved DIM-interval interpretation.

Do not imply that software proves manufacturing history from a 2D drawing or that forming effects independently authorize a larger tolerance.

## Traceability and output status

Record drawing/revision, sheet/view, balloon/occurrence, complete callout, governing requirement, endpoint identities, measurement state, geometry evidence, operation relationship/evidence, tooling status, exact category, approved interval, table row/column, source cell text, calculated limits, rationale, unresolved conditions, reviewer and approval reference.

| Status | Meaning |
|---|---|
| HOLD | Required interpretation/evidence unresolved; no released limits |
| CONDITIONAL | Explicit assumed scenario; illustrative limits only |
| REVIEW READY | Evidence and deterministic lookup complete; approval pending |
| APPROVED | Authorized approval documented; never self-assign |

Preserve original FAI workbook formatting and colors. Use designated fields or an agreed companion register. Never fabricate measurements, capability results or acceptance decisions.

## Validation and release gates

Check source revision, balloon association, endpoints, each repeated occurrence, process evidence, tooling, category scope, interval boundaries, unique cell match, decimal arithmetic, units, explanation and report formatting. Preserve explicit controls. Require engineering approval before releasing acceptance criteria.

| Test | Expected result |
|---|---|
| Balloon 11, confirmed Type 1, hard tool, approved applicable interval | ±0.005 in; 3.736–3.746 in |
| Balloon 9, confirmed Type 6 applicability, hard tool, approved applicable interval | ±0.015 in; 5.565–5.595 in |
| Balloon 9, confirmed Type 5 applicability, hard tool, approved applicable interval | ±0.010 in; 5.570–5.590 in |
| Required operation evidence missing | HOLD |
| DIM interval undefined | HOLD for released lookup; illustration remains conditional |
| Ambiguous leader or endpoint | HOLD |
| Multiple category/row matches | HOLD |
| Explicit tolerance or GD&T governs | Preserve and evaluate that control |
| Nominal equals an interval boundary | Apply approved inclusive/exclusive rule; HOLD if undefined |
| Tooling changes to soft | Re-read the current soft-tool table; do not reuse hard values |
| Drawing/table/process revision changes | Invalidate affected mappings and reverify |
| Repeated occurrences differ | Assess separately; do not propagate unsupported classification |

These are requirements for future implementation testing, not claims that automated recognition has already passed them.

## Timing and completion

Measure extraction, visual checks, classification, lookup/calculation, review and artifact generation/validation when performed. Never invent timings; identify excluded time or blocked stages.

Verify the requested outcome is saved and readable before declaring completion. Distinguish a generated skill file from an installed or published agent update.
