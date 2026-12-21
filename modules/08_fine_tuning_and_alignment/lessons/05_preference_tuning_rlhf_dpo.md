# Lesson 05 — Preference Tuning: RLHF and DPO

## Why it matters

SFT teaches a model to imitate good answers, but sometimes we need to optimize for human preference (helpful, harmless, honest). **Preference tuning** methods such as **RLHF** and **DPO** use comparisons between better and worse responses.

## Prerequisites

- [Lesson 04 — Supervised Fine-Tuning (SFT)](04_sft_supervised_finetuning.md)
- [Module 2: Probability](../../02_math_foundations/lessons/05_probability.md)

## Key terms

- **Preference data**: Data where one response is preferred over another for the same prompt.
- **RLHF (Reinforcement Learning from Human Feedback)**: A pipeline that trains a reward model from preferences and then optimizes a policy with reinforcement learning.
- **Reward model**: A model that scores responses according to human preference.
- **Policy**: The language model being optimized.
- **Reference model**: A frozen copy of the starting model used to limit drift.
- **PPO (Proximal Policy Optimization)**: An RL algorithm commonly used in RLHF to update policy cautiously.
- **DPO (Direct Preference Optimization)**: A method that optimizes preference directly from pairs without training a separate reward model and RL loop.
- **KL penalty**: A penalty that discourages the policy from moving too far from the reference model.
- **Alignment**: Making model behavior match human goals and values.

## Intuition

Imagine two answers to the same question. Humans pick the better one. 

- RLHF learns a "judge" (reward model), then trains the model to get higher judge scores without drifting too far.
- DPO skips the judge/RL loop and directly increases the probability of preferred answers relative to rejected ones.

```text
RLHF: preferences -> reward model -> RL (PPO) -> aligned policy
DPO:  preferences -----------------------------> aligned policy
```

## Formal explanation

### RLHF (high level)

1. Collect SFT data and train base/SFT model.
2. Collect preference pairs $(x, y_w, y_l)$ where $y_w$ wins over $y_l$.
3. Train reward model $r_\phi(x,y)$.
4. Optimize policy $\pi_\theta$ to maximize reward minus KL penalty:

$$
\max_\theta \mathbb{E}[r_\phi(x,y)] - \beta D_{KL}(\pi_\theta || \pi_{ref})
$$

PPO is used because direct RL updates can be unstable.

### DPO

DPO uses the closed-form relationship and optimizes:

$$
L_{DPO} = -\log \sigma\left(\beta\left[\log\frac{\pi_\theta(y_w|x)}{\pi_{ref}(y_w|x)} - \log\frac{\pi_\theta(y_l|x)}{\pi_{ref}(y_l|x)}\right]\right)
$$

If the policy gives relatively higher likelihood to preferred than rejected (compared to reference), loss is low.

## Worked example

Let $\beta=1$. Reference gives equal probs: $P_{ref}(y_w)=0.2, P_{ref}(y_l)=0.2$.

- Policy A (good): $P_\theta(y_w)=0.5, P_\theta(y_l)=0.1$
  - margin = log(0.5/0.2) - log(0.1/0.2) = log(2.5)-log(0.5)=0.9163-(-0.6931)=1.6094
  - loss = -log(sigmoid(1.6094)) = -log(0.8337)=0.1819
- Policy B (bad): $P_\theta(y_w)=0.1, P_\theta(y_l)=0.5$
  - margin = log(0.5)-log(2.5)= -1.6094
  - loss = -log(sigmoid(-1.6094)) = -log(0.1663)=1.794

The preferred answer gets rewarded.

## Code example

Run: `python modules/08_fine_tuning_and_alignment/notebooks/05_dpo_intuition.py`

```python
import math

def sigmoid(z):
    return 1/(1+math.exp(-z))

def dpo_loss(pw, pl, rw, rl, beta=1.0):
    margin = beta * ((math.log(pw)-math.log(rw)) - (math.log(pl)-math.log(rl)))
    return -math.log(sigmoid(margin))

print(dpo_loss(0.5,0.1,0.2,0.2))
```

## Common mistakes and pitfalls

- **Noisy preferences**: inconsistent human labels create noisy reward signal.
- **Reward hacking**: policy exploits reward model flaws.
- **Over-optimizing preference**: can harm factuality or diversity.
- **Skipping evaluation**: preference win-rate is not the only metric.
- **Confusing SFT and DPO**: SFT learns targets; DPO learns relative preference.

## Practice

1. 🟢 Compute DPO loss for $P_\theta(y_w)=0.4, P_\theta(y_l)=0.2$ with equal reference 0.2, $\beta=1$.
2. 🟡 Explain the role of the reference model.
3. 🔴 Give one case where RLHF/DPO can worsen factual accuracy.

## Recap

- Preference tuning uses chosen vs rejected responses.
- RLHF trains a reward model and optimizes with RL (often PPO).
- DPO directly optimizes preference margins relative to a reference model.
- Evaluate for safety/helpfulness and factual regressions.

### Self-check questions

1. What data does preference tuning need?
2. What does the KL penalty prevent?
3. How is DPO simpler than RLHF?

## Further reading

- Christiano et al., "Deep Reinforcement Learning from Human Preferences" (2017): https://arxiv.org/abs/1706.03741
- Rafailov et al., "Direct Preference Optimization" (2023): https://arxiv.org/abs/2305.18290
- Ouyang et al., InstructGPT (2022): https://arxiv.org/abs/2203.02155
