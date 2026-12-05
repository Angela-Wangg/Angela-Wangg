# Population growth modeling

Compare exponential and logistic population growth through a simple discrete-time simulation.

## Purpose

A beginner-friendly computational biology learning exercise. All inputs are hypothetical or simulated, not experimental results or clinical recommendations.

## Run locally

Save this code as `analysis.py` and run `python3 analysis.py`. No third-party packages are required.

```python
def simulate(n, r, k, steps):
    rows = []
    exp = logistic = n
    for t in range(steps + 1):
        rows.append((t, exp, logistic))
        exp *= 1 + r
        logistic += r * logistic * (1 - logistic/k)
    return rows

if __name__ == "__main__":
    print("time,exponential,logistic")
    for t, e, l in simulate(20, 0.2, 100, 25):
        print(f"{t},{e:.2f},{l:.2f}")
    assert simulate(100, 0.2, 100, 5)[-1][2] == 100
```

## Reflection prompts

- What assumptions does the model make?
- How do results change when input values change?
- What additional data or validation would improve this approach?

*Starter project developed with AI assistance for learning; further validation, personal interpretation and extensions are planned.*
