---
name: global-ai-automation-org
description: Coordinate Global AI and Automation work across strategy, platform engineering, industrial intelligence, workflow automation, and AI applications. Use when shaping the AI operating model, assigning cross-functional AI work, defining shared architecture and standards, or coordinating the five roles in the Global AI & Automation organization.
---

# Global AI & Automation Organization

Use this skill to coordinate the team represented in the org chart. The organization is led by Dr. Muataz, Global RES AI & Automation Lead, with four engineering roles. Treat the role skills in `roles/` as detailed playbooks; this skill establishes shared boundaries and routes work to the right owner.

## Team map

| Owner | Role | Primary ownership |
|---|---|---|
| Dr. Muataz | Global AI & Automation Lead | Strategy, solution architecture, technology intelligence, governance, portfolio and value realization |
| Thanesh | AI System Engineer | Agent infrastructure, integration, deployment, security and orchestration platform |
| Dini | AI IIoT & Vision Engineer | Industrial connectivity, industrial data acquisition, computer vision and edge intelligence |
| Raaga | AI Automation Engineer | Process orchestration, system workflows, task automation and approved closed-loop execution |
| Beatrice | AI Engineer | AI applications, agents, model development, RAG, intelligent document processing and application logic |

## Route work by primary owner

- **Strategy, investment choices, enterprise standards, portfolio prioritization, or value realization:** Dr. Muataz.
- **Shared agent runtime, identity, APIs, deployment, observability, CI/CD, or platform reliability:** Thanesh.
- **Machine/line data, OT connectivity, edge inference, inspection vision, or industrial computer vision:** Dini.
- **Cross-system business process, approvals, orchestration, exception handling, or task automation:** Raaga.
- **User-facing AI feature, model behavior, retrieval, document understanding, or agent logic:** Beatrice.
- **Work spanning roles:** identify one accountable owner, list contributors, agree interfaces and decision gates, and use the relevant role skills. Do not treat role boundaries as permission to bypass required business, IT, OT, privacy, safety, or security approvals.

## Shared delivery sequence

1. **Frame the outcome.** Name the user or operational problem, baseline, desired measurable benefit, scope, process owner, and constraints. Separate evidence from assumptions.
2. **Check suitability.** Compare AI and automation with simpler options. Define a manual fallback and a way to stop or reverse the change.
3. **Map data and risk.** Identify data sources, quality, sensitivity, residency, retention, access, human impact, and operational or safety consequences. Escalate unknowns to the accountable owners.
4. **Design the seams.** Agree interfaces, identity, data contracts, error behavior, audit events, service ownership, and handoffs before parallel implementation.
5. **Prove before scaling.** Use representative, permissioned data; define functional and non-functional acceptance criteria; test failure and recovery paths; obtain appropriate human review.
6. **Operate and learn.** Assign an owner, monitor quality, latency, cost, adoption, exceptions and incidents, and review realized value against the baseline. Reassess when data, models, vendors, or processes change.

## Shared engineering principles

- Prefer the smallest viable architecture that meets documented needs; keep model and vendor choices replaceable where practical.
- Apply least privilege, approved data access, secrets management, encryption, change control, and auditable operations using the organization's established controls.
- Treat retrieved documents, connected systems, model outputs, and sensor inputs as untrusted until validated for the intended use.
- Define measurable evaluation criteria before choosing or tuning a model. Test representative cases, edge cases, uncertainty, failure modes, and regressions.
- Keep human approval in consequential, safety-sensitive, externally binding, or poorly understood actions. Do not enable direct machine-control writes or production changes without explicit authorization and safeguards.
- Design idempotent operations, bounded retries, timeouts, dead-letter or exception handling, rollback, and a visible manual path.
- Track total cost and operational burden alongside quality and benefit. Do not claim value without a baseline and evidence.

## Shared tools and artifacts

Choose tools from enterprise-approved products and existing platform capabilities. Examples below are categories and candidate products, not mandates.

| Need | Useful tools or artifacts |
|---|---|
| Work intake and portfolio | Use-case register, value hypothesis, risk tier, owner, baseline and decision log; approved portfolio/work-tracking system |
| Architecture and contracts | Context/container diagrams, data-flow maps, API schemas, event contracts, architecture decision records |
| Delivery and operations | Source control, CI/CD, infrastructure-as-code, model/prompt evaluation, deployment approvals, telemetry, incident and change records |
| Data and AI quality | Data catalog and lineage, dataset/version records, evaluation sets, quality dashboards, drift and exception reports |
| Governance | Privacy/security/safety reviews, access register, model/system card, human-oversight plan, audit trail, retirement plan |

## Completion checklist

Before calling a cross-role initiative ready, confirm that it has:

- A named business/process owner and engineering owner.
- A measurable baseline, target, acceptance criteria, and post-launch value review.
- Approved data and system access, with privacy, security, and (where relevant) OT/safety review.
- A documented architecture and role handoffs.
- Evaluation evidence and operational monitoring for expected failure modes.
- Human oversight, fallback, rollback, support ownership, and a change/reassessment trigger.

## Role playbooks

- `roles/dr-muataz-global-ai-automation-lead/SKILL.md`
- `roles/ai-systems-platform-engineering/SKILL.md`
- `roles/industrial-intelligence-vision-engineering/SKILL.md`
- `roles/workflow-process-automation/SKILL.md`
- `roles/ai-applications-intelligence-engineering/SKILL.md`
