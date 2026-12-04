Barium Hexaferrite (BaFe₁₂O₁₉): Solid-State Synthesis and XRD Analysis
# Barium Hexaferrite (BaFe₁₂O₁₉): Solid-State Synthesis and XRD Analysis

Lab report on the preparation of M-type barium hexaferrite (BaM) by the
solid-state reaction method and its structural characterization by
X-ray diffraction.

## Background

BaFe₁₂O₁₉ crystallizes in the hexagonal magnetoplumbite structure
(a ≈ 5.89 Å, c ≈ 23.2 Å). It is a ferrimagnetic permanent-magnet material
with a Curie temperature of about 450 °C, used in permanent magnets,
data storage, loudspeakers and electromagnetic-wave absorbers.

Reaction:

    BaCO₃ + 6 Fe₂O₃ → BaFe₁₂O₁₉ + CO₂↑

## Synthesis

1. Weigh BaCO₃ (0.1716 g) and α-Fe₂O₃ (0.8297 g).
2. Grind in an agate mortar for 1 hour.
3. Transfer to a crucible, rinsing the mortar with ethanol.
4. Dry overnight at 60 °C in a hot-air oven.
5. Anneal at 1000 °C for 4 hours, ramp rate 4 °C/min.

## XRD measurement

Rigaku SmartLab diffractometer, Cu Kα radiation (λ = 1.5406 Å).

## Method

- Bragg's law: `nλ = 2d sin θ`, with n = 1
- Hexagonal spacing: `1/d² = (4/3)(h² + hk + k²)/a² + l²/c²`
- Lattice parameters used for indexing: a = 5.892 Å, c = 23.183 Å
- Indexing by trial and error: find (hkl) whose calculated d matches
  the observed d

## Results

| Peak | 2θ (°) | d (Å) | (hkl) |
|------|--------|-------|-------|
| 1 | 30.30 | 2.947 | (110) |
| 2 | 32.18 | 2.779 | (107) |
| 3 | 34.12 | 2.625 | (114) |
| 4 | 37.10 | 2.421 | (203) |
| 5 | 40.32 | 2.235 | (205) |

## Reproduce the calculation

```bash
python scripts/bragg_indexing.py
```

## Repository structure

```
├── README.md
├── report/Ferrites.pdf
├── data/xrd_peaks.csv
├── scripts/bragg_indexing.py
├── images/          # structure figure, XRD pattern
└── LICENSE
```

## References

1. N. A. Spaldin, *Magnetic Materials: Fundamentals and Applications*,
   2nd ed., Cambridge University Press, 2010.
2. N. Nasution et al., "Preparation and characterization of barium
   hexaferrite via the solid-state reaction method," *J. Phys.: Conf.
   Ser.* 3139, 012013 (2025), doi: 10.1088/1742-6596/3139/1/012013.

## License

Released under the MIT License.
