# Neuronal membrane potential

Explore passive membrane voltage relaxation; this is not a full action-potential model.

## Learning objective

Explore a biological question through computation. Inputs are invented or hypothetical, not actual research data.

## Python example

Copy into `analysis.py` and run with Python 3.10+ (standard library only).

```python
import math

def voltage(t,initial=-70.,steady=-55.,tau=10.):
    return steady+(initial-steady)*math.exp(-t/tau)

print("milliseconds,millivolts")
for t in range(0,51,5):
    print(f"{t},{voltage(t):.2f}")
assert voltage(0)==-70
assert abs(voltage(100)+55)<.01
```

## Next steps

- Run the example and inspect the output.
- Vary the input parameters and explain the changes.
- Identify assumptions and limitations before applying the method to real data.

AI-assisted starter exercise for learning; not independent experimental research.
