"""Module 8 Notebook 05: DPO intuition with toy numbers (offline).

Run:
    python modules/08_fine_tuning_and_alignment/notebooks/05_dpo_intuition.py
"""

from __future__ import annotations

import math


def sigmoid(z: float) -> float:
    return 1.0 / (1.0 + math.exp(-z))


def dpo_loss(
    p_win: float,
    p_lose: float,
    ref_win: float,
    ref_lose: float,
    beta: float = 1.0,
) -> tuple[float, float]:
    """Return (loss, margin) for one preference pair.

    p_* are policy probabilities for chosen/rejected responses.
    ref_* are reference model probabilities for the same responses.
    """
    # Guard against log(0) in this toy script.
    eps = 1e-12
    p_win, p_lose, ref_win, ref_lose = [max(eps, x) for x in (p_win, p_lose, ref_win, ref_lose)]
    margin = beta * ((math.log(p_win) - math.log(ref_win)) - (math.log(p_lose) - math.log(ref_lose)))
    loss = -math.log(sigmoid(margin) + eps)
    return loss, margin


def main() -> None:
    ref_win, ref_lose = 0.2, 0.2
    beta = 1.0

    cases = [
        ("policy improves preferred answer", 0.5, 0.1),
        ("policy gets worse (prefers rejected)", 0.1, 0.5),
        ("policy same as reference", 0.2, 0.2),
        ("both increase but preferred more", 0.6, 0.3),
    ]

    print("=== DPO toy examples ===")
    print(f"reference: P(win)={ref_win}, P(lose)={ref_lose}, beta={beta}")
    print()
    for name, p_win, p_lose in cases:
        loss, margin = dpo_loss(p_win, p_lose, ref_win, ref_lose, beta=beta)
        print(f"{name}")
        print(f"  policy P(win)={p_win:.2f} P(lose)={p_lose:.2f}  margin={margin:+.4f}  loss={loss:.4f}")

    # Beta sensitivity: larger beta penalizes deviation from reference more strongly in effect.
    print("\n=== Beta sensitivity (same probabilities) ===")
    p_win, p_lose = 0.5, 0.1
    for b in [0.1, 0.5, 1.0, 2.0]:
        loss, margin = dpo_loss(p_win, p_lose, ref_win, ref_lose, beta=b)
        print(f"beta={b:<3} margin={margin:+.4f} loss={loss:.4f}")

    # Basic sanity checks.
    loss_good, margin_good = dpo_loss(0.5, 0.1, 0.2, 0.2, beta=1.0)
    loss_bad, margin_bad = dpo_loss(0.1, 0.5, 0.2, 0.2, beta=1.0)
    assert margin_good > 0
    assert margin_bad < 0
    assert loss_good < loss_bad
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
