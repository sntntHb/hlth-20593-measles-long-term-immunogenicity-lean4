# HLTH-20593: Lean 4 Elementary Ordered-Field Quantitative Model Inspired by HLTH-20593: Long-Term Immunogenicity of Measles Vaccine in the Vaccination Era

[![Verify Lean 4](https://github.com/sntntHb/hlth-20593-measles-long-term-immunogenicity-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20593-measles-long-term-immunogenicity-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25485929.svg)](https://doi.org/10.5281/zenodo.25485929)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20593** (Maria Serena Gallone, Cinzia Germinario, Angela M. V. Larocca, and Silvio Tafuri, *"Long time immunogenicity of measles vaccine in the vaccination era: An open question"*, *Human Vaccines & Immunotherapeutics*, 2017, `doi:10.1080/21645515.2016.1227519`).

## Main Formalized Theorems (`MeaslesLongTermImmunogenicityResolution.lean`)
1. `measles_herd_immunity_waning_threshold`: Exact herd-immunity threshold $R_{\mathrm{eff}} < 1 \iff (R_0 - 1)/R_0 < p e$ and exact secondary-waning $R_{\mathrm{eff}}$ increase $R_0 p (e_0 - e_1) > 0$.
2. `booster_dose_seroconversion_recovery`: Exact booster recovery $e_{\mathrm{post}} = e + (1 - e) r$ and strict $R_{\mathrm{eff}}$ reduction $R_0 p (1 - e) r > 0$.
3. `primary_vs_secondary_failure_decomposition`: Exact susceptibility decomposition $1 - (1 - f_1)(1 - f_2) = f_1 + f_2 - f_1 f_2$ proving strict subadditivity.
4. `age_cohort_seroprevalence_aggregate`: `finSum` multi-cohort population seroprevalence gain under catch-up / booster vaccination.
5. `measles_waning_booster_witness`: Concrete verified `RatQ` witness ($R_0 = 15$, crossing $R_{\mathrm{eff}} > 1 \to R_{\mathrm{eff}} < 1$ via booster dose).

## Verification
```bash
lean -o MeaslesLongTermImmunogenicityResolution.olean MeaslesLongTermImmunogenicityResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25485929`](https://doi.org/10.5281/zenodo.25485929)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25485928`](https://doi.org/10.5281/zenodo.25485928)

## Scope & Limitations (Archived)

This archived repository provides an elementary ordered-field quantitative formalization (partially template-based) inspired by the cited literature. The machine-checked proofs establish elementary algebraic and order-theoretic properties of the formal model and **do not resolve the underlying empirical, clinical, or public-health policy open problems** discussed in the referenced work.
