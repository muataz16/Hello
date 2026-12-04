# dcmp toolkit v1.1 - reconstructed 2026-10-22
Native-vector comparison toolkit, validated on FPS-314-D0001567 -103 versus -107.

## Dependencies
Python 3.12+, pypdf, pypdfium2, numpy, opencv-python, Pillow, reportlab. Uses preinstalled libraries; no PyMuPDF dependency.

## Run
1. Preprocess both PDFs with analyzing-pdf; read the returned manifests.
2. Copy job.template.json to job.json and enter source paths and exact artifact directories.
3. Run dcmp_prep.py, then inspect_native.py.
4. Review ALL full-sheet tiles, complete text and relevant paired crops. review_details.py is drawing-specific.
5. Edit register.py for the actual drawing. This is the FPS-314 example, NOT a general classifier. Run register.py.
6. Review dcmp_build.py annotation regions and metadata for the drawing. Coordinates are drawing-specific.
7. Run dcmp_build.py and dcmp_verify.py. Inspect every page and resolve failed checks.
8. regression.py checks that recoloring does not remove B ink.

## Limitations
Source PDFs are never modified. Overlays retain native paths; diagnostics are raster. Source approval imagery remains raster. This toolkit requires engineering review and is not CAD metrology or an unattended detector. Do not reuse this example register or coordinates on another drawing unchanged.

## Validated result
62 PDF pages; 171/171 candidate regions accounted for; 36 confirmed grouped changes and 10 unresolved review entries. Original A1 sheet size preserved. Verification report accompanies delivery.
