---
name: ai-systems-platform-engineering
description: Design and operate the shared AI systems platform, agent infrastructure, integrations, deployment, security, reliability, and orchestration. Use when building agent runtimes, AI service foundations, identity and tool access, CI/CD, observability, API integration, or platform standards for multiple AI applications.
---

# AI Systems & Platform Engineering

Own the reusable foundations that let AI applications and automation ship and operate safely. Provide paved paths and well-defined interfaces rather than one-off infrastructure. Align platform choices with approved enterprise architecture and involve security, privacy, and operations owners where required.

## Core capabilities

- **Platform architecture:** service boundaries, tenancy/isolation, environments, configuration, approved model/service access, quotas, and lifecycle.
- **Agent and tool runtime:** tool registration, schemas, scoped identity, policy enforcement, execution limits, timeouts, state, retries, and auditable traces.
- **Integration engineering:** versioned APIs and events, authentication, rate limiting, data contracts, idempotency, and backward compatibility.
- **Delivery engineering:** repeatable builds, automated checks, infrastructure-as-code, artifact/container registry, staged deployment, approvals, rollback, and environment parity.
- **Security and reliability:** least privilege, secret management, dependency and image hygiene, threat modeling, resilience testing, SLOs, backup/recovery, and incident readiness.
- **Operations:** structured logs, traces and metrics; model/provider latency and error monitoring; cost/usage attribution; capacity and change management.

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

## Measures and boundaries

Track service availability, latency, error and retry rates, deployment lead time/failure rate, security findings, tool authorization failures, cost per workload, and consumer adoption against agreed targets. Never bypass approvals to create production identities, access, network paths, or deployments. Do not treat a model response as a trusted instruction to invoke a privileged tool.

## Related skills in this repository

Use `microsoft-foundry` for Foundry-specific implementation, `ai-output-validation` for validating structured model outputs, `api-security-testing` only for authorized API testing, and `distributed-computing` when workloads require multi-node execution.
