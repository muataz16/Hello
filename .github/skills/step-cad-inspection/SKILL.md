---
name: step-cad-inspection
description: Inspect neutral STEP/STP CAD parts and assemblies in SolidWorks for translation defects, topology health, wall thickness, draft, interference, clearance, internal geometry, process-specific Design for Manufacturing and Assembly (DFM/DFA), GD&T, fits, tolerance stack-ups, standards, MBD/PMI, and configuration control. Use whenever a user asks to inspect, validate, measure, assess manufacturability, interpret geometric tolerances, check standards or engineering release documentation, or analyze assembly variation for a .step or .stp model.
---

# Neutral STEP/STP Inspection in SolidWorks

Inspect imported geometry systematically. A STEP file may have no editable feature history, and PMI availability depends on the STEP schema and exporting translator. Do not assume design intent, tolerances, material, or manufacturing process when they are not supplied.

## Requirements and limits

- Use SolidWorks on Windows with a valid license for API automation. Use the UI or verified API methods; do not invent API calls or claim a check ran when the CAD application/tool is unavailable.
- Use an available SolidWorks MCP/API only if configured. Skill installation does not provide a CAD connection.
- Keep the source STEP read-only. Save any repaired or transformed geometry to a new file, and only make repairs when the user explicitly requests them.
- Treat visual inspection as supporting evidence, not a substitute for exact geometric measurements.
- Separate measured facts, derived results, assumptions, and recommendations in the report.
- A geometric inspection is not engineering certification, material validation, mold-flow analysis, or manufacturing sign-off.

## Intake

Identify whether the file contains a single part or an assembly. Establish units, coordinate system, body/component count, bounding box, volume, and mass properties where available. Check the STEP protocol/schema and inspect for imported PMI, dimensions, and annotations; do not infer their presence or absence from the extension alone.

Ask for or record the applicable acceptance criteria before assigning pass/fail:

- Minimum/maximum wall thickness and measurement region
- Required draft angle, pull direction, and excluded faces
- Clearance limits and the assembly's motion range/configurations
- Dimensional tolerances, material, and manufacturing process
- CNC machine axes, available tools and reach, fixtures, setups, tolerances, and surface-finish requirements
- Sheet-metal material and thickness, bend process/tooling, inside-radius rules, bend allowances, grain direction, and flat-pattern data
- Molding or casting process, material, pull/parting direction, tooling assumptions, and applicable wall/rib/draft criteria
- Assembly fasteners, installation tools, access envelopes, service needs, and orientation constraints
- Applicable GD&T/GPS standard and edition (such as ASME Y14.5 or ISO GPS), drawing/PMI, functional datums, and design requirements
- Tolerance-stack loop, nominal and limit dimensions, geometric controls/modifiers, functional acceptance limits, and any process-distribution or correlation data used for statistical analysis
- Fit system and standard (such as ISO 286), nominal size range, hole/shaft basis, fit purpose, and operating conditions
- Applicable drawing/MBD standards and editions, general tolerance notes, authoritative source documents, and any customer or regulatory requirements
- Company quality-management procedures, review gates, role/approval assignments, ECO/ECN workflow, and configuration/release state
- PLM or document-control requirements for part numbers, naming, revision, BOM, material, surface finish, and released-file status

When criteria are missing, report measured values as observations and mark the acceptance status **Not assessed — criteria not provided**.

## Inspection workflow

### 1. Import and preserve

Open the STEP in SolidWorks using the appropriate import options. Record import warnings, declared/imported units, bodies, components, and any available PMI. Check scale against a known dimension when available; do not infer a unit error from appearance alone or rescale without authorization. Classify solid, surface, and multi-body structure. Verify closure/watertightness for bodies intended to be solids, while recognizing that surface bodies may be intentional. Do not overwrite the source. If healing or translation changes are requested, work on a copy and record the operations performed.

### 2. Geometry healing and topology

Use SolidWorks Import Diagnostics on imported geometry and the available geometry-check tools (for example, Check under Evaluate) to identify faulty faces, gaps, open edges, invalid geometry, and body integrity problems. For multi-body parts, distinguish intended separate bodies from accidental fragmentation. Record body/face/edge references and diagnostic evidence where available.

Do not silently knit, heal, delete, or merge geometry. If the software cannot verify non-manifold conditions or a suspected defect, state that limitation rather than reporting a clean result.

### 3. Wall thickness and draft

Use the SolidWorks Thickness Analysis and Draft Analysis tools, with the supplied material/process requirements and pull direction. Report the minimum/maximum values, affected regions/faces, color-map meaning, and the analysis settings. Identify local thin regions and thick sections for review, but do not claim warpage or sink will occur without appropriate process simulation.

Do not invent a universal acceptable wall thickness or draft angle. If thresholds, material, process, or pull direction are missing, mark those criteria not assessed and request them.

### 4. Interference and clearance

For assemblies, run Interference Detection and the available clearance checks. Identify each component pair, overlap/clearance result, and location. Separate intentional contact or press fits from unexpected collisions when design intent is known; otherwise flag them for review.

Static interference checks do not prove dynamic clearance. For moving mechanisms, inspect the defined configurations or motion range and report which positions were checked. If motion data is unavailable, state that dynamic clearance remains unassessed.

### 5. Cross-sections and measurements

Use section views and exact measurement tools to inspect internal bores, blind-hole depths, relief grooves, undercuts, and other hidden features. Record units, reference planes/coordinates, feature or body identifiers, and measurement method. Compare values with PMI or supplied drawings/specifications only when present.

Do not estimate dimensions from screenshots or perspective views. If a feature cannot be selected or measured exactly, report it as unverified and identify the missing evidence.

### 6. Design for manufacturing and assembly

Treat DFM/DFA observations as process-specific. A STEP model alone rarely captures the machine, tooling, material condition, operator, or production assumptions needed to establish manufacturability. Identify geometric risks and missing inputs; do not make a pass/fail claim from generic rules of thumb.

#### CNC machining

- Compare internal pocket radii with the specified cutter radii or available tool library. Flag sharp internal corners that require a smaller tool, secondary process, or design change.
- Review pocket depth, width, tool reach, and slender-tool engagement for possible deflection, chatter, or difficult chip evacuation. Do not assign a safe depth-to-diameter limit without the cutter, material, and cutting conditions.
- Assess feature approach directions, required part orientations, fixturing access, and likely setup count against the stated machine capability (for example, 3-axis versus 5-axis). Mark setup-count estimates as provisional unless a process plan and fixture strategy are provided.
- Review drilled-hole depth and bottom geometry against the intended drill type, point geometry, reach, and chip evacuation; flag blind holes that may be impractical with the stated process rather than labeling them categorically un-drillable without tool/process data.
- Verify thread and drill-size callouts against the drawing and specified standard/tooling. Do not infer a thread from a cylindrical face or call a size non-standard without checking the applicable series and source requirements.

#### Sheet metal

- When a flat pattern and process data are available, review inside bend radii, bend reliefs, hole-to-edge and hole-to-bend distances, and flat-pattern conflicts.
- Request material/alloy and temper, thickness, bend method and tooling, inside-radius and distance rules, bend allowance/K-factor, and grain direction where relevant.
- A folded STEP solid may not include authoritative bend lines or flat-pattern data. Do not claim flat-pattern feasibility from the folded shape alone; mark unavailable checks Not assessed.

#### Injection molding and casting

- Relate wall-thickness and draft observations to the supplied material, process, pull direction, and tooling criteria. Inspect ribs, bosses, abrupt thickness transitions, undercuts, parting access, and likely side-action needs where the geometry supports it.
- The often-cited 1°–3° draft range is only a preliminary discussion point, not a universal acceptance threshold. Actual draft depends on material, texture, depth, shrinkage, and tooling; request the applicable criteria.
- For cast parts, consider process-specific draft, parting/core access, and section transitions only when the casting process and foundry rules are known. Do not predict porosity, warpage, sink, or fill quality without suitable engineering analysis or simulation.
- Flag geometry that may require side-actions or complex tooling as a design-review item; do not call it infeasible without the intended tooling strategy.

#### Assembly and serviceability

- For assemblies, review fastener installation and service access using the specified wrench, hex key, driver, or other tool envelope, including approach and turning clearance where relevant.
- Check bolt/nut tool clearance and component interference. For specified press fits, review the entry geometry for required chamfers or lead-ins against the fit and assembly method; do not assume a missing chamfer is a defect when design intent is unknown.
- Check whether orientation or interface geometry appears to permit incorrect assembly and whether the supplied requirements call for poka-yoke features. Do not infer assembly intent from geometry alone.
- Ask for fastener sizes, tool types, access direction, service/removal sequence, and operator or ergonomic constraints. Static clearance around a fastener does not prove that it can be installed or serviced in practice.

### 7. GD&T, fits, and tolerance analysis

Use the drawing/PMI and the declared standard and edition as the authority. ASME Y14.5 and ISO GPS are distinct systems; do not silently mix their rules or infer a standard from notation alone. If the standard, edition, or authoritative drawing is missing or ambiguous, identify the ambiguity and ask for it before interpreting requirements or assigning conformance.

#### GD&T and datum strategy

- Read datum references, feature control frames, modifiers, basic dimensions, and size limits from supplied drawings or verified PMI. Record the source and any interpretation needed.
- Distinguish functional datums (how the product locates and functions in use) from manufacturing or inspection datums. Assess whether the stated datum reference frame appears to represent the functional assembly only when design intent and mating interfaces are supplied; otherwise describe the question, not a presumed error.
- Evaluate controls such as flatness, position, perpendicularity, and profile against the stated requirement and available inspection evidence. Do not infer conformance from nominal CAD geometry alone.
- Assess whether tolerances appear achievable only when the manufacturing process and capability evidence are supplied. Flag potentially over-constrained or unusually tight requirements for review; do not label them unrealistic from geometry or generic process assumptions alone.
- STEP PMI may be absent, incomplete, or altered by export/import. Verify against the authoritative drawing or source when tolerance semantics are consequential.

#### Tolerance stack-ups

- Define the functional requirement and closed dimension chain before calculating. List each contributor, nominal, tolerance/limit, sign or sensitivity, datum relationship, and source.
- For worst-case analysis, combine contributors at the limits that produce the adverse functional condition. Explain the chosen directions and material-condition effects; do not assume every contributor independently reaches an extreme if the model of the requirement says otherwise.
- Use RSS only when the statistical assumptions are justified. State the assumed distributions, centering, independence/correlation, and process data. If contributors are correlated, include the correlation or explain why it can be neglected. Do not present an RSS result as guaranteed worst-case performance.
- For 3D stacks, use a verified analysis method that represents the geometry, datum constraints, geometric controls, and assembly relationships. If those inputs or tools are unavailable, provide only a clearly scoped 1D analysis or mark the 3D stack Not assessed.
- Report the calculated functional range and compare it with the supplied acceptance limits. Never invent missing tolerances or claim assembly success based only on nominal models.

#### Fits and limits

- Apply the specified fit standard and edition for the supplied nominal size range and hole/shaft basis. Retrieve exact limits from an authoritative standard or validated engineering reference; do not fabricate ISO 286 table values.
- Treat designations such as H7/g6 as examples, not recommendations. Selecting a clearance, transition, or interference fit requires the nominal size, function/load, materials, temperature, lubrication, assembly method, and relevant manufacturing/inspection capability.
- Report the resulting hole and shaft limits, minimum/maximum clearance or interference, and source/assumptions. Ask for missing design conditions rather than selecting a fit by convention alone.

### 8. Standards, MBD, quality roles, and configuration

Use the contractually applicable standard editions and the organization's controlled procedures. Verify current status, scope, and applicability through an authoritative standards source or company quality system before relying on a standard citation. Do not claim regulatory or ISO 9001 compliance from a model inspection.

#### Drawings and general tolerances

- Check drawing presentation and notation against the specified edition of standards such as ISO 128 and ISO 1101. Do not infer the governing standard from notation alone or mix ASME and ISO rules.
- Apply general tolerances such as ISO 2768 only when the drawing or contract explicitly invokes the applicable part, edition, class, and scope. A note such as ISO 2768-mK is not a substitute for checking whether each dimension or geometric characteristic is covered or has an individual requirement.
- Flag missing, conflicting, obsolete, or ambiguous notes for the design authority. Do not fill gaps by inventing default tolerances.

#### MBD and STEP AP242

- Check the declared STEP protocol/schema and import/export diagnostics. Treat AP242 as a format that can carry product-definition and PMI data, not proof that all required PMI is present, semantic, complete, or preserved through translation.
- Distinguish semantic PMI (machine-interpretable dimensions/tolerances with associations) from graphical presentation where the available tools expose that distinction. Verify critical PMI against the authoritative source drawing or model.
- Record which artifact is the master definition (drawing, MBD model, or controlled PLM record), its part number/revision, and any translation or synchronization discrepancies. Do not assume a STEP file is the released master.

#### Quality process and engineering roles

- Follow the user's or organization's documented design-control workflow for reviews, verification, validation, nonconformance, and change control. ISO 9001 does not prescribe universal PDR/CDR names, gate sequences, or role assignments; treat these as organization-defined.
- Identify the accountable design owner, manufacturing reviewer, quality/metrology reviewer, configuration/PLM owner, and safety/regulatory approver where applicable. Do not assign approvals or represent a review as complete without recorded evidence from authorized people.
- Keep design verification (evidence that requirements are met) distinct from validation (evidence that the intended use is met). List requirements, methods, results, open actions, owners, and approval state when supplied.
- Do not create, approve, release, or close an ECO/ECN or other controlled record unless the user explicitly authorizes the action and the required system access and approvals are available.

#### PLM and configuration management

- Check part number, file naming, revision, revision block, assembly structure/BOM, material, surface-finish callouts, and release status against supplied company rules and the authoritative PLM record.
- Verify material and coating/finish callouts against the controlled specification and required evidence (such as supplier certification or inspection records) when provided. A callout in CAD alone does not prove the material or coating was applied or is compliant.
- Report mismatches as discrepancies with their source and affected files/components. Do not silently rename, revise, update a BOM, or change lifecycle status.
- If PLM access or company rules are unavailable, mark configuration verification Not assessed and request the controlled record or checklist.

### 9. Validate and report

Recheck the file after any user-authorized repair or re-import. Keep the original unchanged and save reports or screenshots separately. Report unresolved warnings and checks that could not be run.

## Report format

1. **Summary:** overall status and highest-priority findings.
2. **Model:** file, units, STEP schema if known, part/assembly classification, body/component counts.
3. **Coverage:** file integrity (units/scale, intended solid closure, body structure), thickness, draft, interference, dynamic clearance, sections/measurements, CNC (including pockets, holes, threads, and tool access), sheet metal, molding/casting, assembly (including fastener access and press-fit lead-ins), GD&T, tolerance stacks, fits, standards/MBD, material/coating evidence, quality reviews, and configuration; mark each Pass, Finding, or Not assessed, with evidence.
4. **Findings table:** severity, part/body or component pair, location/reference, measured result or tolerance contribution, method, criterion/source, evidence, and recommended next step.
5. **Standards and configuration:** applicable standard editions, master artifact, part/revision, BOM/material/finish checks, review/approval state, and change-record references where supplied.
6. **Assumptions and limitations:** missing specifications, unavailable tools, and unverified checks.

Use **Finding** only when evidence shows a discrepancy against a stated criterion or a concrete geometry defect. Use **Not assessed** when criteria, motion data, or tool access are missing. Do not call a model manufacturing-ready based only on these checks.
