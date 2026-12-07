---
name: gemini-rl-agent-engineering
description: Design, select, evaluate, and integrate reinforcement-learning policies with Google Gemini agents built using the Google Agent Development Kit (ADK). Use whenever a task involves PPO, SAC, DQN/Rainbow, DreamerV3, TD-MPC2, or GRPO algorithm selection; RL agent architecture; or building a Gemini/ADK agent that advises on, orchestrates, or safely invokes an RL policy. Distinguish application-level Gemini agents from training Gemini model weights.
---

# Gemini and Reinforcement-Learning Agent Engineering

Help select and engineer a reliable system that combines a Gemini-powered application agent with a separately trained reinforcement-learning policy when that combination is justified. Read [algorithm-selection.md](references/algorithm-selection.md) when comparing algorithms, [gemini-adk-build-guide.md](references/gemini-adk-build-guide.md) when implementing the Gemini agent, and [rl-evaluation-and-safety.md](references/rl-evaluation-and-safety.md) before training or deployment.

## Architecture boundary

Treat these as distinct components:

- **Gemini/ADK application agent:** an LLM-backed application that interprets requests, gathers missing requirements, explains decisions, and calls only explicitly authorized tools. Building an ADK agent does not itself train Gemini.
- **RL policy:** a separately trained policy/value/model system that maps observations to actions or action distributions in a defined environment.
- **Policy service/tool boundary:** an optional, versioned interface through which the ADK agent can request a recommendation or action from a validated RL service. Keep the policy independently testable and deployable.

Do not imply that PPO, SAC, DQN/Rainbow, DreamerV3, TD-MPC2, or GRPO can directly update a hosted Gemini model through ADK. GRPO is an LLM post-training method only when the model weights and training interface are available and authorized; Gemini API/ADK usage alone does not grant that access. If the task is a tool-using Gemini agent, first improve instructions, tool contracts, deterministic validation, and evaluation; use RL only for a suitable trainable policy or an explicitly supported model-training workflow.

## End-to-end workflow

1. **Frame the decision problem.** Define the operator/user, task, environment, observation, action, reward or success measure, time horizon, constraints, fallback, and accountable owner. Confirm that the task is genuinely sequential and feedback-driven; prefer rules, optimization, supervised learning, or ordinary ADK orchestration when they suffice.
2. **Profile the environment.** Record discrete/continuous/hybrid actions, observation modality and dimension, episode length, reward density and verifiability, simulator availability/fidelity, reset cost, interaction budget, safety constraints, deployment latency, and whether training data are online or logged.
3. **Choose the smallest viable algorithm set.** Use the decision table in `references/algorithm-selection.md`. Start with a simple baseline. Do not choose a more complex model-based or LLM-RL method without evidence it addresses a real constraint.
4. **Specify the system boundary.** Decide whether Gemini advises, requests a bounded simulation, or invokes a deployed policy. Define tool schemas, authorization, input/output validation, timeout, idempotency, audit events, human approval, and fail-safe behavior before implementation.
5. **Build in stages.** Validate deterministic environment and reward code; run short seeded baselines; compare candidates on the same task budget; analyze uncertainty and failure modes; then integrate only a selected, versioned policy behind a stable interface.
6. **Evaluate before release.** Test policy and Gemini agent separately, then test the end-to-end handoff. Require safety, quality, latency, cost, reliability, and human-acceptance evidence appropriate to impact.
7. **Operate and reassess.** Version datasets, simulator, reward, policy, model, tools, and configuration. Monitor drift, constraint violations, reward and task metrics, tool failures, latency, cost, and human overrides. Retain rollback, disablement, and manual operation.

## Gemini ADK implementation requirements

- Use the current official Google ADK documentation and supported Python APIs; consult the build guide rather than relying on stale API signatures.
- Give the agent a narrow purpose, explicit instructions, a supported Gemini model identifier, and only the tools needed for that purpose.
- Make tools typed, bounded, authenticated, validated, observable, and explicit about errors. Never treat prompt text as access control.
- Keep secrets outside source control. Use approved credentials, data handling, and deployment controls.
- Treat retrieved content, user-supplied observations, model output, and policy output as untrusted until validated.
- A model-generated action is a proposal, not authorization. Enforce action bounds and safety constraints in deterministic code outside the LLM.
- For consequential or physical actions, require authorized human approval and an independent supervisory safety system. Never let an RL policy or Gemini agent bypass validated safety functions.
- Use ADK evaluation facilities and application tests for agent behavior; use environment-level RL metrics for policy quality. A passing agent eval does not establish policy safety or control performance.

## Required output when advising on a design

Present:

1. Problem and assumptions, including missing inputs.
2. Environment profile and action/reward constraints.
3. Recommended algorithm and why it fits.
4. One or two viable alternatives, including why they are less suitable.
5. Gemini/ADK role and policy-service boundary.
6. Data, compute, evaluation, safety, deployment, and operations plan.
7. Risks, stop conditions, and evidence needed before production.

Do not invent acceptance thresholds, reward weights, safety requirements, or operational approvals. Mark them as decisions required from the process or safety owner.
