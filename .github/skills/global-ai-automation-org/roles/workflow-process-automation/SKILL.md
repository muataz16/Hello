---
name: workflow-process-automation
description: Design reliable business workflow and process automation across people, APIs, and enterprise systems. Use for process orchestration, approvals, task automation, exception handling, event-driven workflows, or closed-loop execution; keep actions bounded, auditable, and reversible.
---

# AI Workflow & Process Automation

Automate a well-understood process without hiding its decisions or failure modes. Make the process owner and system owners part of the design. Introduce AI only where it improves a defined step; keep deterministic rules for deterministic work and add human review where ambiguity or impact warrants it.

## Core capabilities

- **Process discovery:** map current/future state, roles, handoffs, wait states, exceptions, controls, volumes, and baseline cycle time/rework.
- **Workflow design:** model states, events, deadlines, dependencies, approvals, escalation, cancellation, and compensation for partial completion.
- **Integration:** use approved APIs, connectors, queues, and webhooks with versioned contracts, identity, validation, idempotency, rate limits, and audit events.
- **AI-assisted decisions:** define confidence handling, evidence display, deterministic validation, human review thresholds supplied by the process owner, and correction feedback.
- **Operational readiness:** provide dashboards, alerts, replay/reconciliation, support runbooks, service ownership, and safe manual procedures.
- **Value realization:** compare end-to-end outcomes with a baseline, including exception rate, touch time, completion rate, control performance, and operating cost.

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

## Related skills in this repository

Use `microsoft-foundry` for Foundry agent workflows, `ai-output-validation` for structured output checks, `api-security-testing` only for authorized API testing, and `data-engineer` for data movement or pipeline design beyond the workflow boundary.
