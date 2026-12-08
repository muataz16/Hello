---
name: cad-animation
description: Create polished, specification-led 3D animations from CAD models and engineering drawings. Use this skill whenever a user wants to animate, present, explain, or make a product/assembly cinematic from a 3D drawing or CAD file, including STEP/STP, EASM, SolidWorks, Inventor, Fusion, Parasolid, IGES, STL, OBJ, FBX, glTF/GLB, USD, and similar formats. Inspect actual tool support first, preserve the source, choose a verified conversion/render path, and deliver a reviewable video plus its editable project when possible. Animation duration is adjustable from 1 to 120 seconds.
---

# CAD Animation

Turn a user's CAD asset and visual description into a clear, compelling animation while preserving the engineering geometry and being honest about format and tool limitations. Use the actual installed CAD/rendering tools; this skill does not itself install a CAD application or make every format universally readable.

## Workflow

### 1. Resolve the brief and output

Inspect the user's files and description before choosing a pipeline. Use any supplied visual references, brand assets, or constraints. Confirm only decisions that materially affect the result; otherwise make sensible choices and state them.

Capture:

- Subject, intended audience, purpose, desired mood, and must-show details
- Requested animation beats (for example: hero reveal, orbit, section, exploded view, assembly sequence, mechanism motion, labels, or end card)
- Duration, aspect ratio, resolution, frame rate, output format, audio, and destination
- Whether the user needs an editable scene/project as well as a rendered video

Duration is adjustable from **1 through 120 seconds inclusive**. If the user asks for an animation "up to 120 seconds" but gives no exact duration, use 15 seconds by default; do not pad it to two minutes. If they specify an exact duration, build the timeline to that duration. Reject or clarify durations outside the supported range rather than silently changing them. For long renders, render in planned segments only when the chosen tools can preserve frame rate, color, and continuity, then verify the joined result.

Use MP4/H.264 as the default delivery format unless the user requests another supported format. When unspecified, use 1920x1080, 30 fps, and a 16:9 frame. Match a supplied platform requirement when present. Make audio optional and do not add unlicensed music or sound effects.

### 2. Identify and safely ingest the CAD source

Keep the original file unchanged. Work from a copy or a derived scene. Before conversion or rendering:

1. Identify the actual extension, file size, and whether the file opens with an available local CAD tool.
2. Check import warnings, units/scale, part versus assembly structure, component count, orientation, missing references, and any visible geometry defects.
3. Use a known dimension or authoritative drawing to check scale when one is available. Do not guess units or silently rescale.
4. Preserve assembly hierarchy, component identities, transforms, and relative placement where the source exposes them. Record losses caused by translation.
5. If the file contains confidential product data, use local/authorized tools. Do not upload it to a website or external conversion/rendering service without explaining the destination and getting the user's authorization.

### 3. Choose a format-aware import or conversion route

File extensions indicate likely formats, not guaranteed compatibility. Verify support in the installed application and version before using a route. Prefer an available native CAD application for assembly structure and a local neutral export for animation. Use only tools, licenses, and APIs that are actually available.

| Input family | Practical route and caveats |
| --- | --- |
| STEP/STP (`.step`, `.stp`) | Import in an available CAD system that supports the specific STEP schema. Preserve units and component structure; export a render-friendly format such as glTF/GLB, FBX, USD, or OBJ only if the application supports it. STEP often carries geometry without editable feature history; check whether PMI/assembly names survive translation. |
| eDrawings assembly (`.easm`) | Treat as a proprietary eDrawings visualization format, not a universal interchange/editable CAD format. Open/export only through an installed, licensed eDrawings/SolidWorks path that actually supports the file. If unavailable, ask for a supported source (for example, the native assembly or a neutral export); do not claim conversion succeeded or imply EASM is directly supported by Blender or another generic renderer. |
| Native CAD (`.sldprt`, `.sldasm`, `.f3d`, `.f3z`, `.ipt`, `.iam`, and similar) | Use the matching application when installed and authorized, then export a format accepted by the renderer. Check linked components, configurations, suppressed parts, appearances, and assembly hierarchy. |
| Neutral geometry (`.x_t`, `.x_b`, `.igs`, `.iges`) | Import using a verified CAD/mesh-capable tool. Check surface closure, scale, and component separation; neutral translation may lose feature history, metadata, or appearance. |
| Mesh/scene formats (`.stl`, `.obj`, `.fbx`, `.gltf`, `.glb`, `.usd`, `.usdz`, `.3mf`, and similar) | Use an installed renderer/editor that supports the exact variant. Check normals, scale, coordinate orientation, material/texture links, mesh density, and whether parts remain separately selectable. A single merged mesh may not support an exploded assembly animation. |
| 2D drawings (`.dwg`, `.dxf`, PDF, image) | Use as visual and dimensional references. Do not present an inferred 3D reconstruction as the supplied model. Request adequate views, dimensions, and missing geometry information before modeling critical features. |

If a direct import is unavailable, state the specific missing capability and request a local, authorized export or an alternative file. Do not change the source, invent an export route, install a proprietary application, or send files to a third party without authorization.

### 4. Translate the description into a storyboard

Create a concise, time-coded shot plan before substantial scene work. Allocate actual seconds that add up to the requested duration, leaving enough time to read labels and understand transitions. A typical short product sequence is:

1. Establishing reveal and silhouette
2. Hero camera move showing the complete product
3. One or more requested feature/detail views
4. Exploded or motion sequence, only when assembly/motion evidence supports it
5. Reassembly or final hero frame with optional restrained title/end card

Adapt or omit beats to follow the user's description rather than forcing this template. Use deliberate camera movement, readable framing, controlled lighting, material contrast, depth, and clean transitions to create polish. Avoid excessive motion, clutter, decorative effects that obscure the model, and text that is too small to read.

Map every requested claim, label, and animation to model evidence or user-provided information. Do not invent internal components, materials, dimensions, product performance, mechanism motion, or safety behavior. If an assembly sequence, cutaway, internal mechanism, or functional movement is not established by the model or description, ask a focused question or use nonfunctional camera/lighting animation instead. Label a stylized or conceptual visualization as such when it could be confused with verified operation.

### 5. Build the scene and animation

Use a capable installed CAD visualizer or 3D renderer, selecting the simplest reliable workflow that preserves the necessary structure. Blender is a reasonable local option when installed and when the model has been exported to a format it can import; it is not an assumed CAD converter.

- Preserve the source geometry and relative component placement. Apply presentation materials, lighting, and camera work in the scene, not by altering the source CAD.
- Keep components individually addressable when the shot plan calls for exploded motion, assembly order, or part callouts. If conversion merges parts, stop and choose another export or ask for an assembly-aware source.
- Create camera/object animation on the scene timeline in seconds, set the exact requested end time, and ensure the final shot settles before the last frame.
- For an exploded view, separate components along plausible assembly axes and keep the original position recoverable for reassembly. Do not imply an exploded view is a validated service or manufacturing sequence.
- For moving mechanisms, use user-supplied motion paths, verified CAD motion data, or motion explicitly established by the brief. Do not fabricate kinematics or claim clearance/function validation.
- Use restrained, legible callouts. Derive names and labels from reliable component metadata or supplied text; otherwise ask or omit them.
- Save the editable scene/project and required external assets in a clearly named output folder. Keep source assets referenced or copied only as needed and explain any dependencies.

### 6. Render, inspect, and deliver

Render a review preview first when practical. Inspect the beginning, key transitions, and ending for clipping, missing components, visual collisions, flicker, unreadable labels, bad scale, or discontinuities. Fix issues and render the final output.

Verify the delivered file with the available media inspection tools. Confirm that the file opens, the actual duration is within the requested 1–120 second range (and matches an exact requested duration within one frame where measurable), resolution and frame rate are correct, audio is present only when requested, and the final frame is complete. If an inspection tool is unavailable, say what was and was not verified; do not claim a render or validation that did not occur.

Deliver:

- Final video at an absolute path, with actual duration, resolution, frame rate, and format
- Editable scene/project and any necessary converted assets when supported
- A short note describing the visual treatment and any translation limitations
- A preview or contact sheet if one was created

If the source cannot be opened, the required software/license is missing, the model is incomplete, or a requested motion cannot be grounded in evidence, stop at the blocker, explain it plainly, and give the smallest practical next step. Do not substitute a generic animation and present it as an animation of the user's model.
