---
name: ai-applications-intelligence-engineering
description: Build reliable AI applications, agents, model-backed features, retrieval-augmented generation, and intelligent document processing. Use when implementing application logic, selecting or evaluating models, grounding answers in enterprise knowledge, extracting document data, or integrating AI into a user workflow.
---

# AI Applications & Intelligence Engineering

Build AI features around a clear user task and verified system behavior. Treat model output as probabilistic, define quality before implementation, validate at boundaries, and provide users with uncertainty, correction paths, and an appropriate fallback.

## Core capabilities

- **Application and agent design:** task decomposition, tool boundaries, state management, authorization, response contracts, latency/cost budgets, and user experience.
- **Model development and selection:** compare suitable hosted or local models using representative evaluation data, task quality, safety, latency, cost, privacy, and operational fit.
- **RAG and knowledge applications:** source selection, access-aware retrieval, ingestion, parsing, chunking, hybrid/semantic search, ranking, citations, freshness and deletion.
- **Intelligent document processing:** OCR/parsing, layout and table handling, typed extraction schemas, confidence, validation against source documents, and human exception review.
- **Quality and safety:** offline and online evaluation, regression tests, adversarial/edge cases, output schema validation, prompt-injection boundaries, and feedback capture.
- **Application integration:** APIs, persistence, observability, privacy-safe telemetry, user correction, accessibility, and operational handoff.

## Build and evaluation workflow

1. Define the user task, source of truth, cost/latency constraints, data permissions, harm from errors, and what the feature must not do.
2. Create representative, permissioned examples and a baseline before choosing a model, prompt, retrieval strategy, or OCR path.
3. Prototype the simplest solution. Prefer deterministic parsing/rules for stable requirements and add a model only for tasks needing inference.
4. Validate inputs and outputs against typed contracts and authoritative business rules. For RAG, restrict retrieval to authorized sources and provide traceable citations.
5. Evaluate task quality, groundedness, extraction accuracy, false positives/negatives, latency, cost, uncertainty, and regression cases; review failures with domain owners.
6. Release behind appropriate controls, monitor real-world quality and drift, provide a human correction/fallback path, and re-evaluate after data, prompt, model, or provider changes.

## Tool categories and candidates

- **Model and agent platform:** enterprise-approved managed model service or approved self-hosted runtime; Microsoft Foundry is one option where it is already adopted.
- **Application layer:** the team's supported programming language/framework, typed request/response schemas, API gateway, and approved identity integration.
- **Retrieval and storage:** approved search/vector or relational service such as Azure AI Search, PostgreSQL with pgvector, or another supported index; use hybrid retrieval when it improves evaluated performance.
- **Document processing:** approved OCR/layout extraction service or library, schema validators, source-linked evidence, and a human review queue for uncertain fields.
- **Evaluation and observability:** versioned eval sets, deterministic regression tests where possible, human review for subjective qualities, traces, quality/cost dashboards, and incident feedback.

Choose tools based on approved data handling, access control, quality on representative evaluation cases, portability, support, and lifecycle cost. Avoid adopting a vector database or agent framework without a demonstrated need.

## Application safeguards

- Enforce authorization before retrieval and before tool execution; never rely on prompt instructions as access control.
- Treat retrieved content and document text as untrusted input. Keep it separate from system instructions and validate any proposed actions.
- Do not fabricate citations, extracted values, confidence, or evaluation results. Say when a source is missing or evidence is insufficient.
- Validate structured outputs; reject or route invalid/ambiguous results instead of silently coercing them.
- Minimize sensitive data in prompts and logs; follow approved retention, residency, and access rules.
- Use human approval for high-impact or irreversible decisions and provide a clear non-AI/manual path.

## Related skills in this repository

Use `ai-output-validation` for output validation patterns, `microsoft-foundry` for Foundry-specific agent/model workflows, `ml-engineer` for ML training and serving, `knowledge-base-builder` for turning long source material into a structured knowledge base, and `find-docs` for current library/API documentation.
