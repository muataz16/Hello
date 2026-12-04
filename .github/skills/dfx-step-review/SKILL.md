---
name: dfx-step-review
description: Review STEP/STP CAD parts and assemblies for Design for Manufacturing (DFM), assembly (DFA), and broader DFX considerations, including machining, sheet metal, molding, casting, forging, additive manufacturing, fastening, serviceability, inspection, cost, quality, reliability, and supply risk. Use whenever a STEP/STP model needs process-specific manufacturability or product-life-cycle design review, a formal DFM/DFA/DFX report, a process plan, or evidence-based manufacturing risks.
---

# STEP/STP DFM and DFX Review

Perform evidence-based design reviews of STEP/AP242 models. Use the broader
STEP inspection skill for import diagnostics and exact geometry checks, and
combine that evidence with this process-review workflow.

## Requirements and boundaries

- Read the complete model as an assembly or part; do not treat a STEP export as
  an authoritative released master.
- Use exact CAD measurements, PMI, and controlled drawings before making a
  finding.
- A DFX conclusion requires the applicable process, material, tolerances,
  tooling, quality, volume, and operating requirements.
- Separate measured facts, calculations, assumptions, recommendations, and
  engineering decisions.
- Never invent process capability, fit limits, tooling data, or a universal
  acceptance threshold.
- Mark criteria without supplied evidence as `Not assessed`; do not convert
  a missing value into a pass or fail.
- A geometry finding is not manufacturing approval or certification.

## Intake

Record:

1. Part number and revision, STEP protocol, units, model type, and master
   artifact.
2. Intended manufacturing processes and production volume.
3. Material, heat treatment, coatings, and supplier constraints.
4. Drawing/PMI requirements, GD&T, surface finish, tolerances, and inspection
   method.
5. Machine or tooling capability, workholding, setup count, and feature access.
6. Assembly sequence, fasteners, tools, removal paths, and service needs.
7. Functional, regulatory, reliability, maintainability, cost, and supply
   requirements.
8. Review scope, responsible organization, and decision-maker.

When multiple processes or materials are plausible, present process-specific
alternatives rather than selecting a route without evidence.

## Review workflow

### 1. Establish model and requirement baseline

Identify solids, bodies, components, mates or relationships, PMI, units,
coordinate frames, and possible import defects. Verify critical dimensions
against the authorized drawing, MBD model, or PLM record.

### 2. Run process-specific DFM

#### CNC machining

Assess datum strategy, setup count, fixture access, cutter reach, pocket
corners, hole and thread limits, slender-tool risk, chip evacuation, depth
ratios, surface access, and post-machining distortion. Provisional setup or
tool concerns require process evidence before being rated.

#### Turning

Assess chucking access, length-to-diameter risk, feature transitions, undercuts,
thread and groove access, part transfer, concentricity, and finish requirements.

#### Sheet metal

Assess material/thickness, inside bend radius, bend relief, hole-to-bend
spacing, hole-to-edge spacing, grain direction, flat pattern, bend sequence,
weld access, and formed-feature distortion.

#### Injection molding

Assess wall uniformity, ribs and bosses, draft, sink and knit-line sensitivity,
undercuts, side actions, gate/vent concepts, ejector access, and parting-line
location. Do not predict fill, warpage, or shrinkage without qualified tooling
or simulation evidence.

#### Casting and forging

Assess draft, parting/core access, section transitions, fillets, dimensional
allowances, machinable stock, ejection or shakeout, grain flow, and inspection
access. Do not claim structural or metallurgical acceptability from geometry
alone.

#### Additive manufacturing

Assess build orientation, support access, overhangs, trapped powder or resin,
minimum features, distortion, heat treatment, machining stock, and post-process
inspection. Apply process, alloy, machine, and powder or resin requirements.

### 3. Run DFA and assembly review

Assess fastener access, tool envelopes, wrenching and turning clearance,
insertion direction, component orientation, symmetric or poka-yoke features,
sequence, base-part stability, cable routing, connector access, mating,
alignment, installation force, and replacement/removal direction.

### 4. Run DFX lifecycle review

Assess:

- Inspection and test access
- Datum stability and metrology capability
- Surface protection and corrosion interfaces
- Service, maintenance, cleaning, and refurbishment
- Reliability and failure modes supported by supplied evidence
- Safety hazards and ergonomic handling
- Component standardization and fastener commonality
- Scrap, rework, repair, and secondary-process risk
- Cost drivers and production sensitivity
- Supplier capability and alternate-source feasibility
- Regulatory and end-of-life constraints

Do not state a DFX risk as a manufacturing fact until the evidence and criterion
are linked.

### 5. Produce prioritized findings

For each finding record:

- Severity: Critical, High, Medium, Low
- Category: DFM, DFA, DFX, or configuration
- Process and revision
- Part/body/component
- Location or feature reference
- Measurement or design chain
- Criterion/source
- Method and evidence
- Impact
- Recommendation
- Verification method
- Owner and target review gate

Severity is not safety certification. A Critical designation means the geometry
or requirement appears to block a stated function or compliance review and
requires immediate engineering disposition.

## Report format

1. **Executive summary:** review scope, overall disposition, and priority risks.
2. **Model baseline:** file, units, STEP schema, revision, bodies/components,
   master artifact, and PMI status.
3. **Requirements:** process, material, production volume, tolerances, standards,
   tooling, assembly, and lifecycle criteria.
4. **Coverage matrix:** DFM, DFA, and DFX checks with
   `Pass`, `Finding`, or `Not assessed`.
5. **Findings:** prioritized table with evidence and proposed next actions.
6. **Process plan or alternatives:** only when process information is available;
   distinguish provisional estimates from validated plans.
7. **Configuration and change state:** source revisions, discrepancies,
   assumptions, open questions, and approval state.
8. **Limitations:** unavailable tools, missing criteria, and unverified checks.

Use the accompanying [review template](review-template.md).
