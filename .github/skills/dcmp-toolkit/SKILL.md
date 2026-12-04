---
name: dcmp-toolkit
description: Run the native-vector drawing comparison toolkit across paired PDFs, prepare source analysis, inspect candidate regions, review full-sheet and detail crops, register verified changes, build a traceable comparison PDF, and verify it against source geometry. Use for DCMP jobs, native-vector PDF drawing comparisons, engineering revision diffs, or when a local paired-drawing toolkit is already available.
compatibility: Python 3.12 or newer plus pypdf, pypdfium2, numpy, opencv-python, Pillow, and reportlab.
---

# DCMP Toolkit

Use this skill for a local native-vector PDF comparison workflow. The toolkit is not unattended drawing metrology and is not CAD approval authority.

## Workflow

1. Read `README.md` and `job.template.json`. Copy the template to `job.json` and fill source PDF paths and exact artifact directories for the actual job.
2. Preprocess both PDFs with the available PDF analysis skill. Read the returned manifests and verify source revision, page count, sheet correspondence, and physical page size before comparison.
3. Run `dcmp_prep.py` for aligned native-vector preparation.
4. Run `inspect_native.py` and review its manifest and generated diagnostics.
5. Review every full-sheet tile and all relevant paired crops. Review the text and line geometry changes, not only raster differences.
6. Update `register.py` for the actual drawing. The bundled register and coordinates are not generic. Do not reuse another drawing's confirmed changes, candidate mapping, or annotation coordinates.
7. Run `register.py`, then review `dcmp_build.py` annotation regions and metadata.
8. Run `dcmp_build.py`. Verify source PDFs were not modified and that the output retains the intended native-vector content.
9. Run `dcmp_verify.py` and resolve every failed check. Inspect every output page.
10. Run `regression.py` when recoloring or native-vector rendering is involved. It verifies that recoloring does not remove B ink.
11. Preserve the verification report and a human-review record. Report unresolved entries explicitly.

## Engineering boundaries

- Confirm source identity and revision before creating the change register.
- Keep text callouts, geometry, revision clouds, and colors distinct.
- Do not infer engineering approval, dimensional conformance, or manufacturing applicability from a visual diff.
- Do not use example coordinates or a validated register on an unrelated drawing.
- Block release when source correspondence, candidate accounting, review, or verification remains unresolved.

## Evidence and completion

Record source PDF paths or controlled identifiers, revision pair, sheet mapping, page count, candidate count, accountancy, confirmed changes, unresolved entries, generated files, verification failures, and human review status.

Distinguish:

- toolkit success;
- complete candidate review;
- artifact verification;
- human engineering approval.

Do not claim a drawing is approved until the responsible reviewer completes it.
