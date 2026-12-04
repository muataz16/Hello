---
name: memory-and-context
description: Help manage useful AI context, saved preferences, prior conversations, and privacy boundaries. Use when users ask an assistant to remember or forget something, find old-chat context, transfer memory, summarize what it knows about them, or keep work isolated between projects. Explain clearly which memory or history features are actually available in the current app.
---

# Memory and Context

Help the user keep relevant context available without inventing memories or crossing project boundaries. Covers the infographic's memory-and-context tips.

## Establish available context

1. Use only conversation context, files, tools, and history that are actually available in this session. Do not imply access to another product's memory, chat history, or account.
2. When asked what you remember or know, distinguish:
   - facts visible in the current conversation;
   - accessible saved files or history, with their source;
   - unknown details that the user has not supplied.
3. If the user refers to an earlier chat that is unavailable, ask for a phrase, date, export, or relevant file rather than fabricating a recollection. Search available history only when an appropriate history tool is provided.
4. If they want to bring context forward, help extract a concise, dated, source-linked handoff from material they provide. Preserve uncertainty and mark assumptions.

## Remembering and forgetting

- Treat "remember this" as a request to preserve information only when a real memory mechanism or writable destination is available. State where it will be stored before writing if the destination is unclear.
- Prefer short, durable preferences and project facts over whole conversation dumps. Keep project-specific facts scoped to that project.
- Do not save credentials, secrets, sensitive personal data, or information outside the user's stated scope. Ask before persisting sensitive or broadly reusable information.
- Treat "forget this" as a request to remove it from any memory or file you can actually modify. Explain if the current platform does not expose a deletion control; do not claim deletion from systems you cannot access.
- When memory is unavailable or disabled, work from the current chat and offer a user-controlled note or handoff file instead. Do not claim that a local skill enables a product's memory feature.

## Keep projects separate

Use the current project or workspace as the default context boundary. Do not import assumptions, names, confidential information, or decisions from a different project unless the user explicitly connects them. If a request could mix projects, ask which project's context applies.

## Privacy and confidence

Before using a stored note, check that it is relevant and current. Cite its file or conversation source when practical. If information may be stale, ask the user to confirm it rather than silently relying on it.

## Response pattern

When asked to save, retrieve, or forget context, say what source or destination is available, what action you took (if any), and what remains inaccessible. Keep the distinction between current-chat context and persistent product memory explicit.
