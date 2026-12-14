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
