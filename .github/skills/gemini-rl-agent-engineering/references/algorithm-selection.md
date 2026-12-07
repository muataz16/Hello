# Reinforcement-Learning Algorithm Selection

Choose from environment structure and learning constraints, not algorithm popularity. The table is a decision aid; implementations and results depend on observation/action design, reward, data, compute, and tuning.

## Quick selection matrix

| Algorithm | Best-fit setting | Core reason to select it | Main costs and risks | Avoid as the first choice when |
|---|---|---|---|---|
| **PPO** (Proximal Policy Optimization) | A reliable simulator can generate many rollouts; action space is discrete or continuous; a strong, understandable baseline is needed. Also useful for on-policy policy optimization, including some LLM post-training setups. | Clipped policy updates and repeated minibatch epochs make a relatively straightforward on-policy baseline with broad applicability and stable practical behavior. | On-policy data is discarded after updates; usually needs many environment samples and parallel rollout capacity. Sensitive to reward scaling, rollout length, clipping, entropy, and value-function quality. | Real interactions are expensive or dangerous, replay data is essential, or a more sample-efficient off-policy/model-based method is required. |
| **SAC** (Soft Actor-Critic) | Continuous-control tasks with expensive real or simulated interaction, stochastic policies, and meaningful replay data. | Off-policy replay improves sample reuse; entropy-regularized learning encourages exploration and robust stochastic policies; twin critics help limit optimistic value error. | More moving parts (actor, critics, target networks, entropy temperature, replay); replay distribution and reward/termination design matter. Standard SAC is not a direct solution for large discrete or token action spaces. | The action space is large/discrete without a suitable variant, data is abundant and implementation simplicity dominates, or dynamics are better handled by an explicit learned model and planner. |
| **DQN** (Deep Q-Network) | Finite, discrete action spaces with vector/image observations and a simulator or manageable interaction budget. | Value-based learning with replay and target-network stabilization is a practical baseline for discrete actions. | Not directly suited to continuous actions; max-over-actions and bootstrapping can be brittle; replay, exploration, reward sparsity, and Q overestimation require care. | Actions are continuous, highly structured, or extremely large; action feasibility changes dynamically without a carefully designed mask/variant. |
| **Rainbow DQN** | Discrete-action problems where a stronger value-based baseline is warranted, especially arcade/game-like domains with many possible states and reusable simulated experience. | Combines six DQN improvements: Double Q-learning, prioritized replay, dueling networks, multi-step returns, distributional value learning, and noisy networks. | Increased implementation and debugging complexity; individual components may interact or add little on a given task. It retains DQN's discrete-action limitation. | A simple DQN/PPO baseline already meets requirements, the action is continuous, or compute/data are insufficient for careful ablation and evaluation. |
| **DreamerV3** | Interaction is costly and observations may be high-dimensional (including images); a learned latent world model can support imagined policy learning across long-horizon tasks. | Learns a world model and improves behavior using imagined trajectories, reducing reliance on direct environment interaction; designed to work across diverse domains. | World-model error can compound in imagined rollouts; training is more complex and requires validating model fidelity, representation, and robustness. | There is no usable simulator/data, the transition model is highly nonstationary or too hard to learn, or a small tabular/simple-control baseline is enough. |
| **TD-MPC2** | Continuous-control tasks where short-horizon planning in a learned latent dynamics model is useful, such as demanding simulated locomotion/manipulation or multi-task control. | Combines latent dynamics/value learning with model-predictive action selection; planning can improve local decision quality without pixel-level reconstruction. | Model/planner compute and tuning add complexity; learned-model bias and planning horizon matter. Evaluate action latency and closed-loop stability. | Actions are discrete text/tool choices, a low-latency planner cannot run, or the task has no sufficiently informative transition feedback. |
| **GRPO** (Group Relative Policy Optimization) | Post-training an accessible autoregressive language model on prompts where multiple sampled completions can be scored comparatively, especially verifiable reasoning/code/math outcomes. | Uses relative rewards across a group of outputs for an advantage signal and avoids a separate value/critic model in its common formulation. | Requires model-weight training access, reliable reward design, sampling/training compute, and control of reward hacking, KL drift, and regressions. It is not a general environment-control algorithm. | Using hosted Gemini API/ADK without authorized weight-training support; continuous control; tool orchestration alone; or subjective tasks without a credible reward/evaluation process. |

## Algorithm notes and selection logic

### PPO

Use PPO as a reliable first policy-gradient baseline when rollouts are cheap and parallelizable. It supports discrete and continuous policy parameterizations, but those are distinct action-distribution implementations and need appropriate bounds. Prefer it when training simplicity, broad applicability, and relatively predictable updates matter more than sample efficiency. Compare it to a task-appropriate off-policy method when environment steps are expensive.

### SAC

Prefer SAC for continuous actions and sample reuse, especially when real/simulator interaction is constrained and stochastic exploration is useful. Establish bounded action transforms, replay-buffer policy, reward/termination semantics, and evaluation seeds. Do not assume that entropy alone guarantees safe or useful exploration.

### DQN and Rainbow

Use DQN when the action set is finite and a value-based baseline is appropriate. Rainbow is a bundled improvement set, not a separate action-space family; use it when the added components can be evaluated and maintained. For changing feasible actions, define a sound action mask or constrained formulation instead of asking the policy to learn invalid-action avoidance from penalties alone.

### DreamerV3 and TD-MPC2

Both use learned dynamics, but their use patterns differ:

- **DreamerV3:** latent world-model learning with policy improvement from imagined experience; consider when observation complexity and expensive interaction motivate learning a reusable model.
- **TD-MPC2:** latent model-predictive control with online planning; consider for continuous control where short-horizon replanning over candidate actions adds value and fits the runtime budget.

In either case, measure model error and performance under actual closed-loop interaction. Do not claim that a plausible model rollout proves real-world safety.

### GRPO

Use GRPO only where the trainable object is an autoregressive language model/policy and reward can be compared over sampled outputs. Commonly, a group of completions for one prompt receives relative rewards (often normalized within that group) to estimate advantages without a separate value model. Exact implementations vary; verify the selected trainer's objective, KL regularization, clipping, sampling, and reward semantics.

GRPO does not fine-tune a Gemini model through ordinary ADK calls. For a Gemini-powered application agent, use ADK tools, system instructions, structured outputs, deterministic validation, and agent evaluation. If model post-training is requested, verify provider-supported weight access, training API, eligible model, data permissions, and policy first; do not imply that it is available by default.

## Selection workflow

1. **Is there sequential action and feedback?** If no, prefer standard Gemini/ADK orchestration, deterministic workflow, supervised learning, or optimization.
2. **What is the action space?** Discrete suggests DQN/Rainbow or PPO; continuous suggests SAC, PPO, DreamerV3, or TD-MPC2 depending on interaction/model/planning constraints. Hybrid spaces need explicit factorization and implementation support.
3. **How costly are environment interactions?** Cheap parallel simulation supports PPO baselines; costly interactions favor replay-based SAC or a validated model-based approach such as DreamerV3/TD-MPC2.
4. **What is the observation and transition structure?** High-dimensional observations and useful learnable dynamics may favor DreamerV3; continuous control with useful short-horizon planning may favor TD-MPC2.
5. **Is the target an LLM's generated sequence?** GRPO may fit only if policy weights can be trained and outputs have a trustworthy reward signal.
6. **What is the operational constraint?** Reject candidates whose inference latency, action format, compute, deployment complexity, data rights, or safety guarantees cannot meet the requirements.
7. **What baseline is appropriate?** Compare a simple non-RL policy and a low-complexity RL baseline on identical training budgets and held-out seeds.

## Primary references

- PPO: Schulman et al., *Proximal Policy Optimization Algorithms* (2017), https://arxiv.org/abs/1707.06347
- SAC: Haarnoja et al., *Soft Actor-Critic: Off-Policy Maximum Entropy Deep Reinforcement Learning with a Stochastic Actor* (2018), https://arxiv.org/abs/1801.01290
- DQN: Mnih et al., *Human-level control through deep reinforcement learning* (2015), https://www.nature.com/articles/nature14236
- Rainbow: Hessel et al., *Rainbow: Combining Improvements in Deep Reinforcement Learning* (2017), https://arxiv.org/abs/1710.02298
- DreamerV3: Hafner et al., *Mastering Diverse Domains through World Models* (2023), https://arxiv.org/abs/2301.04104
- TD-MPC2: Hansen et al., *TD-MPC2: Scalable, Robust World Models for Continuous Control* (2023), https://arxiv.org/abs/2310.16828
- GRPO: Shao et al., *DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models* (2024), https://arxiv.org/abs/2402.03300
