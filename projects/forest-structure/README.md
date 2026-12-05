# Forest structure analysis

Calculate tree basal area and diameter classes using synthetic DBH measurements.

## Learning objective

Explore a biological question through computation. Inputs are invented or hypothetical, not actual research data.

## Python example

Copy into `analysis.py` and run with Python 3.10+ (standard library only).

```python
import math
from collections import Counter

dbh_cm=[8,12,15,17,24,26,31,42,51]
area_m2=sum(math.pi*(d/200)**2 for d in dbh_cm)
classes=Counter(int(d//10)*10 for d in dbh_cm)
print(f"Total basal area: {area_m2:.3f} m²")
for start,count in sorted(classes.items()):
    print(f"{start}–{start+9} cm: {count}")
assert sum(classes.values())==len(dbh_cm)
```

## Next steps

- Run the example and inspect the output.
- Vary the input parameters and explain the changes.
- Identify assumptions and limitations before applying the method to real data.

AI-assisted starter exercise for learning; not independent experimental research.
