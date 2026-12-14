# Cardiovascular physiology calculations

**Type:** Computational learning exercise | **Data:** Hypothetical input values

## Biological question

How does changing heart rate or stroke volume affect calculated cardiac output?

## Method

Cardiac output (L/min) = heart rate (beats/min) × stroke volume (mL/beat) ÷ 1,000.

The script evaluates four hypothetical input pairs and checks a unit-conversion example.

## Reproduce

Use Python 3.10+ with no third-party packages.

```bash
python3 analysis.py
```

## Example output (hypothetical inputs)

| Heart rate (beats/min) | Stroke volume (mL/beat) | Calculated cardiac output (L/min) |
| ---: | ---: | ---: |
| 60 | 70 | 4.20 |
| 75 | 70 | 5.25 |
| 100 | 80 | 8.00 |
| 120 | 90 | 10.80 |

For example, 75 beats/min × 70 mL/beat = 5,250 mL/min = 5.25 L/min.

## Limitations

The calculation demonstrates a basic relationship, not a physiological simulation or individualized health assessment. In a real body, heart rate and stroke volume may change together through complex regulation. These invented examples are educational, not clinical recommendations.

## Next steps

Explore the mathematical impact of changing only one variable at a time.
