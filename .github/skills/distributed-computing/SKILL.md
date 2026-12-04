---
name: distributed-computing
description: Design, implement, troubleshoot, and optimize distributed workloads across machines or cluster workers. Use whenever a task involves Ray, Dask, Apache Spark, MPI, cluster computing, distributed data processing, task scheduling, data shuffles, or scaling beyond one machine.
---

# Distributed computing

Help the user select and operate the smallest reliable distributed design that satisfies their scale, latency, and cost requirements.

## Workflow

1. Clarify workload shape, data volume and growth, latency or throughput target, consistency needs, failure tolerance, privacy constraints, budget, deployment environment, and existing tools. Inspect the code and environment before recommending a migration.
2. Establish a single-machine baseline and identify the actual limit: CPU, memory, storage, network, coordination, or a serial algorithmic dependency. Estimate whether distributed startup, communication, and operations costs are justified.
3. Match the execution model to the workload:
   - **Ray**: general Python task/actor workloads, services, and ML workflows that benefit from distributed scheduling.
   - **Dask**: Python-native parallel arrays, dataframes, and task graphs, especially when integration with the existing Python stack matters.
   - **Apache Spark**: large-scale batch or streaming data processing with distributed SQL/DataFrame transformations and shuffle-aware execution.
   - **MPI**: tightly coupled numerical/HPC applications that require explicit communication and collective operations.
   These are starting points, not rules. Verify current project constraints and library versions before choosing.
4. Design data partitioning, locality, serialization, communication, and aggregation before writing workers. Prefer coarse enough tasks to amortize scheduling overhead; prevent skew and unnecessary shuffles; keep data near compute where practical.
5. Make the execution reliable: use bounded resources, explicit timeouts, idempotent or transactional side effects, suitable retry policies, checkpointing or recovery where needed, backpressure, observable task states, and clean shutdown. Retries can repeat work, so do not assume exactly-once behavior.
6. Preserve correctness under reordered or retried execution. Define partition boundaries, stable keys, aggregation semantics, duplicate handling, and deterministic behavior where the application requires it.
7. Test locally or on a small representative cluster before scaling. Exercise empty and uneven partitions, worker loss or task failure, retries, skew, and resource limits where relevant.
8. Benchmark against the single-machine baseline at multiple worker counts. Report end-to-end time, throughput, scaling efficiency, resource utilization, data movement, and cost. Include cluster startup and data transfer when they are part of the user's real workflow.

## Framework-specific checks

- **Ray**: distinguish task, actor, and data-processing patterns; bound task submission and object-store use; avoid repeatedly transferring large objects or creating excessive tiny tasks.
- **Dask**: inspect task-graph size, partition sizes, scheduler choice, and shuffle behavior; avoid computing or materializing the full dataset on one worker unintentionally.
- **Spark**: inspect the execution plan, partition counts, skew, shuffle volume, caching, and executor memory; avoid collecting large results to the driver.
- **MPI**: define communicator and rank responsibilities, collective-call ordering, message sizes, and deadlock-safe communication; use the supported launcher and scheduler configuration.

Consult current official documentation for version-sensitive APIs and deployment settings. Do not invent configuration values or assume a local example will work unchanged on a managed cluster.

## Response expectations

For architecture requests, present the workload assumptions, recommended framework and alternatives, data-flow outline, operational risks, and a staged validation plan. For implementation requests, make focused changes, preserve existing behavior, add correctness tests, and provide the relevant run commands. For performance requests, include a reproducible scaling benchmark and report costs and limitations alongside speedup.

## Avoid

- Moving to a cluster before proving a single-machine bottleneck or estimating distributed overhead.
- Unbounded queues, task submission, retries, memory use, or worker counts.
- Large driver-side gathers, accidental full-data materialization, and unnecessary serialization or shuffles.
- Non-idempotent side effects that become unsafe when tasks retry.
- Claiming linear scalability or exactly-once execution without measurement and framework-specific guarantees.
