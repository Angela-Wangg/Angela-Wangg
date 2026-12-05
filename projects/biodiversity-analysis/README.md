# Biodiversity analysis

Calculate species richness, Shannon diversity and evenness from explicitly synthetic ecological samples.

## Purpose

A beginner-friendly computational biology learning exercise. All inputs are hypothetical or simulated, not experimental results or clinical recommendations.

## Run locally

Save this code as `analysis.py` and run `python3 analysis.py`. No third-party packages are required.

```python
import math

# Synthetic observations for learning; not field data.
sites = {"Closed canopy": [12, 8, 4, 1], "Open canopy": [8, 7, 6, 5, 4]}

def diversity(counts):
    positive = [n for n in counts if n > 0]
    total = sum(positive)
    if not total:
        return 0, 0.0, 0.0
    richness = len(positive)
    shannon = -sum((n/total)*math.log(n/total) for n in positive)
    evenness = shannon/math.log(richness) if richness > 1 else 0.0
    return richness, shannon, evenness

if __name__ == "__main__":
    for site, counts in sites.items():
        s, h, j = diversity(counts)
        print(f"{site}: richness={s}, Shannon={h:.3f}, evenness={j:.3f}")
    assert diversity([1,1])[2] == 1.0
```

## Reflection prompts

- What assumptions does the model make?
- How do results change when input values change?
- What additional data or validation would improve this approach?

*Starter project developed with AI assistance for learning; further validation, personal interpretation and extensions are planned.*
