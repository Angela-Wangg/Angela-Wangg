# DNA sequence analysis

Calculate GC content, reverse complements and motif counts in an invented DNA sequence.

## Learning objective

Explore a biological question through computation. Inputs are invented or hypothetical, not actual research data.

## Python example

Copy into `analysis.py` and run with Python 3.10+ (standard library only).

```python
def analyze(sequence,motif="ATG"):
    sequence=sequence.upper()
    if not sequence or set(sequence)-set("ACGT"):
        raise ValueError("Use nonempty A/C/G/T sequence")
    gc=100*sum(b in "GC" for b in sequence)/len(sequence)
    reverse=sequence.translate(str.maketrans("ACGT","TGCA"))[::-1]
    hits=sum(sequence.startswith(motif,i) for i in range(len(sequence)))
    return gc,reverse,hits

print(analyze("ATGCGTACCATGTTAG"))
assert analyze("ACGT")[0]==50
assert analyze("ACGT")[1]=="ACGT"
```

## Next steps

- Run the example and inspect the output.
- Vary the input parameters and explain the changes.
- Identify assumptions and limitations before applying the method to real data.

AI-assisted starter exercise for learning; not independent experimental research.
