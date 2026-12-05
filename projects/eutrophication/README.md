# Eutrophication and algal growth

Explore nutrient-limited growth with a simple saturation model.

## Learning objective

Explore a biological question through computation. Inputs are invented or hypothetical, not actual research data.

## Python example

Copy into `analysis.py` and run with Python 3.10+ (standard library only).

```python
def growth(nutrient, maximum=1.0, half_sat=2.0):
    return maximum * nutrient / (half_sat + nutrient)

print("nutrient,relative_growth_rate")
for n in (0,1,2,4,8,16):
    print(f"{n},{growth(n):.3f}")
assert growth(2) == .5
```

## Next steps

- Run the example and inspect the output.
- Vary the input parameters and explain the changes.
- Identify assumptions and limitations before applying the method to real data.

AI-assisted starter exercise for learning; not independent experimental research.
