# Forest canopy and plant diversity

**Type:** Computational learning exercise | **Data:** Seven invented quadrat observations

## Biological question

How can canopy openness (%) be compared with understory plant species richness (number of species per quadrat)? This is a synthetic exercise related to an ecology coursework topic; it is not a report of field measurements.

## Method

The script calculates Pearson's correlation coefficient between openness and richness, along with mean richness. The seven sample pairs are explicitly synthetic and are included in the script.

## Reproduce

Use Python 3.10 or newer. No external packages are required.

```bash
python3 analysis.py
```

## Example output (synthetic inputs)

```text
Pearson correlation: 0.892
Mean richness: 5.43
```

![Scatterplot of seven synthetic quadrats showing openness and richness](figures/results.svg)

The positive correlation describes the pattern in these invented observations only. It does not establish a relationship in a real forest or demonstrate that canopy openness causes changes in richness.

## Limitations

There are only seven hypothetical observations. Real analyses would need documented sampling, checks for confounding factors, and attention to independence and the assumptions behind correlation. No field data are included.

## Next steps

Explore sensitivity to the sample values and compare with appropriately shareable, documented field data if available.
