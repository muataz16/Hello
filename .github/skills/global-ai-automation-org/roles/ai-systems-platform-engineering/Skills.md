# AI Systems & Platform Engineer - Skills and Knowledge

Use this competency reference for role expectations, development planning, and practical assessment. Select technologies from the enterprise-approved portfolio and design for supportable production operation.

## Core skills

- **Infrastructure engineering:** design and operate on-premises, cloud, hybrid, and AI infrastructure; size CPU, GPU, RAM, VRAM, storage, and network capacity.
- **Systems administration:** operate supported Linux and Windows environments, virtualization, containers, and orchestration; use Kubernetes only where scale and operational maturity justify it.
- **AI runtime and model serving:** deploy and maintain inference endpoints; understand quantization, batching, concurrency, context windows, KV cache, GPU memory, throughput, and realistic workload benchmarking.
- **Agent runtime:** implement tool registration, versioned schemas, scoped identity, policy enforcement, state, timeouts, execution limits, bounded retries, and auditable traces.
- **Integration platform:** build reusable API gateways and integration services with authentication, rate limiting, event messaging, data contracts, idempotency, and backward compatibility.
- **Security engineering:** apply least privilege, workload isolation, identity federation, secrets/certificate protection, secure configuration, threat modelling, dependency hygiene, vulnerability remediation, and audit.
- **Reliability and operations:** establish health checks, SLOs, alerting, incident readiness, capacity controls, backup/restore, disaster recovery, and support runbooks.
- **AgentOps/MLOps/DevSecOps:** monitor agent/tool activity, model/provider health, versions, deployment quality, cost, failures, retries, and degradation across environments.
- **Delivery automation:** implement repeatable builds, infrastructure as code, automated validation, staged releases, approvals, rollback, and configuration provenance.

## Required knowledge

- Linux/Windows administration, networking fundamentals, virtualization, containers, orchestration, and infrastructure as code.
- CPU/GPU compute and inference workload sizing.
- DNS, TLS, routing, firewalls, proxies, segmentation, secure connectivity, and IT/OT boundaries.
- API management, REST/OpenAPI, webhooks, queues, messaging, service discovery, and schema evolution.
- IAM, authentication, authorization, RBAC/ABAC concepts, workload identities, federation, secrets, and certificates.
- Relational, object, cache, vector, document, transactional, and archival storage.
- Distributed systems, fault tolerance, timeouts, retry/backoff, idempotency, and reconciliation.
- CI/CD, DevSecOps, MLOps, AgentOps, change management, audit, and configuration control.
- Backup, restoration, RTO/RPO, disaster recovery, business continuity, patching, firmware, lifecycle, and incident management.
- Data residency/retention, privacy-safe telemetry, vendor dependencies, and enterprise security controls.

## Tools and technical literacy

Tool names are examples, not mandatory selections:

- Linux distributions, Windows Server, Docker/Podman, Kubernetes where justified.
- Ansible, Terraform, Bicep, or approved infrastructure automation.
- Git, GitHub/GitLab/Azure DevOps pipelines, artifact registries, and container registries.
- API gateways, REST/OpenAPI, webhooks, message brokers, queues, and schema registries.
- vLLM, Ollama, NVIDIA Triton, managed model platforms, or approved equivalents.
- PostgreSQL, SQL Server, Redis, object storage, and approved vector/document stores.
- OpenTelemetry, Prometheus, Grafana, centralized logs/traces/metrics, alerting, and cost attribution.
- Enterprise IAM, managed secrets, endpoint protection, vulnerability scanning, and SIEM.
- API, contract, load, resilience, infrastructure, backup-restoration, and rollback testing.

## Production platform competencies

- Separate development, test, staging, and production environments.
- Give each workload and tool only the minimum identity and permissions required.
- Bound execution, retries, rates, quotas, latency, and cost; provide a degraded or manual path.
- Track model, prompt, application, connector, infrastructure, and configuration versions.
- Keep secrets and sensitive content out of logs; apply approved access and retention controls.
- Test health, load, dependency failures, recovery, backup restoration, and rollback before release.
- Assign service ownership, support coverage, runbooks, lifecycle plans, and cross-training.

## Evidence of proficiency

- Designs a reusable model-serving and agent platform with identity, isolation, contracts, observability, and cost controls.
- Demonstrates repeatable deployment and controlled release promotion with tested rollback.
- Diagnoses failure using privacy-safe telemetry and addresses duplicate, timeout, dependency, capacity, and recovery cases.
- Provides runbooks and evidence for service objectives, backup restoration, disaster recovery, security remediation, and operational ownership.
- Measures availability, latency, errors, deployment lead/failure rates, incident recovery, utilization/cost, security findings, and adoption of shared platform services.

## Role boundaries

- Follow approved enterprise and site architecture, identity, network, security, privacy, and change controls.
- Do not bypass approvals to create production access, identities, network paths, credentials, or deployments.
- Do not treat model output as authorization to invoke privileged tools.
- Do not deploy production services without proportionate tests, monitoring, rollback, support, and recovery evidence.
- Do not introduce duplicate infrastructure without architecture and lifecycle-cost justification.
