# ccr-gr-commonality

Where *Causal Capacity Relativity* and general relativity give the same numbers in the weak field: clock lag and the orbital decay of binary pulsars. Thesis Ch. 27 and §28.4.

This repository demonstrates shared ground, not an independent test. The thesis states that its field equation matches Einstein's in the weak, long-wavelength limit (§27.4, §27.6). The calculations below show that agreement explicitly, number by number, against the measurements.

## What is computed from the thesis

| thesis | statement | here |
|---|---|---|
| (27.3) | field equation S = 2π/(ħc σ_LB) E, with σ_LB = 1/(4ℓ_P²) | coupling evaluated: equal to 8πG/c⁴ to 12 digits |
| (27.6)–(27.7) | interval between writes Δτ = Δτ₀/(1 − D) | clock rates ∝ 1 − D |
| (27.9) | far from a mass, D ≃ GM/(rc²) = N_M ℓ_P / r | D from the weak-field limit and from the lattice count: the node-load N_M = GM/(c²ℓ_P) shared over the r/ℓ_P nodes on the line of sight |
| §28.4 | energy leaves a bound system at the quadrupole rate, because its source is the conserved stress-energy | orbital decay dP_b/dt from the quadrupole formula (Peters & Mathews) |

## Results

Full tables: [`results.md`](results.md).

**Coupling.** 2π/(ħc σ_LB) = 8πG/c⁴ = 2.0766×10⁻⁴³ in SI units, equal to 12 digits.

**The lattice count gives the field-limit lag exactly.**

| | Earth surface | GPS orbit | Sun at 1 AU | Sgr A* at S2 pericentre |
|---|---|---|---|---|
| N_M ℓ_P / r | 6.96×10⁻¹⁰ | 1.67×10⁻¹⁰ | 9.87×10⁻⁹ | 3.53×10⁻⁴ |

The values are identical to GM/(rc²) in every case.

**Clocks.** The lag gives the same fractional shift as general relativity for every clock comparison. Where the two differ, the gap is at second order, about D ≈ 7×10⁻¹⁰ of the shift. That is more than four orders of magnitude below the best measurement.

| experiment | height | predicted Δν/ν | measured deviation α |
|---|---|---|---|
| Pound–Snider, Harvard tower | 22.5 m | 2.46×10⁻¹⁵ | 0 ± 1×10⁻² |
| Tokyo Skytree, optical lattice clocks | 450 m | 4.92×10⁻¹⁴ | (1.4 ± 9.1)×10⁻⁵ |
| Gravity Probe A, rocket maser | 10,000 km | 4.25×10⁻¹⁰ | 0 ± 1.4×10⁻⁴ |
| Galileo 5 and 6, eccentric orbits | about 17,000 km | 5.08×10⁻¹⁰ | (0.19 ± 2.48)×10⁻⁵ |

GPS satellite clocks run fast by **45.7 µs per day** from the lag alone.

![clocks](figures/clocks.png)

**Binary pulsars.** The quadrupole rate gives dP_b/dt = −2.402×10⁻¹² for the Hulse–Taylor pulsar and −1.2478×10⁻¹² for the double pulsar. The measured over predicted ratios are 0.9983 ± 0.0016 and 0.999963 ± 0.000063.

![pulsars](figures/pulsars.png)

## Scope

- **Weak field only.** §27.6 says the arithmetic does not fix the lag close to a mass, and takes the strong-field exterior from the effective theory. Nothing here goes beyond first order in D.
- **Gravitational part only.** The clock comparisons isolate the gravitational shift. Velocity effects (−7.2 µs per day for GPS) are not part of this demonstration.
- **Masses and orbits are taken from the pulsar timing papers.** Those masses are inferred within general relativity, so the pulsar check shows consistency with the thesis, not an independent determination.

## Run

```bash
pip install -e ".[test]"
python scripts/run_all.py     # results.md and figures/
pytest -q
```

## Sources

- R. V. Pound and J. L. Snider, *Phys. Rev.* 140 (1965) B788.
- R. F. C. Vessot et al., *Phys. Rev. Lett.* 45 (1980) 2081 (Gravity Probe A).
- P. Delva et al., *Phys. Rev. Lett.* 121 (2018) 231101 (Galileo).
- M. Takamoto et al., *Nature Photonics* 14 (2020) 411 (Tokyo Skytree).
- J. M. Weisberg and Y. Huang, *ApJ* 829 (2016) 55 (PSR B1913+16).
- M. Kramer et al., *Phys. Rev. X* 11 (2021) 041050 (double pulsar).
- P. C. Peters and J. Mathews, *Phys. Rev.* 131 (1963) 435.
- *Causal Capacity Relativity*, thesis draft 037, Ch. 27 and §28.4.
