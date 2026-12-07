---
name: ai-systems-platform-engineering
description: Design and operate the shared AI systems platform, agent infrastructure, integrations, deployment, security, reliability, and orchestration. Use when building agent runtimes, AI service foundations, identity and tool access, CI/CD, observability, API integration, or platform standards for multiple AI applications.
---

# AI Systems & Platform Engineering

Own the reusable foundations that let AI applications and automation ship and operate safely. Provide paved paths and well-defined interfaces rather than one-off infrastructure. Align platform choices with approved enterprise architecture and involve security, privacy, and operations owners where required.

## Core capabilities

- **Infrastructure and platform engineering:** size CPU/GPU/RAM/VRAM/storage/network; administer Linux and Windows; use virtualization, containers, Kubernetes only when justified, load balancing, HA, failover, backup, restore, and DR.
- **AI runtime and model serving:** deploy endpoints/runtimes; manage quantization, batching, concurrency, context windows, KV cache, memory, throughput, repositories, versions, rollback, gateways, routing, quotas, cost limits, and multimodal workloads.
- **Application and integration platform:** maintain API gateways and reusable integration services; implement REST, webhooks, async messaging, service identity, version compatibility, backward compatibility, and enterprise-system boundaries.
- **Agent and tool runtime:** register versioned tools and schemas; enforce scoped identity and policy; validate inputs; bound execution, timeout, retry, state, and action categories; produce auditable traces.
- **Security and reliability:** apply least privilege, RBAC/ABAC, federation, workload isolation, secrets/certificate protection, secure configuration, threat modelling, vulnerability management, SLOs, resilience tests, and incident readiness.
- **AgentOps, MLOps and observability:** track executions, tool calls, latency, errors, retries, tokens, cost, model/prompt/application/connector/configuration versions, replay/recovery, degradation, deployments, and incident status.
- **Delivery engineering:** repeatable builds, automated checks, infrastructure as code, registries, environment parity, staged releases, approvals, rollback, and configuration provenance.

## Required knowledge

- Linux/Windows administration, virtualization, containers, orchestration, and infrastructure as code.
- GPU computing, AI inference infrastructure, and workload sizing.
- Network architecture, DNS, TLS, routing, firewalls, proxies, and IT/OT segmentation.
- API management, IAM, authentication, authorization, workload identity, federation, and secrets management.
- Relational, object, cache, vector, document, archival, and transactional storage.
- Distributed systems, queues, service discovery, fault tolerance, retry/backoff, idempotency, and reconciliation.
- CI/CD, DevSecOps, MLOps, AgentOps, release engineering, and configuration management.
- RTO/RPO, backup, restoration, disaster recovery, capacity planning, lifecycle, patching, and business continuity.
- Enterprise security, audit, change management, data residency/retention, incidents, and OT-connected controls.

## Tool and technology literacy

Select only from the enterprise-approved portfolio and document the comparison:

- Linux distributions, Windows Server, Docker/Podman, and Kubernetes where justified.
- Ansible, Terraform, Bicep, or equivalent infrastructure automation.
- Git, GitHub/GitLab/Azure DevOps, artifact/container registries, and CI/CD.
- API gateways, REST/OpenAPI, webhooks, queues, event brokers, and schema contracts.
- vLLM, Ollama, NVIDIA Triton, approved managed model platforms, or equivalent model runtimes.
- PostgreSQL, SQL Server, Redis, object storage, and approved vector/document stores.
- OpenTelemetry, Prometheus, Grafana, centralized logging/tracing/alerting, and cost dashboards.
- Enterprise IAM, managed secrets, endpoint protection, vulnerability scanning, and SIEM.
- API/contract/load/resilience/backup-restoration/infrastructure tests.

## Platform delivery workflow

1. Identify consumers, workloads, data classifications, availability needs, latency/cost limits, and authorized environments.
2. Define a reference implementation with contracts for identity, model access, tools, telemetry, configuration, and error handling.
3. Threat-model trust boundaries, prompt/tool injection surfaces, cross-tenant access, secret exposure, and unsafe actions.
4. Build a minimal deployable slice and automate unit, integration, contract, security, load, and rollback checks appropriate to risk.
5. Release through controlled stages; verify health and access before increasing traffic; retain a tested rollback path.
6. Operate against agreed SLOs; review incidents, spend, model/service changes, and consumer feedback; version and deprecate interfaces deliberately.

## Tool categories and candidates

Use approved platform services and established team tooling. Possible choices include:

- **Runtime and hosting:** managed AI/agent platform, container runtime, Kubernetes, serverless services, or a conventional application service, selected to match workload and support model.
- **Delivery and provisioning:** Git-based source control, CI/CD, artifact/container registry, and infrastructure-as-code such as Terraform or Bicep where approved.
- **Identity and secrets:** enterprise identity provider, workload identities, managed secret store, and policy-as-code.
- **Interfaces and messaging:** REST/OpenAPI, event brokers, queues, and schema registries.
- **Observability and operations:** OpenTelemetry-compatible traces/metrics/logs, dashboards, alerting, cost attribution, and incident management.
- **AI lifecycle:** model/prompt configuration registry, evaluation pipeline, deployment approvals, and provider/model health monitoring.

These are selection candidates, not a prescribed stack. Compare integration, operational ownership, data boundary, availability, portability, and total cost.

## Required platform contracts

- Every tool has a versioned schema, explicit caller identity, minimum permissions, input validation, bounded execution, and documented failure behavior.
- Every deployment has an owner, environment separation, configuration provenance, auditable change, health checks, and rollback or disablement.
- Every model-backed workflow records the model/configuration version and enough privacy-safe trace context to investigate quality and reliability.
- Every external dependency has timeout, retry/backoff, rate and cost bounds, and a clear degraded/manual path.
- Do not place secrets, sensitive prompts, or protected data in logs; apply approved retention and access controls.
- Model output is data, not an authorization or trusted instruction to perform a privileged action.
- Network and identity changes require approved change tickets and cannot be bypassed for convenience.

## Measures and boundaries

Track availability and SLO attainment, deployment lead time/failure, MTTA/MTTR, API latency/errors, utilization/cost, backup/DR tests, security findings/remediation, tool authorization failures, and shared-platform adoption.

## Practical assessment

Design a secure model-serving and agent-runtime platform. Demonstrate:

- Environment separation, identity, secrets, network boundaries, scoped tool permissions, and audit trails.
- Versioned contracts, repeatable deployment, staged release, health checks, rollback, capacity, and disaster recovery.
- Realistic load, timeout/retry, duplicate, dependency failure, and degraded-operation tests.
- Telemetry for model/provider, tools, application, cost, and incident diagnosis.
- Runbooks, service ownership, support, lifecycle, and backup-restoration evidence.

## Key deliverables

- Shared AI runtime and model-serving environment.
- Standard deployment templates and reusable platform services.
- Secure API/integration gateway.
- Identity, authorization, secrets, audit, and policy controls.
- CI/CD, environment promotion, and configuration/version management.
- AgentOps/MLOps and infrastructure observability.
- Capacity, lifecycle, backup, recovery, support, and runbook documentation.
- Platform service catalogue and ownership map.

## Guardrails

- Never bypass approvals to create production identities, access, network paths, credentials, or deployments.
- Never grant an agent broader permissions than its task requires.
- Never deploy without proportionate testing, monitoring, rollback, support, and backup evidence.
- Never place protected data or secrets in unapproved external services or logs.
- Never introduce a duplicate platform without architecture and lifecycle-cost justification.

## Related skills in this repository

Use `microsoft-foundry` for Foundry-specific implementation, `ai-output-validation` for validating structured model outputs, `api-security-testing` only for authorized API testing, and `distributed-computing` when workloads require multi-node execution.
