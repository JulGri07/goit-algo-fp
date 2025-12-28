import random
from collections import Counter
from typing import Dict

import matplotlib.pyplot as plt


ANALYTICAL: Dict[int, float] = {
    2: 1 / 36,
    3: 2 / 36,
    4: 3 / 36,
    5: 4 / 36,
    6: 5 / 36,
    7: 6 / 36,
    8: 5 / 36,
    9: 4 / 36,
    10: 3 / 36,
    11: 2 / 36,
    12: 1 / 36,
}


def simulate_dice_rolls(trials: int) -> Dict[int, float]:
    counts = Counter()
    for _ in range(trials):
        s = random.randint(1, 6) + random.randint(1, 6)
        counts[s] += 1

    probs = {s: counts[s] / trials for s in range(2, 13)}
    return probs


def print_comparison(sim: Dict[int, float]) -> None:
    print("Sum | MonteCarlo | Analytical | AbsDiff")
    print("--------------------------------------")
    for s in range(2, 13):
        mc = sim[s]
        an = ANALYTICAL[s]
        diff = abs(mc - an)
        print(f"{s:>3} | {mc:>9.5f} | {an:>10.5f} | {diff:>7.5f}")


def plot_probs(sim: Dict[int, float], trials: int) -> None:
    xs = list(range(2, 13))
    ys = [sim[x] for x in xs]
    ya = [ANALYTICAL[x] for x in xs]

    plt.figure(figsize=(10, 5))
    plt.plot(xs, ys, marker="o", label="Monte Carlo")
    plt.plot(xs, ya, marker="o", label="Analytical")
    plt.title(f"Dice Sum Probabilities (trials={trials})")
    plt.xlabel("Sum (2..12)")
    plt.ylabel("Probability")
    plt.xticks(xs)
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.show()


def main() -> None:
    print("=== Task 7: Monte Carlo Dice Simulation ===")
    trials = 200_000
    sim = simulate_dice_rolls(trials)

    print_comparison(sim)

    # Conclusion (for README idea)
    max_sum = max(sim, key=sim.get)
    print(f"\nMost probable sum in simulation: {max_sum} (expected: 7)")
    print("As trials increase, Monte Carlo values approach analytical probabilities.")

    plot_probs(sim, trials)


if __name__ == "__main__":
    main()