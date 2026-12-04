# Copilot Instructions

## Repository purpose

This repository is a catalog of reusable AI-engineering skills. It is not an
application repository.

## Skill work

- Read the target skill's `SKILL.md` before using or modifying it.
- Keep each skill modular and place supporting scripts, references, templates,
  assets, and tests with that skill.
- Preserve YAML frontmatter fields and existing directory structure.
- Use process or domain-specific criteria only when the user supplies them or
  they come from an authoritative, traceable source.
- Do not present model observations as engineering certification or manufacturing
  approval.
- Do not execute skill scripts that access credentials, networks, or external
  services without explaining the prerequisite and confirming authorization.

## CAD and STEP/STP work

- Preserve source STEP/STP files unchanged.
- Separate measured facts, assumptions, calculations, and recommendations.
- Use exact CAD measurements rather than scaled screenshots.
- Mark unknown criteria as `Not assessed`, with the required missing input.
- Verify STEP PMI and tolerances against the controlled drawing or master model
  when consequential.
- For local SolidWorks operations, use the SolidWorks MCP guidance and bind
  existing documents before writes.

## Repository changes

- Prefer the smallest focused change.
- Update directly related documentation.
- Add or update eval cases for new or materially changed skill behavior.
- Run the skill validator after editing skill packages.
- Do not add a package dependency unless it is required by the skill or validation.
