# RL Evaluation, Safety, and Production Readiness

An RL policy is not production-ready because episodic reward improved. Evaluate the intended task, constraints, uncertainty, operational envelope, and recovery behavior.

## Before training

- Define the process owner, environment owner, operator, use case, intended action, and prohibited actions.
- Specify observation/action schemas, units, timing, missingness, reset conditions, and episode boundaries.
- Define reward components with domain owners; distinguish true outcomes from proxy measures and document possible gaming paths.
- Define hard constraints separately from reward penalties. A large negative reward is not a safety guarantee.
- Identify simulator fidelity evidence, allowed training data, interaction budget, compute budget, and train/validation/test split.
- Set a non-RL baseline: existing controller/rules, heuristic, optimizer, or human baseline where applicable.
- Establish stop conditions, fallback/manual mode, incident handling, and authorized approval gates.

## Experimental protocol

1. Fix and record environment, dataset, simulator, reward, code, hyperparameters, dependencies, random seeds, and compute budget.
2. Compare algorithms under the same interaction and compute budgets; report both learning curves and final held-out performance.
3. Use multiple seeds and uncertainty intervals. Do not select solely on the best seed or training reward.
4. Keep evaluation environments and scenarios held out from reward/model tuning where practical.
5. Include normal, boundary, rare-event, missing/noisy observation, delayed feedback, and distribution-shift cases.
6. For model-based agents, measure model prediction error and test actual closed-loop behavior; imagined rollouts are not safety evidence.
7. Retain checkpoints and record selection criteria. Select the simplest model meeting validated requirements.

## Recommended metrics

| Area | Measure examples |
|---|---|
| Task | Success rate, return distribution, completion time, throughput, quality, or cost per successful episode |
| Safety/constraints | Violation frequency/severity, unsafe-action rate, intervention count, recovery success, and safe-state attainment |
| Reliability | Failure rate, timeout rate, recovery time, action validity, and performance across seeds/conditions |
| Generalization | Held-out maps/process variants, domain randomization scenarios, unseen disturbances, and out-of-distribution tests |
| Efficiency | Environment steps to threshold, training wall time, GPU/CPU/RAM, inference latency, and energy/cost |
| Model-based quality | Prediction error by horizon, uncertainty calibration where available, compounding error, and planning latency |
| Agent integration | Correct tool choice, argument validity, access-control failures, escalation, human overrides, and end-to-end task success |

For discrete-action DQN/Rainbow report appropriate value/policy metrics and invalid action behavior. For PPO/SAC report reward, action distribution, value/critic diagnostics, and stability across seeds. For GRPO report reward by task category, pass rate on independently verifiable evaluations, KL/divergence or policy-drift controls used by the trainer, and regression/safety outcomes. Do not compare raw scores across different environments or reward scales.

## Safety and deployment gates

- Train in a simulator or offline environment first when feasible; validate simulator-to-real gaps before any real-world trial.
- Use a read-only/shadow/advisory phase before action execution where appropriate.
- Enforce safety constraints outside the learned policy using approved independent controls, action bounds, supervisors, and interlocks.
- Use staged rollout, limited exposure, monitoring, human override, tested fallback, and an immediate disable/rollback mechanism.
- Require qualified domain, operations, safety, cybersecurity, and governance reviewers where applicable.
- Monitor input distribution, reward/task outcome, constraint violations, action distribution, system health, and model/policy version.
- Pause or roll back on safety events, material drift, unanticipated behavior, failed validation, or missing operational ownership.

## Red flags

- Reward is a proxy that can be optimized while the real objective worsens.
- Training and evaluation share scenarios, data leakage, or the same narrow seed.
- The policy is explored online in production or against live equipment without authorization and controls.
- A high average score hides severe tail failures or safety violations.
- A language model proposes an action that bypasses a deterministic validator or human approval.
- A hosted Gemini endpoint is represented as weight-trainable for GRPO without provider-supported training access.
- Model-based rollouts are treated as proof of deployment safety.
