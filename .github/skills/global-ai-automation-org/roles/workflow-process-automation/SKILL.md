---
name: workflow-process-automation
description: Design reliable business workflow and process automation across people, APIs, and enterprise systems. Use for process orchestration, approvals, task automation, exception handling, event-driven workflows, or closed-loop execution; keep actions bounded, auditable, and reversible.
---

# AI Workflow & Process Automation

Automate a well-understood process without hiding its decisions or failure modes. Make the process owner and system owners part of the design. Introduce AI only where it improves a defined step; keep deterministic rules for deterministic work and add human review where ambiguity or impact warrants it.

## Core capabilities

- **Data engineering and architecture:** ingest and transform batch, micro-batch, streaming, and event data; build Bronze/Silver/Gold or equivalent layered products; model keys, dimensions, facts, schemas, incremental loads, CDC, deduplication, late data, lineage, and reconciliation.
- **Enterprise and industrial integration:** integrate ERP, MES, QMS, PLM, WMS, SharePoint, databases, APIs, webhooks, queues, and scheduled interfaces while preserving source ownership and transaction integrity.
- **Process discovery and workflow design:** map current/future state, roles, handoffs, wait states, variants, controls, volumes, and baseline cycle/rework; model states, events, deadlines, dependencies, approvals, escalation, cancellation, and compensation.
- **AI-assisted decisions:** apply deterministic rules first; define evidence display, validation, confidence handling only if calibrated, human review thresholds from the process owner, and correction feedback.
- **Closed-loop execution:** translate approved decisions into bounded actions with source-event-to-recommendation-to-approval-to-action traceability, transaction/correlation IDs, duplicate prevention, idempotency, rollback/compensation, and reconciliation.
- **Engineering quality and operations:** test transformations/interfaces/workflows, detect schema drift, monitor freshness/completeness/accuracy/latency, handle dead letters/replay, and maintain runbooks and ownership.

## Required knowledge

- Data engineering, ETL/ELT, dimensional modelling, SQL, schema contracts, metadata, lineage, master data, and data quality.
- Streaming, event-driven systems, message queues, orchestration, APIs, webhooks, enterprise integration patterns, and authentication.
- ERP/MES/QMS/PLM/WMS process concepts: production orders, BOM/routing, inventory, quality, planning, traceability, and transactions.
- Workflow/BPM concepts, process mapping, exception ownership, state machines, approvals, and service-level handling.
- Data governance, retention, deletion, reconciliation, transaction integrity, and auditability.
- OT/IT boundaries and formal authorization for machine-impacting actions.

## Tool and technology literacy

- Python and SQL.
- Airflow, Dagster, Prefect, or an approved equivalent for ETL/ELT/orchestration.
- Kafka, MQTT, RabbitMQ, or an approved enterprise messaging service.
- REST/OpenAPI, Postman, webhooks, approved connectors, and identity/secrets services.
- SQL/object/lakehouse/warehouse platforms, dbt or equivalent, schema and data-quality tests.
- Power Automate, Logic Apps, BPM/RPA engines, or code-first workflow platforms when approved.
- Source control, CI/CD, test harnesses, logging, observability, process/benefit dashboards, and runbooks.

## Workflow design sequence

1. Interview the process owner and operators; capture actual process variants and failure cases, not only the ideal path.
2. Measure the baseline and identify policy/quality issues that should be corrected before automation.
3. Define workflow states, responsible actors, input/output contracts, authorization boundaries, audit needs, and explicit exception ownership.
4. Choose orchestration and integration tools based on scale, connector support, hosting/data constraints, reliability, licensing, and maintainers.
5. Test duplicate events, partial failure, late/invalid data, timeouts, retries, cancellation, permission denial, and recovery.
6. Pilot in a limited scope with human review; compare outcomes to baseline; expand only after process-owner and system-owner approval.

## Tool categories and candidates

- **Low-code orchestration:** Microsoft Power Automate or Logic Apps when tenant controls, approved connectors, licensing, and support fit.
- **Code-first orchestration:** Temporal, Camunda, or another approved workflow engine when durable state, complex branching, or application-level control is required.
- **Integration:** APIs (REST/OpenAPI), message queues/event brokers, webhooks, approved connectors, and secrets/identity services.
- **Process analysis:** BPMN diagrams, process maps, event logs, queue/exception dashboards, and an agreed benefits ledger.
- **Testing and operations:** contract tests, workflow simulation, audit/replay, idempotency checks, alerting, runbooks, and controlled release pipelines.

These products are candidates only. Do not select one before confirming enterprise approval and operational ownership.

## Reliability and control requirements

- Make repeated delivery safe through idempotency, deduplication, or explicit duplicate detection.
- Use bounded retries and backoff; route exhausted or ambiguous cases to a visible exception queue with an owner.
- Use compensating actions where possible; otherwise stop at a safe checkpoint and describe the manual recovery.
- Require approval before irreversible, external, financially binding, safety-relevant, or policy-sensitive actions.
- Record who/what initiated each transition, relevant input references, decision rationale, action result, and human override without logging unnecessary sensitive content.
- Treat model-generated outputs as proposals until schema, authorization, policy and business validation succeeds.
- Prevent silent inconsistent records by failing visibly and reconciling partial completion.

## Practical assessment

Build an ingestion-to-workflow pipeline. Demonstrate:

- Process and system owner, baseline, scope, data contract, and acceptance criteria.
- Schema/data/API validation, access, idempotency, approval gates, and audit evidence.
- Duplicate, late, invalid, timeout, retry, partial-failure, permission-denied, cancellation, and replay tests.
- Exception queue, manual recovery, compensation/rollback, and reconciliation.
- Monitored freshness/completeness/accuracy and end-to-end cycle/exception measures.

## Key deliverables

- Governed ingestion and transformation pipelines.
- Data contracts, canonical structures, schemas, and reusable integration connectors.
- Data-quality, lineage, reconciliation, and schema-change controls.
- Event-driven/scheduled workflow services and exception-management patterns.
- Controlled enterprise-system integrations and closed-loop execution.
- Audit trails, monitoring, replay/runbooks, support ownership, and technical documentation.

## Measures of excellence

- Data freshness, completeness, accuracy, and availability.
- Pipeline success and mean recovery time.
- Workflow completion and exception rates.
- End-to-end cycle time and verified touch-time reduction.
- Transaction reconciliation accuracy and duplicate/late-data handling.
- Automated quality/lineage coverage and reusable connector/workflow adoption.
- Net hours saved after accounting for exceptions, review, and operating effort.

## Related skills in this repository

Use `microsoft-foundry` for Foundry agent workflows, `ai-output-validation` for structured output checks, `api-security-testing` only for authorized API testing, and `data-engineer` for data movement or pipeline design beyond the workflow boundary.
