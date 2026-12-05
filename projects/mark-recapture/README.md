# Mark–recapture estimation

Estimate abundance using the Chapman estimator from hypothetical capture histories.

## Learning objective

Explore a biological question through computation. Inputs are invented or hypothetical, not actual research data.

## Python example

Copy into `analysis.py` and run with Python 3.10+ (standard library only).

```python
def chapman(marked,captured,recaptured):
    if min(marked,captured,recaptured)<0 or recaptured>min(marked,captured):
        raise ValueError("Invalid counts")
    return (marked+1)*(captured+1)/(recaptured+1)-1

for r in (5,10,15,20):
    print(f"Recaptured={r}: estimated abundance={chapman(40,30,r):.1f}")
assert chapman(10,10,10)==10
```

## Next steps

- Run the example and inspect the output.
- Vary the input parameters and explain the changes.
- Identify assumptions and limitations before applying the method to real data.

AI-assisted starter exercise for learning; not independent experimental research.
