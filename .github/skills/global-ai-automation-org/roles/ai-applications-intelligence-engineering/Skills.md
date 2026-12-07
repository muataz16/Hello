# AI Applications & Intelligence Engineer - Skills and Knowledge

Use this competency reference for role expectations, development planning, and practical assessment. Build AI features around validated user needs, approved data, measurable quality, and safe operational behavior.

## Core skills

- **LLM and agent engineering:** design task decomposition, prompts, context assembly, structured outputs, state/memory, scoped tools, bounded execution, and human escalation.
- **Model selection and application design:** compare hosted and local models against representative task quality, safety, privacy, latency, cost, portability, and support requirements.
- **RAG and knowledge systems:** ingest, parse, normalize, chunk, tag, index, retrieve, rerank, cite, and retire authorized sources; evaluate retrieval quality and freshness.
- **Predictive and analytical intelligence:** apply classification, regression, clustering, anomaly detection, forecasting, feature engineering, baseline selection, and drift monitoring.
- **Document and engineering intelligence:** process OCR, layouts, tables, drawings, specifications, BOMs, quotations, FAI, NCIR, and engineering-change records with source-linked evidence.
- **Evaluation and responsible AI:** construct representative datasets and regressions; test groundedness, citation correctness, extraction accuracy, task success, uncertainty, adversarial cases, and failure severity.
- **Application integration:** implement typed APIs, persistence, observability, privacy-safe telemetry, user correction, accessibility, human-review queues, and manual fallback.
- **Production lifecycle:** version models, prompts, retrieval settings, tools, and configuration; monitor quality and re-evaluate after material changes.

## Required knowledge

- LLM architecture, tokenization, context limits, generation parameters, structured generation, and probabilistic failure modes.
- RAG, embeddings, vector and hybrid search, reranking, access-aware retrieval, citations, source freshness, and knowledge lifecycle.
- Statistics and ML: leakage, class imbalance, train/validation/test separation, generalization, calibration, and evaluation metrics.
- OCR, computer vision concepts, layout analysis, information extraction, and document evidence traceability.
- Knowledge graphs and ontology concepts where they provide measurable value.
- AI security and privacy, prompt/tool injection, retrieval authorization, output validation, and data access controls.
- Manufacturing, quality, engineering, supply chain, planning, and process context relevant to target users.
- Human-in-the-loop design, model lifecycle, versioning, drift, responsible AI, and limitations communication.

## Tools and technical literacy

Select tools according to approved data handling, measured quality, portability, support, and lifecycle cost:

- Python and relevant AI/ML libraries.
- Approved hosted LLM APIs and local model runtimes.
- Agent frameworks such as LangGraph or Semantic Kernel only where requirements justify them.
- Embedding/reranking models and approved vector or hybrid-search services.
- PyTorch, scikit-learn, OCR/document processing, and multimodal tooling.
- Typed APIs/schemas, application frameworks, SQL/search stores, and identity integrations.
- Versioned evaluation harnesses, experiment tracking, prompt/model registries, Git, CI/CD, and observability.
- Source-linked evidence, human-review queues, regression datasets, and privacy-safe quality/cost dashboards.

## Quality and safety practices

- Define the user task, source of truth, data permissions, harm from errors, cost/latency constraints, and explicit non-goals.
- Create permissioned representative examples and a baseline before selecting or tuning models and retrieval.
- Prefer deterministic parsing and rules for stable requirements; add model inference only where needed.
- Enforce authorization before retrieval and tool execution; never rely on prompt instructions for access control.
- Treat retrieved content and document text as untrusted input.
- Validate structured outputs and business rules; route invalid or ambiguous results for review instead of silently coercing them.
- Track citation correctness, retrieval quality, extraction quality, false positives/negatives, latency, cost, and uncertainty.
- Provide human approval for consequential or irreversible outcomes and a clear non-AI fallback.

## Evidence of proficiency

- Builds and evaluates a grounded RAG/agent, predictive model, or document-intelligence feature with permissioned data.
- Demonstrates source-level citations or field-level extraction evidence, typed validation, access isolation, and human escalation.
- Tests prompt injection, conflicting/missing sources, ambiguity, edge/OOD cases, regression, and failure severity.
- Documents intended use, limitations, versions, monitoring, ownership, rollback, and change/re-evaluation triggers.
- Measures grounded answer accuracy, citation correctness, retrieval precision/recall, extraction accuracy, safe escalation, task success, cost/latency, defects, adoption, and verified time saved.

## Role boundaries

- Do not fabricate citations, extracted values, confidence, or evaluation results; disclose missing evidence and uncertainty.
- Do not expose restricted documents through retrieval or logs.
- Do not treat model output as authorization for consequential tool execution.
- Do not claim performance based only on a benchmark or unrepresentative demo data.
- Escalate high-impact or irreversible decisions for authorized human review.
