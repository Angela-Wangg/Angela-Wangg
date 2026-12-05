# Forest canopy and plant diversity

Compare canopy openness with species richness using synthetic quadrat observations.

## Learning objective

Explore a biological question through computation. Inputs are invented or hypothetical, not actual research data.

## Python example

Copy into `analysis.py` and run with Python 3.10+ (standard library only).

```python
import statistics
# Synthetic (openness %, richness) pairs
samples = [(15,3),(25,4),(35,5),(45,4),(55,7),(65,8),(75,7)]
x,y = zip(*samples)
print("Pearson correlation:", round(statistics.correlation(x,y),3))
print("Mean richness:", round(statistics.mean(y),2))
assert statistics.correlation([1,2,3],[2,4,6]) > .999
```

## Next steps

- Run the example and inspect the output.
- Vary the input parameters and explain the changes.
- Identify assumptions and limitations before applying the method to real data.

AI-assisted starter exercise for learning; not independent experimental research.
