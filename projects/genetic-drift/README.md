# Genetic drift simulation

Use a seeded Wright–Fisher simulation to compare allele-frequency variation in different population sizes.

## Purpose

A beginner-friendly computational biology learning exercise. All inputs are hypothetical or simulated, not experimental results or clinical recommendations.

## Run locally

Save this code as `analysis.py` and run `python3 analysis.py`. No third-party packages are required.

```python
import random
import statistics

def simulate(size, generations, rng):
    p = 0.5
    for _ in range(generations):
        p = sum(rng.random() < p for _ in range(2*size))/(2*size)
    return p

if __name__ == "__main__":
    rng = random.Random(42)
    for size in (10, 50, 200):
        outcomes = [simulate(size, 40, rng) for _ in range(200)]
        fixed = sum(p in (0,1) for p in outcomes)
        print(f"N={size}: variance={statistics.pvariance(outcomes):.4f}; fixation/loss={fixed/len(outcomes):.1%}")
```

## Reflection prompts

- What assumptions does the model make?
- How do results change when input values change?
- What additional data or validation would improve this approach?

*Starter project developed with AI assistance for learning; further validation, personal interpretation and extensions are planned.*
