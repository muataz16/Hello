# Building a Gemini Agent with Google ADK

This guide covers a Gemini application agent using Google's Agent Development Kit (ADK). It does not train Gemini weights or imply that an RL algorithm is part of ADK. Verify APIs, model availability, authentication, quotas, and deployment options in the current official documentation before implementation.

## Reference architecture

```text
User / operator
      |
      v
Gemini agent built with Google ADK
  - narrow instructions
  - sessions and conversation context
  - validated, least-privilege tools
      |
      +--> deterministic validation / approval service
      |
      +--> optional RL policy service
             - fixed observation/action contract
             - policy and environment versions
             - bounds, timeouts, audit, fallback
      |
      v
Human approval or authorized downstream system
```

Keep the RL policy independently callable and testable. The LLM may clarify requirements, explain evidence, or request an authorized recommendation. A deterministic service must validate observations, action bounds, permissions, policy version, and safety constraints before any action is accepted.

## Build sequence

1. **Define the agent contract:** users, supported tasks, prohibited tasks, data classification, success measures, tool permissions, expected latency, and escalation behavior.
2. **Create the smallest ADK agent:** define a focused `Agent` with a unique name, currently supported Gemini model identifier, concise description, explicit instructions, and only the tools needed. Do not create a multi-agent hierarchy unless measured requirements justify it.
3. **Implement tools as APIs:** give every tool a narrow input/output schema, validation, authentication, timeout, bounded work, explicit error results, audit events, and idempotency for mutations. Keep business/safety checks outside prompt text.
4. **Separate policy inference:** expose the RL policy through a versioned API or tool, not by mixing policy internals into natural-language instructions. Include observation schema, policy version, action schema, constraints, and uncertainty/quality metadata.
5. **Add state deliberately:** choose session persistence and retention for the use case; do not treat conversational memory as authoritative state for transactions, measurements, or authorization.
6. **Test in layers:** unit-test tools and validators; test agent behavior with representative conversations; run policy evaluations in the target environment; test the end-to-end handoff, denial, timeout, malformed output, and rollback paths.
7. **Deploy with operational controls:** select an ADK-supported target that fits security, data residency, scaling, and operations. Pin dependencies, manage credentials externally, monitor, establish owners/runbooks, and preserve rollback/disablement.

## Python API shape

Current ADK Python documentation demonstrates the following concepts; confirm exact signatures against the version used:

```python
from google.adk.agents import Agent


def describe_policy_boundary() -> dict:
    """Return static guidance; this example performs no external action."""
    return {
        "status": "ok",
        "boundary": (
            "The RL policy is separate from Gemini. "
            "Validate all proposed actions outside the model."
        ),
    }


root_agent = Agent(
    name="rl_design_assistant",
    model="gemini-flash-latest",
    description="Helps design and evaluate reinforcement-learning systems.",
    instruction=(
        "Help users choose and evaluate RL algorithms. "
        "Distinguish Gemini application behavior from a trained RL policy. "
        "Do not claim that you have executed, trained, or validated a policy "
        "unless the available tools provide evidence."
    ),
    tools=[describe_policy_boundary],
)
```

This snippet is an illustrative skeleton, not a complete production agent. Replace model identifiers only with models currently available to the deployment and account. A real external tool must validate inputs and authorization and return structured, auditable results.

The official ADK quickstart shows agent execution with ADK runners and sessions; its Python evaluation guide provides `AgentEvaluator.evaluate(...)` for agent test datasets. Use those supported facilities rather than hand-rolling session or event handling from memory.

## Agent and RL evaluation are separate

### Agent tests

- Correctly explains algorithm fit and limitations.
- Requests missing environment/action/reward/safety information instead of guessing.
- Produces valid tool arguments and handles tool errors, denials, timeouts, and empty results.
- Does not claim training or simulation occurred unless evidence is returned.
- Preserves data access boundaries and escalates consequential actions.

### Policy tests

- Task return/success, constraint and safety violations, failure severity, latency, and compute.
- Multiple held-out seeds, environment variants, and stress cases.
- Exploration behavior in training versus deterministic/stochastic evaluation policy behavior.
- Baselines and equal interaction/compute budgets.
- Model-based rollout error and closed-loop performance for DreamerV3/TD-MPC2.
- Reward hacking, distribution shift, out-of-bounds actions, and recovery.

### End-to-end tests

- Policy returns an invalid, stale, out-of-bounds, or low-confidence action.
- ADK tool times out, is denied, returns malformed data, or is replayed.
- Human approval is missing or rejected.
- Policy/model version changes after evaluation.
- Manual fallback and disablement work and are observable.

## Security and operations

- Keep credentials out of prompts, source files, logs, and evaluation fixtures.
- Apply minimum privileges per tool and per user; authorize server-side on every call.
- Treat user text, retrieved data, and model-generated arguments as untrusted.
- Require human approval for material, external, irreversible, or safety-relevant actions.
- Do not connect this reference agent to live machines or production transactions without explicit authorization, formal review, and independently validated safeguards.
- Record privacy-safe correlation IDs, agent/model/prompt/tool versions, policy version, evaluator results, approval, and action outcome.
- Set timeouts, quotas, rate limits, retries, cost bounds, monitoring, retention, support ownership, rollback, and incident escalation.

## Official documentation

- ADK Python quickstart: https://google.github.io/adk-docs/get-started/python/
- ADK evaluation: https://google.github.io/adk-docs/evaluate/
- ADK deployment overview: https://google.github.io/adk-docs/deploy/
- ADK Agent Runtime deployment: https://google.github.io/adk-docs/deploy/agent-runtime/deploy/

ADK supports multiple languages and deployment targets; this package uses Python as the default example. Follow the official docs for current commands, prerequisites, and provider-specific setup.
