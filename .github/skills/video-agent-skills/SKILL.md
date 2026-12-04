---
name: video-agent-skills
description: Analyze local videos with Gemini for candid production feedback, factual timestamped descriptions, prompt reverse-engineering, or reference-versus-candidate recreation comparisons. Use when an agent needs to inspect what happens in a video, critique motion/design work, compare two videos scene by scene, or guide an iterative video recreation workflow.
---

# Video Agent Skills

## Requirements

- Make `GEMINI_API_KEY` or `GOOGLE_API_KEY` available in the environment or in `~/.config/video-agent-skills/.env`.
- Use paths to local, accessible video files.
- Tell the user that each supplied video is uploaded to Google Gemini and obtain approval when required.

Run the bundled binary at `{skill_dir}/bin/video-agent-skills` (`.exe` on Windows).

## Choose a command

Use `feedback` for production critique:

```bash
{skill_dir}/bin/video-agent-skills feedback \
  -video "{video_path}" \
  -tone harsh
```

Use `describe` for factual, timestamped observation without critique:

```bash
{skill_dir}/bin/video-agent-skills describe \
  -video "{video_path}" \
  -format text
```

Use `compare` when recreating a reference video. Pass the original as `-reference` and the new render as `-candidate`:

```bash
{skill_dir}/bin/video-agent-skills compare \
  -reference "{reference_path}" \
  -candidate "{candidate_path}" \
  -format json
```

Use `reverse` to infer the likely generation prompt:

```bash
{skill_dir}/bin/video-agent-skills reverse \
  -video "{video_path}"
```

## Options

- Use `-prompt` only when the user provides custom guidance or the default task needs narrowing.
- Use `-format text|json` with `describe` and `compare`; prefer JSON for automated iteration loops.
- Use `-tone nice|normal|harsh|super-harsh` only with `feedback`.
- Use `-model` or `-api-key` only when the user explicitly specifies an override.

## Recreation loop

1. Run `describe` on the reference to establish its timestamped scene structure.
2. Render the candidate through the user's authorized production pipeline.
3. Run `compare` with the reference and candidate.
4. Apply the highest-priority observed differences, rerender, and compare again.
5. Keep observation separate from critique; do not treat uncertain model inferences as facts.

## Output handling

Return text output directly. For JSON, preserve the structure and use `priority_fixes` in order. Surface missing-key, file, upload, and model errors without hiding their cause.
