---
name: build-layered-comparison-pdf
description: Builds interactive layered comparison PDFs from aligned Previous/New drawings and a verified change register with automated Previous/New toggle buttons, synchronized button dimming, shared unchanged layer logic, strict comparison styling, traceability callout links, and four-state deliverable verification. Use when generating or verifying interactive engineering/architectural drawing comparison PDFs with OCG revision toggles.
---
<!-- bic:source=upload -->
# Build Layered Comparison PDF with Interactive Revision Toggles

## Infrastructure Prerequisites

Before executing this workflow, confirm access to:
1. **Executable PDF-building toolchain** (e.g., Python with `pypdf`/`pymupdf` (`fitz`)/`reportlab`/`pikepdf`) capable of programmatic Optional Content Group (OCG) creation, vector/annotation styling, form button injection, and embedded document/widget JavaScript. Do not output manual GUI setup instructions as a substitute for programmatic generation.
2. **Compatible interactive PDF viewer for final acceptance** supporting Acrobat OCG JavaScript (`this.getOCGs()`), button appearance manipulation, and internal link navigation (e.g., Adobe Acrobat Pro/Reader, Bluebeam Revu, or PDF-XChange Editor) via UI automation or a designated human tester. Actual viewer testing remains mandatory before final acceptance. When the scoped standing authorization below applies, viewer unavailability does not block construction and clearly labeled review handoff; it blocks final interactive acceptance only. Do not represent mock tests or static renders as actual viewer testing.

---

## Standing Authorization: Interactive Option A

**Scope:** Muataz Aldoori's comparison requests. Effective 22 November 2026. This is not a general waiver for other users.

1. After revision comparison is selected, automatically choose **Option A: interactive PDF** for every selected comparison job, including batches. Do not ask Muataz Aldoori to choose interactive A versus static B again.
2. Validate source identities, sheet correspondence and the comparison basis first. This authorization does not resolve ambiguous inputs, unreadable dimensions, uncertain geometry or contradictory revision records.
3. Generate the actual interactive PDF with the complete controls, layer logic, colors and traceability requirements below. Do not substitute a static PDF, static button artwork or links to separate drawing pages.
4. If a supported interactive viewer is unavailable, proceed with the build and every available local verification step. The result may be handed off only as **INTERACTIVE REVIEW BUILD — VIEWER VERIFICATION PENDING**. List all additional unresolved technical or presentation issues separately.
5. Keep completed-deliverable acceptance blocked until the actual saved PDF passes the supported-viewer tests below. Do not claim full completion, verified button behavior, engineering approval or release readiness from a review handoff. User authorization to receive the review build is not proof that desktop testing occurred.
6. Record per-file status, tested tools, test evidence, failures and pending tests. Record stage and overall processing times with explicit clock boundaries. Do not silently drop blocked files or claim a whole batch complete while required outcomes remain unresolved.
7. If interactive generation itself fails, try a supported alternative implementation while retaining the required output behavior. If no viable implementation is available, report the blocker. Do not silently downgrade to static output.
8. Maintain the required five-advisor council and anonymized peer review. A shared batch council must explicitly assess every job outcome; it does not replace source or artifact verification.

### Local Verification Before Review Handoff

- **Structure:** Reopen the final saved file. Check OCG names and initial states, widget field names, Mouse Up JavaScript, document initialization, link destinations and source-to-register mapping. Confirm the controls are real widgets, not decorative artwork.
- **Appearance:** Render the final PDF and inspect readability, clipping, colors, marker placement and source-content preservation. Where supported, inspect static renderings of all four layer states. These are appearance checks, not actual click tests.
- **Behavior model:** Exercise the saved JavaScript with a clearly labeled mock harness where available. Check independent toggles, shared-content OR logic, button dimming/restoration and On/On reset. Passing mocked scenarios does not establish actual viewer compatibility.
- **Traceability:** Verify each 6 mm yellow marker's ID and destination against the final register; retain blue change callouts and revision-appropriate visibility.
- **Evidence:** Distinguish PASS, FAIL, NOT TESTED and NOT AVAILABLE. Identify whether source analysis, layer separation, styling or local tests remain incomplete. Do not let the viewer-pending label conceal other failures.
- **Desktop handoff:** Supply a concise test matrix with fields for tester, viewer name/version, date, all four states, dimming/restoration, links and reopening. Leave unperformed results pending.

### Deployment Boundary

This replacement skill file is prepared for import. Its existence does not establish that an installed read-only skill or a published agent has been updated. Installation and activation must be verified separately. Saved user preferences can apply the standing authorization in the current assistant without claiming deployment.

---

## Core Requirements & Specifications

### 1. Build the Layered PDF (OCG Architecture)
- **Inputs**: Aligned `Previous` drawing, aligned `New` drawing, and the verified change register.
- **Layer Separation**: Construct three distinct Optional Content Groups (OCGs) on every comparison drawing page:
  - `Unchanged` — shared base geometry/text drawn **once** (prevent doubled unchanged lines).
  - `Previous` — geometry/elements removed or superseded from the Previous revision.
  - `New` — geometry/elements added or modified in the New revision.
- **Scale & Geometry**: Preserve exact source drawing page dimensions, coordinate space, and scale without distortion.
- **Initial State**: All three OCGs (`Unchanged`, `Previous`, `New`) must default to `ON` (`true`) when the PDF opens.

### 2. Create Controls Automatically
- Programmatically insert two independent push-button form fields on the **top-right** of every comparison drawing page:
  - Button 1: `Previous` (e.g., `btn_previous_p<page>`)
  - Button 2: `New` (e.g., `btn_new_p<page>`)
- Initialize both buttons in their **active (visible)** visual state on load and on document open.
- Ensure controls and page navigation elements live outside the toggleable drawing OCGs so they remain visible and clickable in all states.

### 3. Synchronize Appearance & Independent Toggling
- Clicking **Previous** toggles only the `Previous` revision state and updates only the **Previous** button appearance; it must **never** alter the `New` revision or `New` button state.
- Clicking **New** toggles only the `New` revision state and updates only the **New** button appearance; it must **never** alter the `Previous` revision or `Previous` button state.
- **Visual State Mapping**:
  - **Active (Revision ON)**: Full-opacity active styling (e.g., solid fill/border matching revision theme, full-contrast label).
  - **Dimmed (Revision OFF)**: Muted/dimmed styling (e.g., light grey fill/border and muted text color) to clearly indicate the revision is hidden.
- Clicking a dimmed button again restores both its revision layer (`ON`) and its active button appearance.

### 4. Control Shared Content (`Unchanged` Layer Logic)
- Evaluate `Unchanged` visibility dynamically on every button click and on document open:
  - Show `Unchanged` (`state = true`) whenever **either** `Previous` OR `New` is visible.
  - Hide `Unchanged` (`state = false`) **only when both** `Previous` AND `New` are hidden.
- Keep all UI controls (`Previous`/`New` buttons) and navigation links functional even when both revisions and `Unchanged` are hidden.

### 5. Preserve Comparison Styling
- Enforce exact color and stroke specifications across all comparison pages:
  - **New changes (`New` OCG)**: Blue `#0057D9` (`RGB: 0, 87, 217`).
  - **Previous differences (`Previous` OCG)**: Dotted grey `#808080` (`RGB: 128, 128, 128`).
  - **Unchanged content (`Unchanged` OCG)**: Black `#000000` (`RGB: 0, 0, 0`).
- **No Remnants**: Ensure every graphical element of a superseded or added item is strictly assigned to its respective OCG so hiding a revision leaves zero ghost lines, fills, or labels behind.

### 6. Preserve Traceability
- Retain all blue change callouts (`#0057D9`) and **6 mm diameter** yellow circles (`#FFFF00`, `RGB: 255, 255, 0`) containing black numbers (`#000000`).
- Assign each callout/marker to the appropriate revision OCG (or keep active while its target revision is visible) and preserve interactive link annotations pointing directly to the corresponding entry in the change register.

---

## Embedded PDF JavaScript Reference Implementation

Attach a document-level initialization script and `Mouse Up` JavaScript actions to the `Previous` and `New` buttons so state and appearance remain synchronized across all pages:

```javascript
// Document-level JavaScript: syncComparisonState()
function getOCGByName(name) {
  var ocgs = this.getOCGs();
  if (!ocgs) return null;
  for (var i = 0; i < ocgs.length; i++) {
    if (ocgs[i].name === name) return ocgs[i];
  }
  return null;
}

function applyButtonAppearance(fieldPrefix, isActive) {
  var activeFill = (fieldPrefix === "btn_new")
    ? ["RGB", 0, 87/255, 217/255]
    : ["RGB", 80/255, 80/255, 80/255];
  var activeText = ["RGB", 1, 1, 1];
  var dimmedFill = ["RGB", 230/255, 230/255, 230/255];
  var dimmedText = ["RGB", 140/255, 140/255, 140/255];

  for (var p = 0; p < this.numPages; p++) {
    var f = this.getField(fieldPrefix + "_p" + (p + 1));
    if (f) {
      f.fillColor = isActive ? activeFill : dimmedFill;
      f.strokeColor = isActive ? activeFill : dimmedText;
      f.textColor = isActive ? activeText : dimmedText;
    }
  }
}

function syncComparisonLayers() {
  var prevOCG = getOCGByName("Previous");
  var newOCG = getOCGByName("New");
  var unchOCG = getOCGByName("Unchanged");
  if (!prevOCG || !newOCG || !unchOCG) return;

  var prevOn = Boolean(prevOCG.state);
  var newOn = Boolean(newOCG.state);

  // Shared content visible if either revision is visible; hidden if both are off
  unchOCG.state = (prevOn || newOn);

  // Synchronize button appearances across pages
  applyButtonAppearance("btn_previous", prevOn);
  applyButtonAppearance("btn_new", newOn);
}

function toggleRevision(layerName) {
  var target = getOCGByName(layerName);
  if (target) {
    target.state = !target.state;
    syncComparisonLayers();
  }
}

// Enforce initial state on open
function initComparisonPDF() {
  var prevOCG = getOCGByName("Previous");
  var newOCG = getOCGByName("New");
  if (prevOCG) prevOCG.state = true;
  if (newOCG) newOCG.state = true;
  syncComparisonLayers();
}
initComparisonPDF();
```

- **Previous Button (`Mouse Up` Action)**: `toggleRevision("Previous");`
- **New Button (`Mouse Up` Action)**: `toggleRevision("New");`

---

## 7. Verify the Actual Deliverable (Mandatory Four-State Test)

After saving the final PDF, open it in a supported interactive PDF viewer (via UI automation or designated human tester) and execute the complete verification checklist:

### Mandatory Four-State Test Matrix

| Previous | New | Expected Drawing & UI State |
| :--- | :--- | :--- |
| **On** | **On** | Both revisions visible (`New` in `#0057D9`, `Previous` in dotted `#808080`); `Unchanged` (`#000000`) drawn once; both buttons active. |
| **On** | **Off** | `Previous` only + `Unchanged` visible; `New` completely hidden with zero remnants; `Previous` button active, `New` button dimmed. |
| **Off** | **On** | `New` only + `Unchanged` visible; `Previous` completely hidden with zero remnants; `New` button active, `Previous` button dimmed. |
| **Off** | **Off** | No drawing content visible (`Previous`, `New`, and `Unchanged` all hidden); both buttons dimmed; controls and navigation remain active. |

### Additional Deliverable Checks
1. **Appearance & Restoration**: Verify clicking each button dims only that button and clicking again restores both its revision layer and active appearance without affecting the other button.
2. **Traceability Links**: Click representative blue callouts and **6 mm** yellow (`#FFFF00`) numbered circles to verify they jump accurately to their corresponding change register entries.
3. **Persistence / Reset on Reopen**: Close the PDF completely, reopen it, and verify it initializes cleanly in the **On / On** state with both buttons active.
4. **Verification Log**: Record the exact **viewer name**, **version**, **test date/tester**, and **pass/fail results** for every state and check before final accepted delivery. Under the scoped standing authorization, a review handoff may precede actual viewer testing only with the required pending-verification label and an explicit record of unperformed tests; do not fabricate viewer details or PASS results.
