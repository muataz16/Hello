---
name: parallel-processing
description: Design, implement, and optimize parallel programs on multicore CPUs and GPUs. Use whenever a task involves Python multiprocessing, threads, concurrent.futures, OpenMP, CUDA, GPU compute, HPC, data-parallel work, or speeding up a workload with multiple processors.
---

# Parallel processing

Help the user decide whether parallelism fits the workload, choose an execution model, implement it safely, and measure whether it helps.

## Workflow

1. Establish the workload, input size, latency or throughput goal, hardware, language/runtime version, memory limits, and correctness requirements. Inspect existing code and tests before proposing a redesign.
2. Identify the bottleneck before parallelizing. Consider algorithmic improvements, vectorization, batching, I/O, memory traffic, and accelerator libraries first; parallelism cannot compensate for unnecessary work.
3. Classify the work:
   - Independent, CPU-bound tasks: processes, native code that releases the GIL, or a compiled parallel runtime may fit.
   - Shared-state CPU work: threads or native parallelism may fit, but account for synchronization and contention.
   - I/O-bound concurrency: asynchronous I/O or a bounded thread pool may be more appropriate than CPU parallelism.
   - Large array/tensor operations: vectorized libraries or GPU kernels can help when data transfer and launch overhead are amortized.
   - Tightly coupled numerical work: assess OpenMP, MPI, or the user's existing HPC stack.
4. Choose the simplest execution model that meets the goal. Explain tradeoffs, including startup and scheduling overhead, memory duplication, data transfer, serialization, contention, and operational complexity. Do not assume more workers means better performance.
5. Implement bounded parallelism with explicit worker/resource limits, clear ownership of mutable state, deterministic aggregation where required, cancellation and cleanup, and repository-consistent error handling. Preserve a serial or simple reference path when practical.
6. Validate against representative edge cases and the serial result. Check races, ordering assumptions, partial failures, resource exhaustion, and reproducibility.
7. Benchmark serial and parallel versions on the same representative workload and hardware. Report warm-up policy, repetitions, wall-clock time, throughput, resource use, and speedup; separate setup or compilation time where it matters. Avoid claims from tiny or nonrepresentative inputs.

## Language and hardware guidance

- For Python, distinguish concurrency from CPU parallelism. Select among `asyncio`, threads, processes, vectorized/native libraries, and specialized runtimes based on the workload and Python version. Check process start behavior and pickling constraints on the target platform.
- For GPU workloads, first confirm the expensive work can run on the device. Minimize host-device transfers, avoid tiny kernel launches, account for device memory, and verify numerical tolerance and synchronization when timing asynchronous work.
- For multicore/HPC code, follow the project's compiler, scheduler, and runtime conventions. Consider NUMA placement, affinity, communication volume, load balance, and oversubscription when relevant.
- When a specific library API, Python behavior, or hardware feature may have changed, consult current official documentation rather than guessing. Match advice to the user's installed version and environment.

## Response expectations

For design-only requests, provide a concise recommendation and explain why competing approaches are less suitable. For implementation requests, make the smallest coherent code change, add focused correctness tests, and run the relevant checks. Include a reproducible benchmark plan or results when performance is the goal; do not promise a speedup without measurements.

## Avoid

- Parallelizing before identifying the bottleneck or measuring a baseline.
- Unbounded task submission, nested pools, uncontrolled thread counts, and oversubscribing CPUs or GPUs.
- Sharing mutable state across workers without a clear synchronization or ownership strategy.
- Ignoring startup, serialization, memory, communication, and transfer costs.
- Treating asynchronous I/O as a substitute for CPU parallelism, or assuming Python threads speed up CPU-bound Python bytecode.
