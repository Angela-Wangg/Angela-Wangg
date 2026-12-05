# Plant growth and salinity

Compare relative growth rates under hypothetical control and salt treatments.

## Learning objective

Explore a biological question through computation. Inputs are invented or hypothetical, not actual research data.

## Python example

Copy into `analysis.py` and run with Python 3.10+ (standard library only).

```python
import math
import statistics

def rate(start,end,days):
    return math.log(end/start)/days

groups={"control":[(10,24),(10,26),(10,22)],"salt":[(10,14),(10,15),(10,13)]}
for group,pairs in groups.items():
    rates=[rate(a,b,7) for a,b in pairs]
    print(group,"mean daily growth:",round(statistics.mean(rates),3))
assert rate(10,10,7)==0
```

## Next steps

- Run the example and inspect the output.
- Vary the input parameters and explain the changes.
- Identify assumptions and limitations before applying the method to real data.

AI-assisted starter exercise for learning; not independent experimental research.
