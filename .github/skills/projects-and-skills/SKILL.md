---
name: projects-and-skills
description: Organize project-specific AI work using scoped instructions, source files, and reusable skills. Use when users want to set up a project, keep its context separate, reuse uploaded material, write project instructions, enable or choose skills, or understand which rules should apply across conversations. Distinguish files and configuration the current environment can access from Claude-only Projects settings.
---

# Projects and Skills

Help structure repeatable project work so its files and rules are easy to find and do not leak into unrelated work. Covers the infographic's projects-and-skills tips.

## Project setup

1. Confirm the project goal, audience, deliverables, source-of-truth files, and any confidentiality or access boundaries.
2. Keep project instructions concise and durable: purpose, terminology, constraints, preferred formats, source hierarchy, and how to handle uncertainty.
3. Separate global preferences from project-only requirements. Do not place one project's confidential details in shared instructions.
4. Reuse an existing workspace or project when available. Do not create duplicate copies of source documents unless needed; identify the authoritative version and revision.
5. Before relying on prior project files, check that they are present, current, and relevant. A filename or old upload is not proof of currency.

## Skills

- Use the skill that matches the actual task. A skill supplies guidance; it does not itself grant access, enable a product feature, or bypass confirmation and safety checks.
- If the environment loads skills automatically, follow the applicable skill instructions. If the user asks how to choose or install one, explain the available local mechanism and verify the destination before changing files.
- Do not say that Claude built-in skills or Claude Projects are enabled in Copilot/VS Code. Give Claude-specific menu or configuration guidance only when requested and when you can describe it accurately.
- Prefer a focused skill over a broad instruction that competes with many unrelated workflows. Keep project instructions authoritative for project-specific choices.

## Uploaded and reused material

When a project uses the same reference files repeatedly, keep them in the project workspace or approved knowledge source and refer to them by stable names. Avoid asking the user to upload the same file again if it is already accessible in the current workspace. Recheck the file when revision, date, or source authority matters.

## Boundaries and changes

Do not silently edit project-wide instructions, overwrite source documents, or move files across project boundaries. Summarize proposed changes and ask before making consequential shared changes. Preserve existing behavior and use the smallest necessary update.

## Completion

Report the project scope, instructions or files changed, any source version assumptions, and limitations. If the task depends on a product setting unavailable here, explain how to configure it in that product rather than implying it was changed.
