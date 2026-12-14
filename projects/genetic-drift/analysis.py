import random
import statistics

def simulate(size, generations, rng):
    p = 0.5
    for _ in range(generations):
        p = sum(rng.random() < p for _ in range(2*size))/(2*size)
    return p

if __name__ == "__main__":
    rng = random.Random(42)
    for size in (10, 50, 200):
        outcomes = [simulate(size, 40, rng) for _ in range(200)]
        fixed = sum(p in (0,1) for p in outcomes)
        print(f"N={size}: variance={statistics.pvariance(outcomes):.4f}; fixation/loss={fixed/len(outcomes):.1%}")
