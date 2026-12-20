# 15-Year Multi-Observatory General-Relativistic Orbital-Decay Timing of Detached LISA Double White Dwarfs with 9-CCD Gaia DR4 AF->G Integration (v1.0.0)

**Author:** David Jimenez Alba (`@noemascope`, ORCID: `0009-0007-2264-3540`)  
**Calibrated Classification (`DISCOVERY_CLASSIFICATION_SCALE.md` v1.0, all 9 grades confirmed across `GPT-6.3 Astra (max)` Rounds R2 & R3):**
- **`ZTF J0722-1839` (`dP/dt = -2.917 (-0.203/+0.202) x 10^-12 s/s`, `sqrt(Delta) = 11.67`, `Z+G = 9.90`, `0/300` block nulls, unimodal, `14.74 yr`):** `A · E2 · [PHYS]`
- **`ZTF J0538+1953` (9-CCD `AF->G` `dP/dt = -8.607 (-0.249/+0.164) x 10^-12 s/s`, raw archive `chi^2 = 1324.56` vs `1339.23` for legacy `4.4 s`, retrospective CMO 2025 `chi^2(7) = 5.25` vs `71.57` for `4.4 s` global mode):** `A · E2 · [PHYS]`
- **Relativistic Clock (`TCB->TDB` + `PS1 TAI_mid`) & 9-CCD `AF->G` Integration Standard (`15,018` rows across 10 targets, `<= 9.902e-8` flux parity, `+583.85` 5-binary TCB penalty):** `A · E2 · [INFRA]`
- **`Gaia22ayj` (pre-outburst `3.94 yr` Gaia DR4 extension, `dP/dt = +2.722 +/- 0.253 x 10^-12 s/s`):** `A · E2 · [OBJ]`
- **`ZTF J2029+1534` (dual-mode archival timing `-2.898 (-0.153/+0.150) x 10^-12 s/s`, rival `-3.85`, `Delta = 1.93`, `0/300` nulls, `16.21 yr`):** `A · E1 · [PHYS]`
- **`ZTF J1901+5309` (`+84` recovered Gaia DR4 transits, `dP/dt = -1.203 (-0.150/+0.144) x 10^-12 s/s`, `sqrt(Delta) = 9.24`, `Z+G = 2.64`, `0/300` nulls):** `A · E1 · [PHYS]`
- **`ZTF J1749+0924` (archival curvature candidate `dP/dt = -2.382 (-0.324/+0.329) x 10^-12 s/s`, `sqrt(Delta) = 4.53`, `0/300` nulls):** `B · E1 · [PHYS]`
- **Non-Circular Population GR Quadrupole Consistency (`alpha_8 = -1.696 +/- 0.080`, non-circular `alpha_5 = -1.832 +/- 0.209`, `-0.79 sigma` from exact `-5/3`):** `B · E1 · [POP]`
- **`ZTF J0643+0318` (accreting He-sdO+WD control, `Z+G` null `sqrt(Delta) = 0.33`, continuous block-injection power `96.0% / 92.0%` at `+/-3e-12`):** `B · E2 · [NULL]`

**Complete Offline Archive (Zenodo Permanent DOI):** [10.5281/zenodo.25457162](https://doi.org/10.5281/zenodo.25457162)

## Independent Verification & Transparent Round-3 Referee Disclosures
Independent `GPT-6.3 Astra (max)` astrophysics referee audits (R1, R2, and R3, all three included verbatim in this release) verified `55/55` manifest files byte-exact in bare Python 3.12 cold replay (`rc=0`, `0` warnings, `0 B` stderr), `13/13` semantic counterfactuals, `10/10` unit-invariant primary predictive covariances (`< 1%` step-halving), `0/300` exact-parity local multi-start block nulls across all 5 primaries (`0.000` `dchi2` parity), `15,018` reconciled archive rows (`0/699` in the May 2015 OBMT window), `4/4` literature benchmarks (`ZTF J1539`, `SDSS J0651` citing Brown, Parmar & Kilic Dec 2026 `arXiv:2612.25616`, `PTF J0533`, `Gaia22ayj`), `0` prior `dP/dt` overlaps across `macrogrants/skydex` (`main 69d881bb0a02` + all 14 open PRs through `2026-12-20 16:11 UTC`), and confirmed all nine Scale v1.0 classifications above.

Transparent R3 technical/editorial notes from `ASTRA_AUDIT_LISA_DWD_GW_DECAY_R3.md` are disclosed here verbatim (preserving all 55 frozen manifest hashes untouched):
1. **Disfavored Secondary `AF->G` Branch of `ZTF J0538+1953` (`Astra R3 §4`):** While all 10 primary predictive covariances pass step-halving to `< 0.925%` (`J0538: 4.46 / 7.48 s` for 2028/2030), the strongly disfavored `AF->G` secondary branch `full.rival_modes[0]` (`p = -6.718`, `Delta = 81.037` above the primary minimum) shows an `82.08%` step-halving variation in `sigma_p` (PS1 design matrix condition number ~448); its `rival_separation_forecasts` error bars should be disregarded (primary ephemeris unaffected).
2. **CMO 2025 4-Mode Comparison & Figure Notes (`Astra R3 §§6, 9`):** Table 3b reports all 4 archive modes of `ZTF J0538+1953` (`AF->G` `chi^2(7)=5.25`, `Z+G` `12.38`, `4.4 s` global `71.57`, and `4.4 s` secondary `3.85` at `Delta=2.44`), showing CMO strongly rejects the `4.4 s` global mode while discriminating weakly near `-8.6`; `fig2` inset plots only the `AF->G` primary and `4.4 s` global modes and clips the lower error bar of CMO cycle `-25227` (`-7.57 s` vs inset y-floor `-5.5 s`). Minor figure notes: `fig1` `y <= 1.38` omits 1 `ZTF` point on `J0722` and 15 on `J2029` (retained in fits); `fig3` injection points for `J0722` and `J2029` overlap near `-2.9`; `fig4d` clips extrapolated `Gaia22ayj` model curve above `102 s` prior to 2015 (all data points visible).
3. **Auxiliary Provenance & Editorial Notes (`Astra R3 §§3, 6, 9`):** Exact max relative `AF->G` flux error across 699 transits is `9.9019e-8` (699/699 satisfy `<= 9.902e-8`; `Gaia22ayj` transit `21945730834908958` exceeds the rounded `<= 9.90e-8` prose shorthand). Independent `astropy/pyERFA` validation confirms max `|delta(dP/dt)| = 3.210e-15 s/s` (`~1.06-1.09%` of `sigma` on `J0538`); the auxiliary ERFA script is kept outside the bare-Python offline bundle. In `data/external_timings.json`, legacy `J1749` CHIMERA cycle `22367` (daytime) is superseded by the audited nocturnal cycles `22378-22390` (`-6.12 +/- 10.00 s`, `-0.61 sigma`). Prospective `J2029` Palomar windows (`2028-08-04` and `2030-08-04`, separation `-13.40 s` and `-24.63 s` at exact same-cycle solution) have `0.9948 / 0.9924` inter-epoch correlation and require a joint covariance likelihood ratio criterion before observing. Gate V0 remains provisional pending full NASA ADS sweep.

## Quick Offline Reproduction
```bash
python -B -W error::RuntimeWarning -W error::DeprecationWarning reproduce_all.py
python -B verify_bundle.py --verify-sums
```
See `REPORT.md`, `ASTRA_AUDIT_LISA_DWD_GW_DECAY_R1.md`, `ASTRA_AUDIT_LISA_DWD_GW_DECAY_R2.md`, and `ASTRA_AUDIT_LISA_DWD_GW_DECAY_R3.md` for complete scientific details.
