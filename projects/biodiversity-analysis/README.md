# Biodiversity analysis

**Type:** Computational learning exercise | **Data:** Synthetic species counts

## Biological question

How do richness, Shannon diversity and evenness differ between two example communities?

## Method

- Richness (S): number of species with a positive count.
- Shannon diversity (H'): negative sum of p × ln(p), where p is each species' relative abundance.
- Pielou's evenness (J): H' divided by ln(S) when S is greater than one.

The script compares invented abundance counts labeled closed canopy and open canopy. These are not samples from an actual site.

## Reproduce

Use Python 3.10+ with no third-party packages.

```bash
python3 analysis.py
```

## Example output (synthetic inputs)

| Example community | Richness | Shannon diversity | Evenness |
| --- | ---: | ---: | ---: |
| Closed canopy | 4 | 1.139 | 0.822 |
| Open canopy | 5 | 1.581 | 0.982 |

In this example, the open-canopy counts include more species and distribute individuals more evenly, producing higher Shannon diversity. The example demonstrates how indices capture different aspects of community composition.

## Limitations

The examples differ in total abundance and are not standardized field samples. They cannot establish a real difference between canopy types. For actual field data, consider sampling effort, identification accuracy and replication.

## Next steps

Change the abundance distribution while holding richness constant and compare how the indices respond.
