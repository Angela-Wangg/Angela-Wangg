# Predator–prey dynamics

Simulate Lotka–Volterra dynamics using Euler integration.

## Learning objective

Explore a biological question through computation. Inputs are invented or hypothetical, not actual research data.

## Python example

Copy into `analysis.py` and run with Python 3.10+ (standard library only).

```python
def simulate(n=40., p=9., dt=.01, steps=2000):
    for i in range(steps+1):
        yield i*dt,n,p
        dn=n*(.8-.04*p)
        dp=p*(.02*n-.6)
        n,p=n+dt*dn,p+dt*dp

print("time,prey,predator")
for i,(t,n,p) in enumerate(simulate()):
    if i%100==0:
        print(f"{t:.2f},{n:.3f},{p:.3f}")
assert all(n>0 and p>0 for _,n,p in simulate())
```

## Next steps

- Run the example and inspect the output.
- Vary the input parameters and explain the changes.
- Identify assumptions and limitations before applying the method to real data.

AI-assisted starter exercise for learning; not independent experimental research.
