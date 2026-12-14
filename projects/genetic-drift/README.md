# Genetic drift simulation

**Type:** Computational learning exercise | **Data:** Seeded simulated allele frequencies

## Biological question

How does population size affect random changes in allele frequency under a simple neutral model?

## Method

The existing Wright-Fisher simulation begins at allele frequency 0.5, samples 2N alleles per generation, and runs 200 replicates of 40 generations for population sizes 10, 50 and 200. Random seed 42 makes the example reproducible with the supplied script.

## Reproduce

Use Python 3.10+ with no external packages.

```bash
python3 analysis.py
```

## Example output (simulated inputs)

| Population size (N) | Final allele-frequency variance | Fixation or loss |
| ---: | ---: | ---: |
| 10 | 0.2153 | 82.5% |
| 50 | 0.0838 | 11.0% |
| 200 | 0.0231 | 0.0% |

![Bar chart comparing simulated fixation or loss percentages at three population sizes](figures/results.svg)

Smaller populations show greater variance and more fixation or loss in this particular simulation. This is consistent with stronger random genetic drift in smaller populations under the model's assumptions. The simulation is not an experimental finding.

## Limitations

The model assumes discrete generations, a constant diploid population size, neutral alleles and random sampling; it excludes selection, migration and mutation. Results vary with the seed, number of replicates and number of generations.

## Next steps

Repeat with other seeds and investigate trajectories across generations.
