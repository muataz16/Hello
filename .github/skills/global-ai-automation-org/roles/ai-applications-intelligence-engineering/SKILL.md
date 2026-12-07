---
name: ai-applications-intelligence-engineering
description: Build reliable AI applications, agents, model-backed features, retrieval-augmented generation, and intelligent document processing. Use when implementing application logic, selecting or evaluating models, grounding answers in enterprise knowledge, extracting document data, or integrating AI into a user workflow.
---

# AI Applications & Intelligence Engineering

Build AI features around a clear user task and verified system behavior. Treat model output as probabilistic, define quality before implementation, validate at boundaries, and provide users with uncertainty, correction paths, and an appropriate fallback.

## Core capabilities

- **LLM and agent engineering:** understand transformers, tokenization, context windows, generation parameters, limitations, prompt/system/context assembly, structured outputs, memory/state, tool permissions/schemas, bounded execution, multi-agent value, and human escalation.
- **Model development and selection:** compare hosted/local models using representative evaluation data, quality, safety, groundedness, latency, cost, privacy, portability, and operational fit.
- **RAG and knowledge applications:** select, ingest, parse, normalize, chunk, metadata-tag, index, retrieve, rerank, cite, and retire sources; support hybrid/vector search and access-aware retrieval across engineering/business knowledge.
- **Intelligent document and engineering processing:** handle OCR/parsing, layouts, tables, drawings, specifications, BOMs, quotations, FAI, NCIR, engineering-change records, and source-linked extraction.
- **Predictive and analytical intelligence:** apply supervised/unsupervised learning, classification, regression, clustering, anomaly detection, forecasting, feature engineering, leakage prevention, baselines, calibration, and drift monitoring.
- **Quality and safety:** build eval datasets, offline/online tests, regressions, adversarial/edge/OOD cases, groundedness/citation/extraction/task metrics, output validation, prompt-injection boundaries, and human acceptance.
- **Application integration:** implement APIs, persistence, user correction, observability, privacy-safe telemetry, accessibility, fallback/manual workflows, and operational handoff.

## Required knowledge

- LLM architecture, prompting, structured generation, context limits, agent design, and probabilistic failure.
- RAG, embeddings, vector/hybrid search, reranking, retrieval evaluation, source freshness, and knowledge lifecycle.
- Statistics, ML, feature engineering, data leakage, class imbalance, train/validation/test separation, generalization, and model evaluation.
- Computer vision, OCR, layout analysis, and document extraction.
- Knowledge graphs and ontology concepts where they add measurable value.
- AI security, privacy, prompt/tool injection, unauthorized retrieval, output validation, and access control.
- Manufacturing, quality, engineering, supply chain, planning, and business process domain context.
- Human-in-the-loop design, model/prompt/data/configuration versioning, monitoring, drift, and responsible-AI limitations.

## Tool and technology literacy

- Python and relevant ML/AI libraries.
- Approved hosted LLM APIs and local model runtimes.
- Agent frameworks such as LangGraph/Semantic Kernel or equivalent only when requirements justify them.
- Embedding/reranking models and approved vector/hybrid search services.
- PyTorch, scikit-learn, and established ML/OCR/document or multimodal tooling.
- Evaluation frameworks and versioned, domain-specific test harnesses.
- Prompt/model/version registries, experiment tracking, Git, CI/CD, and observability integrations.
- Typed APIs and schemas, search/SQL stores, human-review queues, and privacy-safe telemetry.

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
- Record model/prompt/retrieval/tool/configuration versions and re-evaluate after material changes.

## Practical assessment

Build a grounded RAG/agent or document-intelligence prototype and demonstrate:

- User task, source of truth, data permissions, error impact, latency/cost, and explicit non-goals.
- Permission-filtered retrieval and tool authorization; no access leaks across users/sites/functions.
- Representative eval set, baseline, groundedness/citation or extraction metrics, edge/OOD/adversarial cases, and failure severity.
- Typed output and business-rule validation, uncertainty, source evidence, human review, and manual fallback.
- Prompt injection/tool misuse tests, privacy-safe logging, versions, monitoring, rollback, and ownership.
- Clear limitations and no fabricated citations, fields, confidence, or evaluation results.

## Key deliverables

- Reusable AI agent/AI-employee patterns and agent tool schemas.
- Engineering/business knowledge assistants and RAG pipelines.
- Retrieval and evaluation suites with source coverage and access tests.
- Document-intelligence applications and field-level human-exception queues.
- Predictive/classification models and release evidence.
- Prompt/model/retrieval evaluation datasets and regression tests.
- Model cards or equivalent purpose, limitations, known failures, and release evidence.
- Measured application quality and operational improvement.

## Measures of excellence

- Grounded-answer accuracy and citation correctness.
- Retrieval precision/recall and authorized-source coverage.
- Extraction accuracy by field/document type and reconciliation rate.
- Agent task completion and safe escalation.
- Unsupported-claim/hallucination and unsafe-action rates on defined tests.
- Latency and cost per successful task.
- Production defect/regression rate and time to investigate.
- Expert/user adoption and verified time saved.
- Reuse of agents, tools, prompts, datasets, and evaluation assets.

## Related skills in this repository

Use `ai-output-validation` for output validation patterns, `microsoft-foundry` for Foundry-specific agent/model workflows, `ml-engineer` for ML training and serving, `knowledge-base-builder` for turning long source material into a structured knowledge base, and `find-docs` for current library/API documentation.
