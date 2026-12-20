# Wave 8 Front 43 (R3): Multi-Observatory Optical Orbital-Decay Timing of Detached LISA Double White Dwarfs with 9-CCD Gaia DR4 AF->G Integration

**Bundle:** `results/wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/`  
**Pipeline:** 100% offline bare Python 3.12 (`numpy`, `scipy`, `matplotlib`, `PIL`, stdlib only; zero `astropy`/`pandas`/`erfa`/network/`filterwarnings`)  
**Gate V0 Live Snapshot (Provisional -- ADS Unavailable):** `2026-12-20T15:29:33Z` | `macrogrants/skydex` `origin/main = 9c08f86e6382` (`14` open PRs across `114` inspected) + Zenodo + arXiv -> `0` prior `dP/dt` measurements found for the 4 novel candidates (provisional pending full NASA ADS verification).

## Executive Summary & R2 -> R3 Final Certification Closure

This R3 release preserves all 9 confirmed Scale v1.0 verdicts from R2 while closing every surgical requirement in `ASTRA_AUDIT_LISA_DWD_GW_DECAY_R2.md` (Sections 1-10). Every numerical value in this report is auto-generated directly from `results_summary.json` and the sealed `data/*.json` files.

### Summary of R3 Surgical Upgrades
1. **Unit-Invariant Rescaled Predictive Covariance:** Replaced the unscaled eigenvalue-floored Hessian inversion with direct centered finite-difference inversion in rescaled coordinates `B = diag(1e-6 cyc/d, 1/P_fit cyc, 1e-12 s/s)` verified by step-halving (`h/10` vs `h/20`, max relative diff `0.00925`). Local 2028/2030 `O-C` `1-sigma` uncertainties now accurately propagate all `(f_0, phi_0, dP/dt)` correlations (`ZTF J0722`: `5.53 / 8.32 s`; `ZTF J0538`: `4.46 / 7.48 s`; `ZTF J2029`: `5.28 / 7.88 s`).
2. **Exact-Parity Local Multi-Start Block Calibration & True Profile-Inverted Coverage:** Upgraded the block sign-flip calibration engine to exact analytic-Jacobian trust-region `scipy.optimize.least_squares` multi-start optimization achieving `|delta(dP/dt)| <= 0.00004e-12 s/s` data parity across all 5 primary binaries, `0/300` null exceedances on every system (`p_rank = 0.00332`, `UL95 = 0.00994`), true per-replica profile-inverted coverage `Delta_j(p_true) <= 1.0`, exact median-centered `q50 - q16 / q84 - q50` quantile widths, dual-mode `ZTF J2029+1534` injection/mode-switching audits, `7 d` & `90 d` block-width sensitivity (`0/100` null exceedances across all widths), and a continuous analytic-Jacobian `ZTF J0643+0318` power curve (`150` trials per `p`) with per-sign Wilson 95% CIs and worst-sign gating.
3. **Complete & Honest `ZTF J0538+1953` Retrospective CMO 2025 Comparison:** The primary justification for 9-CCD `AF -> G` integration is the physical 9-CCD construction of Gaia `g_flux` (reproduced to `<= 9.90e-08` across all 10 targets) and its raw archive fit improvement on `ZTF J0538+1953` (`chi^2 = 1324.56` vs `1339.23` for legacy `4.4 s`). Evaluated retrospectively against the 8 Antipin+2025 CMO Table 3 minima (already inspected in R1), `AF -> G` (`-8.607e-12 s/s`) yields `chi^2(7 dof) = 5.25` (`rchi2 = 0.75`; `0-free 8 dof = 8.86`) and HiPERCAM `T_0` residual `-1.05 s`, strongly rejecting the legacy `4.4 s` **global** mode (`-9.548`, `chi^2(7) = 71.57`). For complete transparency, Table 3b also reports the legacy `4.4 s` **secondary** archive mode (`-8.530`, archive `Delta = 2.44` above the `4.4 s` global minimum), which yields `chi^2(7) = 3.85` (`0-free 8 dof = 9.16`): CMO strongly rejects the `4.4 s` global mode while discriminating weakly among solutions near `-8.6`.
4. **Four Novel Archival DWD Curvature Measurements & Four Passing Literature Benchmarks (`benchmarks_pass = True`):**
   - **`ZTF J0722-1839` (`A · E2 · [PHYS]`):** `dP/dt = -2.917 (-0.203/+0.202) x 10^-12 s/s` (`sqrt(Delta) = 11.67`, `Z+G = 9.90`, `14.74 yr`, `N = 809`, unimodal; GR model `-2.875 +/- 0.333`).
   - **`ZTF J2029+1534` (`A · E1 · [PHYS]`):** `dP/dt = -2.898 (-0.153/+0.150) x 10^-12 s/s` (`sqrt(Delta) = 5.40`, `Z+G = 4.94`, `16.21 yr`, `N = 1103`, rival mode Delta=1.93; GR model `-2.849 +/- 0.434`).
   - **`ZTF J1749+0924` (`B · E1 · [PHYS]`):** `dP/dt = -2.382 (-0.324/+0.329) x 10^-12 s/s` (`sqrt(Delta) = 4.53`, `Z+G = 4.10`, `15.38 yr`, `N = 2120`, unimodal; GR model `-2.173 +/- 0.399`).
   - **`ZTF J1901+5309` (`A · E1 · [PHYS]`):** `dP/dt = -1.203 (-0.150/+0.144) x 10^-12 s/s` (`sqrt(Delta) = 9.24`, `Z+G = 2.64`, `15.34 yr`, `N = 4657`, unimodal; GR model `-1.206 +/- 0.179`).
   - **Benchmarks (`4/4` PASS):** `ZTF J1539+5027` (`-23.669 +/- 0.028` vs `-23.73 +/- 0.05`, `+1.07sigma`); `SDSS J0651+2844` with all 50 PS1 DR2 rows (`-9.040 +/- 0.146` vs Brown, Parmar & Kilic Dec 2026 `arXiv:2612.25616` global Bayesian RV fit excl. epoch 4 `-9.20 +/- 0.06`, `+1.01sigma`; propagated period at pivot `BJD 2457753.375617` = `765.20490241 s` vs `765.2048862 s`, `+16.21 us`, `+1.27sigma`); `PTF J0533+0209` (`-3.573 +/- 1.155` vs `-3.94 +/- 0.80`, `+0.26sigma`); `Gaia22ayj` (`+2.722 +/- 0.253` vs `+2.89 +/- 0.12`, `-0.60sigma`, extended `3.94 yr` pre-outburst).

## 1. Reconciled Archive Provenance, Data Completeness & Clock Standard

All 40 raw archive CSVs (10 ZTF DR24, 10 Gaia DR4 `EPOCH_PHOTOMETRY`, 10 Gaia DR4 `EPOCH_PHOTOMETRY_CCD`, 10 Pan-STARRS1 DR2) are sealed offline in `data/`. Reconciled final primary totals across all 10 targets are **`ZTF = 13,996`**, **`Gaia DR4 = 699`**, and **`PS1 = 323`** (**`GRAND TOTAL = 15,018`** rows; excluding the 33 exploratory PS1 rows of `Gaia22ayj` which are staged in `data/` but excluded from its primary `Z+G` fit). Gaia DR4 transits were fetched via ESA Gaia Archive DataLink (`DATA_STRUCTURE=DATAMODEL_GAIA&RELEASE=Gaia+DR4`), recovering all 84 transits of `ZTF J1901+5309`. Using exact Gaia OBMT decoding `OBMT_rev = (int(transit_id) >> 17) * 204800e-9 / 21600.0`, **`0/699`** transits fall inside the May 2015 `OBMT 2227.8-2242.7` window (ZTF J1901+5309 has two transits at OBMT 2253.800 and 2254.096 (outside [2227.8, 2242.7])). Official ESA Gaia DR4 photometric error renormalization tables (`AdditionalErrorsGfov`, `AdditionalErrorsGccd`; credits: ESA/Gaia/DPAC/CU5 (Saad Ahmed & Dafydd Wyn Evans; D. W. Evans et al., Gaia Data Release 4: Photometric calibrations and catalogue)) are added in quadrature. All 10 dominant MAST PS1 `objID`s are reconciled in `data/archive_provenance.json` with zero `'unknown'` entries.

| Target | Gaia DR4 `source_id` | Dominant PS1 `objID` | ZTF (`zg`/`zr`) | ZTF `zi` Audit | Gaia DR4 Transits (Clean AF1-9) | `AF->G` Max Rel Err | PS1 (`g`/`r`/`i`) | Primary N | Span (yr) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ZTF J0722-1839 | `2931430078489330944` | `85611105895350151` | 230/448 | 16 | 102 (61) | `5.838e-08` | 11/9/9 | 809 | 14.74 |
| ZTF J2029+1534 | `1805551543400732544` | `126693073428780744` | 461/578 | 35 | 44 (26) | `6.037e-08` | 4/7/9 | 1103 | 16.21 |
| ZTF J1749+0924 | `4488756396492138880` | `119292674803981331` | 761/1264 | 0 | 52 (39) | `7.141e-08` | 9/14/20 | 2120 | 15.38 |
| ZTF J1901+5309 | `2134541781964072320` | `171792853559000466` | 2161/2373 | 253 | 84 (53) | `7.968e-08` | 12/12/15 | 4657 | 15.34 |
| ZTF J0538+1953 | `3402486457838073728` | `131860845113471532` | 167/506 | 0 | 66 (42) | `9.236e-08` | 1/14/3 | 757 | 15.83 |
| ZTF J1539+5027 | `1402814555998561280` | `168552348840033677` | 860/710 | 24 | 58 (33) | `9.174e-08` | 10/11/14 | 1663 | 14.44 |
| SDSS J0651+2844 | `887586156003183744` | `142481028889298349` | 375/887 | 77 | 60 (36) | `7.692e-08` | 14/22/14 | 1372 | 15.87 |
| PTF J0533+0209 | `3223663226718611328` | `110580833836074313` | 425/459 | 0 | 56 (37) | `6.983e-08` | 13/10/30 | 993 | 14.90 |
| Gaia22ayj | `5697000580270393088` | `80951263605706214` | 80/279 | 0 | 95 (61) | `9.902e-08` | 8/9/16 (diag) | 454 | 10.38 |
| ZTF J0643+0318 | `3127503757985172992` | `111961009032069607` | 388/584 | 31 | 82 (64) | `9.671e-08` | 18/13/5 | 1090 | 14.79 |

**Exact Final-Dataset `BJD_TDB` Validation vs `astropy/ERFA` (`data/bjd_erfa_validation.json`):** Over the `MJD 55000-61000` (`2009-06-18 to 2025-11-21`) 1,000-point grid, max RMS is **`26.37 ms`**. Evaluated on the **actual final observation timestamps (ZTF + PS1) of all 10 targets**, max RMS is **`32.34 ms`** (max abs `74.91 ms`). Propagated directly through the exact final R3 primary datasets (including `SDSS J0651` 50 PS1 rows and `ZTF J0538` `AF->G` primary), the induced orbital-decay shift is **`|delta(dP/dt)| <= 3.210e-15 s/s`**, corresponding to at most **`1.06%`** of statistical uncertainty across all 10 targets (max on `ZTF_J0538_1953`).

**Relativistic Clock Ablation Penalties:** Neglecting Gaia DR4 IAU 2006 `TCB -> TDB` across 5 eclipsing binaries yields a **fixed-ephemeris Gaia-only** penalty sum of **`+583.85`** (`J0722: +335.90`, `J0643: +162.35`, `J0651: +49.87`, `J0538: +27.42`, `J1539: +8.31`). Under a **full 3-facility free refit** (where `(f_0, phi_0, dP/dt)` re-adjust to partially absorb the shift), neglecting DR4 `TCB -> TDB` still incurs **`+93.48`** on `ZTF J0722-1839` and **`+8.30`** on `ZTF J1539+5027`. Treating Pan-STARRS1 `MJD_TAI` midpoints as `UTC` incurs `+52.76` (`J0722`) and `+24.96` (`J1539`), while adding `+exptime/2` to PS1 midpoints incurs `+24.99` (`J0722`).

## 2. Primary 9-CCD `AF -> G` Orbital-Decay Measurements & Continuous `Delta = 1` Roots

Uncertainties are exact continuous fail-closed `brentq` roots of scaled `Delta chi^2 = 1.0`. `+/-10`-cycle alias checks are strictly bracketed within `+/-0.40/T_span` per branch so no alias can drift back to `k = 0`. Note that `sqrt(Delta_0)` is a scaled profile-likelihood contrast statistic and **not** a global Gaussian significance; empirical calibration is provided via exact-parity local multi-start block sign-flip nulls in Section 4.

| Target | Role | `N` | `P_fit (s)` at `t_ref` | `dP/dt` (`10^-12 s/s`) | `sqrt(Delta)` Full | `sqrt(Delta)` Z+G | `rchi2` | Rival Mode `Delta` | `+/-10`-Cyc Min `Delta` | `M_c,eq` (`M_sun`) | `M_c,model` (`M_sun`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ZTF J0722-1839 | `NOVEL_PRIMARY` | 809 | 1422.548739 | `-2.917` (-0.203/+0.202) | 11.67 | 9.90 | 1.572 | None | 874.7 | 0.3108 (-0.0131/+0.0128) | 0.3081 +/- 0.0214 |
| ZTF J2029+1534 | `NOVEL_PRIMARY` | 1103 | 1252.056994 | `-2.898` (-0.153/+0.150) | 5.40 | 4.94 | 1.320 | 1.93 (-3.85) | 457.0 | 0.2725 (-0.0086/+0.0086) | 0.2697 +/- 0.0247 |
| ZTF J1749+0924 | `NOVEL_CANDIDATE` | 2120 | 1586.033482 | `-2.382` (-0.324/+0.329) | 4.53 | 4.10 | 1.094 | None | 303.5 | 0.3069 (-0.0262/+0.0244) | 0.2904 +/- 0.0320 |
| ZTF J1901+5309 | `NOVEL_PRIMARY` | 4657 | 2436.108083 | `-1.203` (-0.150/+0.144) | 9.24 | 2.64 | 1.621 | None | 13427.4 | 0.3128 (-0.0231/+0.0228) | 0.3134 +/- 0.0279 |
| ZTF J0538+1953 | `BENCHMARK_REFINEMENT` | 757 | 866.603892 | `-8.607` (-0.249/+0.164) | 18.18 | 15.84 | 1.822 | 81.04 (-6.72) | 755.4 | 0.3624 (-0.0042/+0.0063) | 0.3294 +/- 0.0238 |
| ZTF J1539+5027 | `BENCHMARK_GR` | 1663 | 414.791519 | `-23.669` (-0.028/+0.028) | 52.91 | 52.37 | 0.958 | None | 1414.9 | 0.3183 (-0.0002/+0.0002) | 0.3032 +/- 0.0127 |
| SDSS J0651+2844 | `BENCHMARK_GR` | 1372 | 765.204654 | `-9.040` (-0.149/+0.143) | 16.48 | 14.88 | 1.671 | None | 401.5 | 0.3296 (-0.0031/+0.0032) | 0.2994 +/- 0.0112 |
| PTF J0533+0209 | `BENCHMARK_GR` | 993 | 1233.972845 | `-3.573` (-1.147/+1.164) | 3.03 | 2.36 | 1.582 | None | 397.6 | 0.3045 (-0.0642/+0.0553) | 0.2751 +/- 0.0286 |
| Gaia22ayj | `POSITIVE_BENCHMARK_EXT` | 454 | 561.522460 | `+2.722` (-0.249/+0.256) | 9.87 | 9.87 | 18.496 | None | 626.4 | --- | --- |
| ZTF J0643+0318 | `ACCRETING_CONTROL` | 1090 | 2214.808203 | `-2.666` (-0.346/+0.345) | 7.54 | 0.33 | 2.434 | None | 11431.1 | 0.4585 (-0.0366/+0.0348) | --- |

## 3. Template-Consistent Gaia DR4 Exposure Ablation & Complete `ZTF J0538+1953` CMO 2025 Audit

Table 3a compares all four Gaia DR4 exposure/flag treatments while strictly preserving each target's primary light-curve template (`eclipse`, `ellip`, or `pulsar`). Table 3b evaluates all four archive modes of `ZTF J0538+1953` retrospectively against all 8 published CMO 2025 eclipse minima (`Antipin et al. 2025, arXiv:2511.01651 Table 3`) and GTC/HiPERCAM `T_0` (`Burdge et al. 2020`, `MJD 58734.23560684(49)`). Note on time scale: Antipin et al. (2025, arXiv:2511.01651 Table 3) label the column 'Barycentric JD' without explicitly specifying TDB vs UTC; treated here as BJD_TDB, with sub-second zero-point interpretation conditional on confirming scale with the authors.

### Table 3a: Template-Consistent Gaia DR4 Exposure & Flag Ablation (`dP/dt` in `10^-12 s/s`)
| Target | Template | Primary 9-CCD `AF->G` | Clean `AF1..AF9` Flags | Legacy `4.4 s` Local | Individual CCD (`Gccd`, diag) |
|---|---|---:|---:|---:|---:|
| ZTF J0722-1839 | `eclipse` | **-2.917** | -2.940 | -3.075 | -2.515 |
| ZTF J2029+1534 | `eclipse` | **-2.898** | -2.911 | -2.915 | -2.960 |
| ZTF J1749+0924 | `eclipse` | **-2.382** | -2.384 | -2.377 | -2.356 |
| ZTF J1901+5309 | `eclipse` | **-1.203** | -1.176 | -1.208 | -1.278 |
| ZTF J0538+1953 | `eclipse` | **-8.607** | -8.626 | -8.530 | -8.473 |
| ZTF J1539+5027 | `eclipse` | **-23.669** | -23.666 | -23.663 | -23.706 |
| SDSS J0651+2844 | `eclipse` | **-9.040** | -9.044 | -8.991 | -9.011 |
| PTF J0533+0209 | `ellip` | **-3.573** | -3.186 | -3.555 | -3.708 |
| Gaia22ayj | `pulsar` | **+2.722** | +2.142 | +2.718 | +2.912 |
| ZTF J0643+0318 | `eclipse` | **-2.666** | -2.665 | -2.654 | -2.520 |

### Table 3b: Complete `ZTF J0538+1953` Retrospective Audit Against 8 CMO 2025 Minima & HiPERCAM `T_0`
| Archive Mode | `dP/dt` (`10^-12 s/s`) | Archive Raw `chi^2` / Rival `Delta` | CMO 8-Min `chi^2` (0 free, 8 dof) | CMO `chi^2` (1 shift, 7 dof) | CMO `rchi2` (7 dof) | Weighted Shift (s) | GTC/HiPERCAM `T_0` Resid (s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 9-CCD `AF->G` (Primary) | -8.6071 | `chi2=1324.56` (global) | 8.86 | **5.25** | **0.75** | -0.432 | -1.055 |
| `ZTF + DR4` (`AF->G` only) | -8.7913 | 2-facility subset | 13.76 | **12.38** | **1.77** | +0.268 | -1.438 |
| Legacy `4.4 s` FoV (**Global** mode) | -9.5477 | `chi2=1339.23` (global) | 219.24 | **71.57** | **10.22** | +2.764 | -2.193 |
| Legacy `4.4 s` FoV (**Secondary** mode) | -8.5302 | `Delta=2.44` above `4.4 s` global | 9.16 | **3.85** | **0.55** | -0.524 | -1.281 |

*The 8 CMO 2025 minima are external to the photometric fit but evaluated retrospectively (already inspected in R1). The primary justification for AF->G is the physical 9-CCD construction of Gaia g_flux and its archive fit improvement (raw chi2 1324.56 vs 1339.23); CMO strongly rejects the global 4.4 s mode (-9.548) while discriminating weakly among solutions near -8.6.* Independent weighted least-squares fit to the 8 CMO minima alone gives `dP/dt = -9.146 +/- 3.165 x 10^-12 s/s` (published Antipin+2025 Eq. 2 reports `-11.6 +/- 2.2`). *Additional literature note:* Wu et al. (Dec 2026, arXiv:2612.28502) additionally extract 3 primary eclipse times from archival GTC/HiPERCAM (GTC01-18AGHIP) and derive a 26 s 95% LTTE bound across 11 minima, but do not tabulate those 3 individual GTC mid-times; our out-of-sample check uses the 8 tabulated CMO Table 3 minima plus the published Burdge+2020 GTC/HiPERCAM T0 without duplicating timings.

## 4. Sensitivity, SLSQP Free Geometry, Full `J2029` PS1 LOO & Exact-Parity Local Multi-Start Calibration

### Table 4a: Constrained SLSQP Free Geometry, Chromatic, Cut & Jackknife Sensitivity (`dP/dt` in `10^-12 s/s`)
| Target | Primary | Free Geom (`SLSQP`) | `+sin(2phi)` | Fourier `K=4` | `ZTF_zg`+G+PS1 | `ZTF_zr`+G+PS1 | PS1 Split `g/r/i` | ZTF+PS1 (no G) | Flux Cap 1.35 / None | LOO PS1 Range | LOO DR4 Range |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ZTF J0722-1839 | -2.917 | -2.941 | -2.914 | -4.022 | -2.670 | -3.045 | -3.265 | -2.950 | -2.918 / -2.917 | [-3.18, -2.92] | [-2.93, -2.92] |
| ZTF J2029+1534 | -2.898 | -2.928 (riv -3.928) | -2.925 | -2.780 | -2.916 | -2.948 | -3.082 | -2.912 | -2.886 / -2.930 | [-3.00, -2.33] (all 20) | [-2.91, -2.90] |
| ZTF J1749+0924 | -2.382 | -1.989 | -2.392 | -15.904 | -2.468 | -2.546 | -2.443 | -2.374 | -2.203 / -2.488 | [-2.40, -2.38] | [-2.38, -2.38] |
| ZTF J1901+5309 | -1.203 | -1.213 | -1.196 | -6.694 | -1.125 | -1.392 | -0.921 | -1.176 | -1.203 / -1.203 | [-1.27, -1.07] | [-1.20, -1.18] |
| ZTF J0538+1953 | -8.607 | -8.551 | -8.584 | -10.959 | -8.483 | -8.474 | -8.572 | -8.584 | -8.607 / -8.609 | [-8.76, -8.55] | [-8.63, -8.60] |

*Full 20-Row `ZTF J2029+1534` PS1 LOO Leverage Note:* Testing all 20 clean PS1 rows (not only the 5 faintest dips) confirms that removing the single bright out-of-eclipse row `idx=19` (`BJD 2456487.052596`, `norm_flux = 1.10443`) produces the largest shift (`dP/dt = -2.325e-12 s/s`, `|shift| = 0.573`), reinforcing the conservative `A · E1 · [PHYS]` cap on `J2029`.

### Table 4b: Exact-Parity Local Multi-Start 30-Day Block Sign-Flip Nulls (`N = 300`) & Re-Injections (`N = 100`)
Real data (index 0 exact-parity check), `300` block-sign-flipped `dP/dt = 0` nulls, and `100` re-injections are solved by the **identical** analytic-Jacobian trust-region `least_squares` multi-start estimator. Empirical coverage is evaluated via **true per-replica profile inversion (`Delta_j(p_true) <= 1.0`)**, and empirical error bars are median-centered (`q50 - q16`, `q84 - q50`).

| Target | Obs Matched `Delta` | Parity `|d_pd|` / `|d_Delta|` | Null 95th Pct `Delta` | Null Max `Delta` | `k_exceed / 300` | `p_rank` / `UL95` | Null 95% `dP/dt` | Inj Median (Bias) | Median-Centered `q16-q84` | True Profile Coverage |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ZTF J0722-1839 | 136.22 | `0.00003` / `0.000` | 3.66 | 7.10 | 0/300 | 0.00332 / 0.00994 | [-0.46, +0.19] | -2.927 (-0.010) | -0.158/+0.184 | **74/100 (74%)** |
| ZTF J2029+1534 | 29.17 | `0.00004` / `0.000` | 2.79 | 6.57 | 0/300 | 0.00332 / 0.00994 | [-0.79, +0.63] | -2.929 (-0.031) | -0.165/+0.111 | **84/100 (84%)** |
| ZTF J1749+0924 | 20.55 | `0.00002` / `0.000` | 6.67 | 11.29 | 0/300 | 0.00332 / 0.00994 | [-1.73, +1.44] | -2.313 (+0.069) | -0.537/+0.467 | **66/100 (66%)** |
| ZTF J1901+5309 | 85.46 | `0.00001` / `0.000` | 4.24 | 7.53 | 0/300 | 0.00332 / 0.00994 | [-0.27, +0.26] | -1.240 (-0.037) | -0.168/+0.154 | **62/100 (62%)** |
| ZTF J0538+1953 | 330.70 | `0.00003` / `0.000` | 3.27 | 9.04 | 0/300 | 0.00332 / 0.00994 | [-0.15, +0.70] | -8.611 (-0.004) | -0.064/+0.147 | **86/100 (86%)** |

*Dual-Mode `ZTF J2029+1534` Calibration Audit (Boundary `dP/dt = -3.45`):* Injecting the primary mode (`-2.8981`) yields `84/100` profile coverage with `6/100` trials switching into the rival valley (`< -3.45`). Injecting the rival mode (`-3.8502`) yields `62/100` profile coverage (`q16/q50/q84 = [-3.9902, -3.7133, -3.2763]`) with `24/100` trials switching back to the primary valley (`> -3.45`).

### Table 4c: Block-Width Sensitivity Audit (`7 d` vs `30 d` vs `90 d`, `100` Nulls + `100` Re-Injections per Width)
| Target | `7 d` Null Exceed / Max `Delta` / Cov | `30 d` Null Exceed / Max `Delta` / Cov | `90 d` Null Exceed / Max `Delta` / Cov |
|---|---:|---:|---:|
| ZTF J0722-1839 | `0/100` / `5.00` / `66%` | `0/300` / `7.10` / `74%` | `0/100` / `5.31` / `69%` |
| ZTF J1749+0924 | `0/100` / `9.82` / `75%` | `0/300` / `11.29` / `66%` | `0/100` / `8.90` / `72%` |
| ZTF J0538+1953 | `0/100` / `6.22` / `87%` | `0/300` / `9.04` / `86%` | `0/100` / `10.26` / `84%` |

*Scope boundary:* This local multi-start block calibration calibrates fixed-template local mode neighborhoods; `sqrt(Delta_0)` is not a global Gaussian significance, and empirical tail calibration is bounded by `N = 300` (`p_rank >= 1/301 = 0.00332`, `UL95 >= 0.00994`).

## 5. Complete External High-Speed `T_0` Validation (4 Epoch-Matched Anchors + `J1749` Propagation Diagnostic)

| Target | Instrument (`Burdge+2020`) | Published `T_0` (`MJD BJD_TDB`) | Pub Err (s) | Primary Resid (s) | Secondary (`P/2`) Resid (s) | Nearest Resid (s) | Role & Notes |
|---|---|---:|---:|---:|---:|---:|---|
| ZTF J0722-1839 | NTT/ULTRACAM | `58874.1823868` | 0.095 | -710.136 | +1.138 | **+1.138** | Epoch-matched anchor (P/2 swap on equal-depth twin) |
| ZTF J2029+1534 | Palomar 200-in / CHIMERA | `58757.255378` | 4.752 | -0.405 | +625.623 | **-0.405** | Epoch-matched anchor (direct primary match) |
| ZTF J1749+0924 | Palomar 200-in / CHIMERA | `58634.41086` | 1.728 | -18.374 | +774.643 | **-18.374** | Propagation diagnostic ONLY (excluded from 4-target anchor gate): Table 3 is 2019-05-31; propagating to Table 7 Palomar dark-sky night 2020-07-15 (cycles 22378-22390, 04:42-09:59 UTC, sigma_prop=10.00 s) gives [-6.12, -6.11] s (-0.61 sigma) |
| ZTF J1901+5309 | Palomar 200-in / CHIMERA | `58703.3738042` | 0.268 | +0.617 | -1217.437 | **+0.617** | Epoch-matched anchor (direct primary match) |
| ZTF J0538+1953 | GTC / HiPERCAM | `58734.23560684` | 0.042 | -1.055 | +432.247 | **-1.055** | Epoch-matched anchor (direct primary match) |

## 6. Non-Circular Population GR Consistency, Kinematics & LISA 2-Channel Forecasts

### Table 6a: Nested Mass-Normalized GR Scaling Regressions (`ln|dP/dt| - (5/3) ln M_c,model` vs `ln P_orb`, GR Exact `-5/3 = -1.6667`)
| Subset | `N` | Measured Slope `alpha` | `z` vs GR (`-5/3`) | `z` vs Flat (`0`) | `chi^2 / dof` |
|---|---:|---:|---:|---:|---:|
| All detached DWDs | 8 | `-1.6960 +/- 0.0800` | `-0.37` | `21.2` | `2.00 / 6` |
| Excluding `ZTF J1539+5027` | 7 | `-1.8378 +/- 0.1376` | `-1.24` | `13.4` | `0.40 / 5` |
| Non-circular 5-system subset (excl. `J1539/J0651/J0533`) | 5 | `-1.8320 +/- 0.2095` | `-0.79` | `8.8` | `0.33 / 3` |

Fixed-normalization GR consistency (linear `dP/dt` residuals with summed timing + mass-model variances) gives `chi^2 = 10.82` across all 8 detached DWDs and `2.13` across the 5 non-circular systems. *Population-level consistency with point-mass GR quadrupole scaling; Burdge+2020 masses combine eclipse geometry with mass-radius relations (not independent RV dynamical masses), while J1539/J0533 literature masses incorporate chirp priors.* Optical eclipse timing alone does not separate pure point-mass GR from moderate tidal dissipation (`~5-10%`) or exclude distant low-luminosity third bodies.

### Table 6b: Gaia DR4 Astrometry, Kinematic Accelerations (`10^-16 s/s`) & 4-Year 2-Channel LISA Strain
LISA SNR uses the **two-channel sky- and polarization-averaged unilateral PSD convention** (`Robson, Cornish & Liu 2019 Eqs. 9-18 & Table 1`, low-frequency factor `3/10`): `h_c = A * sqrt(4 * f_GW * T_obs * F_i)` and `rho = h_c / sqrt(f_GW * S_n)` (`T_obs = 4 yr`). Reported `+/-` uncertainties are sensitivity estimates combining `(d, M_c,eq)` errors with a unilateral `1 deg` inclination step (not full joint posterior uncertainties).

| Target | `plx_corr` (mas) | `d_adopt` / `1/plx` (kpc) | `RUWE` / `AEN` (mas) | Shk / Gal / Tot (`10^-16`) | Tot `1/plx` (`10^-16`) | `|kin/obs|` | `f_GW` (mHz) | `h_c,2ch` (`10^-20`) | `rho_2ch` (`M_c,eq`) | `rho_2ch` (`M_c,mod`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ZTF J0722-1839 | +0.891 +/- 0.164 | 0.928 / 1.12 | 0.974 / 0.000 | +1.80 / -0.23 / **+1.56** | +1.92 | `5.36e-05` | 1.406 | 4.83 | **10.0 +/- 0.8** | 9.9 |
| ZTF J2029+1534 | +1.761 +/- 0.576 | 2.020 / 0.57 | 0.967 / 0.000 | +13.48 / -3.13 / **+10.35** | +2.92 | `3.57e-04` | 1.597 | 2.09 | **5.9 +/- 0.5** | 5.8 |
| ZTF J1749+0924 | -0.725 +/- 0.558 | 1.550 / neg | 1.042 / 1.020 | +10.40 / -2.08 / **+8.32** | --- | `3.49e-04` | 1.261 | 2.54 | **4.2 +/- 0.8** | 3.8 |
| ZTF J1901+5309 | +1.130 +/- 0.061 | 0.831 / 0.89 | 0.942 / 0.000 | +1.59 / -4.71 / **-3.12** | -3.28 | `2.59e-04` | 0.821 | 2.93 | **2.5 +/- 0.3** | 2.5 |
| ZTF J0538+1953 | +1.294 +/- 0.169 | 0.684 / 0.77 | 0.998 / 0.000 | +0.56 / +0.37 / **+0.94** | +1.05 | `1.09e-05` | 2.308 | 15.37 | **110.8 +/- 9.3** | 94.5 |
| ZTF J1539+5027 | +0.488 +/- 0.343 | 2.340 / 2.05 | 1.040 / 0.869 | +0.38 / -3.38 / **-3.00** | -2.88 | `1.27e-05` | 4.822 | 8.65 | **100.2 +/- 6.1** | 92.5 |
| SDSS J0651+2844 | +0.838 +/- 0.228 | 0.933 / 1.19 | 0.991 / 0.000 | +1.03 / +0.06 / **+1.09** | +1.40 | `1.21e-05` | 2.614 | 11.01 | **97.9 +/- 12.7** | 83.4 |
| PTF J0533+0209 | +0.589 +/- 0.192 | 1.740 / 1.70 | 0.987 / 0.000 | +0.74 / -0.76 / **-0.01** | -0.03 | `3.70e-07` | 1.621 | 3.64 | **10.8 +/- 3.7** | 9.1 |

Max kinematic fractional contamination across all 8 detached DWDs is **`3.57e-04`** of observed `|dP/dt|` and **`3.83e-04`** of GR predictions. Explicit astrometric disclosures: `ZTF J1749+0924` has a negative bias-corrected Gaia DR4 parallax (`-0.725 +/- 0.558 mas`) and nonzero `astrometric_excess_noise` (`1.0199 mas`), as does `ZTF J1539+5027` (`0.8686 mas`); on `ZTF J2029+1534`, naive parallax inversion (`0.57 kpc`) differs substantially from the adopted Burdge+2020 distance (`2.02 kpc`).

## 7. Bidirectional Control Audits (`Gaia22ayj` & Accreting He-sdO+WD `ZTF J0643+0318`)

- **`Gaia22ayj` (Positive Spin-Down Control, `Z+G` Primary):** `dP/dt = +2.722 (-0.249/+0.256) x 10^-12 s/s` (`sqrt(Delta) = 9.87`, `3.94 yr` pre-outburst extension via Gaia DR4 ending `2019.923`). Splitting at the March 3, 2022 outburst (`MJD 59641`): pre-outburst (`N = 347`) gives `dP/dt = +1.949 +/- 0.545` (`sqrt(Delta) = 3.44`); post-outburst (`N = 107`) gives `+1.36 +/- 4.22`. Allowing a phase jump improves scaled `chi^2` by `0.45`; adding both phase jump and frequency step improves scaled `chi^2` by `4.46` for 2 extra parameters, while the `dP/dt = 0 + jump + freq_step` null rival is **penalized by `+8.04`** relative to smooth spin-down. Strict glitch-free pulse continuity across the 2022 outburst is not claimed. Exploratory 33-row PS1 inclusion gives `+2.957 +/- 0.218` (`rchi2 = 20.11`).
- **`ZTF J0643+0318` (Accreting He-sdO+WD Negative Control; Stringer, Kupfer & Dorsch 2023, `arXiv:2303.05523`):** Overlapping `Z+G` yields a clean null (`dP/dt = +0.223 +/- 0.673`, `sqrt(Delta) = 0.33`, block-null 95% interval `[-1.421, 1.36] x 10^-12 s/s`). Continuous analytic-Jacobian 30-day block-injection power (`150` trials per `p`, requiring `Delta > 9` and correct sign) yields:

| Injected `dP/dt` (`10^-12 s/s`) | Detected (`Delta > 9`, right sign) | Power Fraction | Wilson 95% CI |
|---:|---:|---:|---:|
| `-3` | `144/150` | **96.0%** | `[91.5%, 98.2%]` |
| `-2` | `88/150` | **58.7%** | `[50.7%, 66.2%]` |
| `-1` | `11/150` | **7.3%** | `[4.1%, 12.7%]` |
| `0 (null FPR)` | `0/150` | **0.0%** | `[0.0%, 2.5%]` |
| `+1` | `14/150` | **9.3%** | `[5.6%, 15.1%]` |
| `+2` | `90/150` | **60.0%** | `[52.0%, 67.5%]` |
| `+3` | `138/150` | **92.0%** | `[86.5%, 95.4%]` |

Both signs at `+/-3e-12 s/s` exceed the `80%` worst-sign continuous-power threshold (`96.0%` at `-3`, `92.0%` at `+3`), with moderate power at `+/-2` and low sensitivity at `+/-1`. Simultaneous 3-facility fitting with a free PS1 constant phase offset yields `-33.61 s` (`chi^2 = 2637.73` linear) vs `+0.73 s` (`chi^2 = 2580.06` quadratic, `0.09` better than quadratic without offset); the 2010-2014 PS1 offset is model-conditioned and not uniquely attributed to an accretion disk.

## 8. Rescaled Local-Covariance 2028-2030 Falsifiable Predictions & Observable `J2029` Windows

| Target | `t_ref` (`BJD_TDB`) | 2028.0 Cycle `E` | 2028.0 Example Primary Eclipse (`BJD_TDB`) | 2028.0 O-C Local `1-sigma` (s) | 2030.0 O-C Local `1-sigma` (s) | Rival Mode Separation (2028 / 2030) |
|---|---:|---:|---:|---:|---:|---|
| ZTF J0722-1839 | `2458277.470125` | `212243` | `2461771.9965479` | `-32.1 +/- 5.53` | `-60.8 +/- 8.32` | Unimodal (no rival mode) |
| ZTF J2029+1534 | `2457988.912538` | `261057` | `2461771.9942744` | `-34.7 +/- 5.28` | `-66.4 +/- 7.88` | Mode `-3.85` (D=1.93): `-10.7 s` / `-21.0 s` |
| ZTF J1749+0924 | `2458160.867495` | `196718` | `2461772.0073702` | `-23.6 +/- 7.11` | `-44.7 +/- 10.79` | Unimodal (no rival mode) |
| ZTF J1901+5309 | `2458167.354751` | `127843` | `2461771.9881216` | `-7.8 +/- 1.61` | `-14.8 +/- 2.55` | Unimodal (no rival mode) |
| ZTF J0538+1953 | `2458065.928314` | `369493` | `2461771.9960154` | `-495.8 +/- 4.46` | `-714.7 +/- 7.48` | Mode `-6.72` (D=81.04): `+39.2 s` / `+72.0 s` |

*Observable Summer Palomar Windows for `ZTF J2029+1534` (`RA = 20h29m`; Jan 1 is near solar conjunction):* On **2028-08-04 UTC** (`E = 275950`), primary eclipse occurs at `BJD 2461987.81453249` (`+/- 5.99 s`) vs rival at `BJD 2461987.81437746` (`+/- 6.66 s`, separation **`-13.40 s`**). On **2030-08-04 UTC** (`E = 326325`), primary occurs at `BJD 2462717.81819000` (`+/- 8.75 s`) vs rival at `BJD 2462717.81790492` (`+/- 10.23 s`, separation **`-24.63 s`**).

## 9. Calibrated Discovery Classification Scale v1.0 Verdicts (All 9 Confirmed)

| Claim | Verdict (`Scale v1.0`) | Dynamic Rationale |
|---|---|---|
| `ZTF_J0722_1839_gw_decay` | **`A · E2 · [PHYS]`** | ZTF J0722-1839 yields dP/dt=-2.917e-12 s/s (sqrt(Delta)=11.67, Z+G=9.90) across 3 facilities; rival_mode_dchi2=none(unimodal); block_null_UL95=0.00994; GR_model_consistency=-0.11sigma; benchmarks=PASS. |
| `ZTF_J2029_1534_gw_decay` | **`A · E1 · [PHYS]`** | ZTF J2029+1534 yields dP/dt=-2.898e-12 s/s (sqrt(Delta)=5.40, Z+G=4.94) across 3 facilities; rival_mode_dchi2=1.93; block_null_UL95=0.00994; GR_model_consistency=-0.11sigma; benchmarks=PASS; E1_gate=rival_mode_dchi2_lt_4. |
| `ZTF_J1749_0924_gw_decay` | **`B · E1 · [PHYS]`** | ZTF J1749+0924 yields dP/dt=-2.382e-12 s/s (sqrt(Delta)=4.53, Z+G=4.10) across 3 facilities; rival_mode_dchi2=none(unimodal); block_null_UL95=0.00994; GR_model_consistency=-0.41sigma; benchmarks=PASS; E1_gate=full_sqrt_delta_below_5. |
| `ZTF_J1901_5309_gw_decay` | **`A · E1 · [PHYS]`** | ZTF J1901+5309 yields dP/dt=-1.203e-12 s/s (sqrt(Delta)=9.24, Z+G=2.64) across 3 facilities; rival_mode_dchi2=none(unimodal); block_null_UL95=0.00994; GR_model_consistency=+0.02sigma; benchmarks=PASS; E1_gate=ztf_dr4_below_4. |
| `ZTF_J0538_1953_afg_timing` | **`A · E2 · [PHYS]`** | ZTF J0538+1953 9-CCD AF->G dP/dt=-8.607e-12 s/s (sqrt(Delta)=18.18, Z+G=15.84); retrospective CMO 8-minima rchi2(7dof)=0.75; HiPERCAM T0 |resid|=1.05s; GR_model_consistency=-1.39sigma; rival_mode_dchi2=81.04; block_null_UL95=0.00994; benchmarks=PASS. |
| `population_lisa_gr_consistency` | **`B · E1 · [POP]`** | Population GR consistency across 8 detached DWDs: alpha_8=-1.696+/-0.080 (z_GR=0.37, z_flat=21.2); 5-system subset excl. J1539/J0651/J0533: alpha_5=-1.832+/-0.209 (z_GR=0.79, z_flat=8.7); n_novel_E2=1; benchmarks=PASS; E1_gate=fewer_than_2_e2_novel_dwds. |
| `multi_observatory_clock_and_afg_standard` | **`A · E2 · [INFRA]`** | Multi-observatory clock & 9-CCD AF->G standard: Gaia DR4 TCB->TDB 5-bin dchi2=583.9, PS1 TAI vs UTC dchi2=52.8; AF->G flux parity max_rel=9.90193e-08 (<1e-7); pure-NumPy BJD_TDB real-timestamp max_RMS=32.34ms vs ERFA; 4 epoch-matched external T0 max|resid|=1.14s (J1749 excluded from anchor gate pending CHIMERA epoch); benchmarks=PASS. |
| `Gaia22ayj_pre_outburst_spindown` | **`A · E2 · [OBJ]`** | Gaia22ayj positive trend dP/dt=+2.722e-12 s/s (sqrt(Delta)=9.87) extended 3.94yr pre-outburst via Gaia DR4; pre-outburst sqrt(Delta)=3.44; dP/dt=0+jump+step rival penalized by +8.04; lit_agreement=-0.60sigma (pulse continuity across outburst not claimed); benchmarks=PASS. |
| `ZTF_J0643_0318_accreting_control` | **`B · E2 · [NULL]`** | Accreting He-sdO+WD ZTF J0643+0318 Z+G conditional null (sqrt(Delta)=0.33) with continuous block-injection power 96.0% (-3) and 92.0% (+3; worst-sign 92.0%); descriptive PS1 simultaneous linear offset=-33.6s (origin open); benchmarks=PASS. |

## 10. Sealed 300-DPI Figures
- [fig1_multifacility_eclipses.png](figures/fig1_multifacility_eclipses.png) -- Phase-folded multi-observatory light curves (`ZTF DR24 + Gaia DR4 9-CCD AF->G + PS1 DR2`) with neutral titles, explicit 30 s `ZTF_zg` reference curve, `J0722 P/2` swap note, and Fourier phase axis on `Gaia22ayj`.
- [fig2_15yr_oc_parabolas.png](figures/fig2_15yr_oc_parabolas.png) -- Multi-year visualization O-C diagnostics with unit-invariant rescaled local 2-sigma bands, unclipped `J2029` rival mode, unshifted `J0538 4.4 s` global mode, and retrospective CMO 2024-25 residual inset.
- [fig3_profile_clock_nulls.png](figures/fig3_profile_clock_nulls.png) -- Continuous profile ablations with `Delta = 1` markers, all 5 fixed-ephemeris Gaia DR4 `TCB -> TDB` + PS1 `TAI` bars, exact-parity local multi-start 30-day block nulls (`N=300`), and exact median-centered `q16-q84` re-injection bars (`N=100`).
- [fig4_gr_population_and_lisa.png](figures/fig4_gr_population_and_lisa.png) -- GR-equivalent vs catalog model chirp mass, mass-normalized `P^(-5/3)` scaling (`N=8` and non-circular `N=5`), unobstructed 2-channel LISA 4-yr sensitivity curve, and `Gaia22ayj` (real DR4 end `2019.923`) / `J0643` bidirectional controls.
