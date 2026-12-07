# AI Workflow & Process Automation Engineer - Skills and Knowledge

Use this competency reference for role expectations, development planning, and practical assessment. Automation must remain authorized, auditable, recoverable, and owned by the relevant process and system owners.

## Core skills

- **Data engineering:** design batch, micro-batch, streaming, and event-driven ingestion/transformation pipelines with validation, lineage, retries, and reconciliation.
- **Data architecture:** model schemas, keys, relationships, dimensions/facts, canonical structures, layered data products, incremental loads, CDC, deduplication, and late-arriving data.
- **Enterprise and industrial integration:** connect approved ERP, MES, QMS, PLM, WMS, SharePoint, databases, APIs, webhooks, queues, and scheduled interfaces.
- **Process discovery:** map current/future state, variants, roles, handoffs, wait states, controls, exceptions, volumes, and measurable baseline.
- **Workflow orchestration:** model states, events, deadlines, dependencies, approvals, escalation, cancellation, long-running work, and compensation for partial completion.
- **AI-assisted workflow:** validate model proposals with schemas, authorization, policies, deterministic business rules, evidence display, calibrated uncertainty, and human review.
- **Closed-loop execution:** maintain traceability from source event to recommendation, human approval, and final action; use transaction/correlation IDs, idempotency, rollback/compensation, and reconciliation.
- **Engineering operations:** test transformations and interfaces; detect schema drift; monitor freshness, completeness, accuracy, volume, latency, and failures; provide replay and support procedures.

## Required knowledge

- ETL/ELT, SQL, data modelling, schema contracts, data quality, metadata, lineage, master data, retention, and deletion.
- Streaming, event-driven systems, queues, workflow orchestration, APIs, webhooks, authentication, and enterprise integration patterns.
- ERP/MES/QMS/PLM/WMS concepts: production orders, BOMs, routings, inventory, quality records, planning, and traceability.
- BPM/workflow concepts, state machines, process mapping, exception handling, approvals, escalation, and service ownership.
- Transaction integrity, idempotency, deduplication, reconciliation, auditability, and failure recovery.
- Data governance and OT/IT boundaries, including formal authorization for machine-impacting actions.

## Tools and technical literacy

Choose approved technologies based on process complexity, scale, support, licensing, hosting, and data constraints:

- Python and SQL.
- Airflow, Dagster, Prefect, or approved ETL/ELT orchestration.
- Kafka, MQTT, RabbitMQ, or approved enterprise messaging.
- REST/OpenAPI, Postman, webhooks, approved connectors, and identity/secrets services.
- SQL, object, lakehouse, and warehouse platforms; dbt or equivalent transformations.
- Schema validation, data-quality tests, lineage/catalog, reconciliation, and event logs.
- Power Automate, Logic Apps, approved BPM/RPA, Temporal, Camunda, or other workflow engines where appropriate.
- Git, CI/CD, automated contract/workflow tests, observability, exception dashboards, and runbooks.

## Reliability and control practices

- Give every workflow a process owner, system owner, technical owner, explicit contract, and exception owner.
- Make repeated delivery safe through idempotency, deduplication, or explicit duplicate detection.
- Use bounded retries and backoff; route exhausted, ambiguous, or permission-denied cases to a visible queue.
- Test duplicate, late, invalid, timed-out, cancelled, partially completed, and replayed events.
- Use compensation where safe; otherwise stop at a safe checkpoint and describe manual recovery.
- Require approval for irreversible, external, financially binding, safety-relevant, or policy-sensitive actions.
- Record transitions, input references, decision rationale, action result, and human override without unnecessary sensitive content.

## Evidence of proficiency

- Builds an ingestion-to-workflow solution with contracts, quality checks, secure integration, approval gates, and audit trail.
- Demonstrates recovery and reconciliation for partial failure across enterprise systems.
- Provides manual fallback, exception ownership, replay/runbook, and operational handover.
- Measures freshness, completeness, accuracy, pipeline reliability, workflow completion, exceptions, transaction reconciliation, cycle time, and net benefit after review effort.
- Shows that AI contributes only where needed and deterministic rules remain responsible for deterministic requirements.

## Role boundaries

- Preserve source-system ownership and transaction integrity; do not use unsupported direct database writes.
- Do not execute unauthorized business, financial, safety-relevant, or machine-impacting actions.
- Treat model-generated outputs as proposals until validated against schema, authorization, policy, and business rules.
- Do not hide failures or claim benefits based only on automated steps or theoretical time savings.
