# DEPENDENCY PROVENANCE REPORT
## Source-of-Truth Audit: `pan_governance_continental_2024/`

**Audited by:** Claude (Cowork mode), on behalf of Adela Beatriz Santos Domínguez
**Audit date:** 2026-05-14
**Folder audited:** `pandemic-latam-ml-clean/pan_governance_continental_2024/`
**Project:** Global Health Internalisation — Integrated Research Package

---

## 1. Audit Questions Answered

| Question | Verdict |
|----------|---------|
| Is the folder self-contained? | **YES** — with caveats (see §3) |
| Is it a filtered version of earlier work? | **YES** — explicitly filtered from 22-country original |
| Was ICI recalculated (not copied)? | **YES** — same formula, recalculated on new sample |
| Has it been internally audited? | **YES** — formal audit passed 2026-05-04 |
| Is it reliable as empirical source of truth? | **CONDITIONALLY YES** — R pipeline only; see §4 for limits |

**Overall verdict: `pan_governance_continental_2024/` IS the current empirical source of truth, with the following binding condition: only the R pipeline outputs (`rf_external_strict_R`) are clean. The Python pipeline contains documented circularity and must not be used.**

---

## 2. What This Folder Is

`pan_governance_continental_2024/` is a disciplined extension and refinement of the original `pandemic-latam-ml-clean/` pipeline. It is not a copy — it is a purposefully restructured workspace that:

- narrows the sample from 22 to **18 countries** (17 continental Latin American + Cuba);
- extends the temporal coverage from 2011–2023 to **2011–2024**;
- incorporates **real IHR e-SPAR data for 2024** for D1_legal (all 18 countries);
- incorporates **real WHA77 participation data for 2024** for D4_wha (8/18 countries);
- applies the **same ICI formula** as the original (see §3);
- maintains a full audit trail of imputation flags (302 flags documented).

The folder has its own config, raw data, scripts, model objects, outputs, and docs. The parent folder `pandemic-latam-ml-clean/` retains the original 22-country pipeline and should be treated as archival.

---

## 3. ICI Formula and Sample

**Formula (unchanged from original):**

```
ICI = 0.30 × D1_legal + 0.20 × D2_ratification + 0.15 × D3_fctc
    + 0.20 × D4_wha + 0.15 × D5_norm_change
```

**Sample:**
- **N countries:** 18 (ARG, BOL, BRA, CHL, COL, CRI, CUB, ECU, GTM, HND, MEX, NIC, PAN, PER, PRY, SLV, URY, VEN)
- **Excluded:** DOM, HTI, JAM, TTO (Caribbean island states; LOOCV errors of 15–21 pts in original panel)
- **Cuba inclusion justified:** LOOCV-MAE = 4.3 (best of Caribbean candidates); institutional profile consistent with continental sample
- **Years:** 2011–2024
- **N observations:** 252 (18 × 14)

**ICI range 2024:** 52.2 (NIC) to 85.0 (SLV). All values within [0, 100].

---

## 4. Data Provenance by Dimension

### D1_legal — Legal capacity IHR (weight 30%)
- **2011–2022:** e-SPAR/IHR from base panel
- **2023:** carry-forward from 2022 (IHR 2023 not available at closure)
- **2024: REAL DATA** — IHRScoreperCapacity_2024.xlsx, Capacity C.1
  - 8 countries with real changes vs. carry-forward: BOL(+20), PAN(+30), SLV(+20), VEN(+30), URY(+10), HND(+10), CRI(+10), PRY(+10)
  - ⚠ **SLV anomaly:** D1_legal jumped from 80 (carry-forward 2023) to 100 (real 2024), producing LOOCV-MAE = 14.4 for SLV. This is a structural discontinuity, not a data error. It suppresses SLV's predictive fit. **ICI_2024(SLV)=85.0 is real; its R² in LOOCV is −14.74.**

### D2_ratification — Treaty ratification (weight 20%)
- **All years 2024:** carry-forward 2023 (no new ratification sessions expected)
- Source: WHO/PAHO Treaty database

### D3_fctc — FCTC compliance (weight 15%)
- **All years 2024:** carry-forward 2023 + year_trend adjustment (+0.238/year average)
- Source: WHO FCTC Secretariat

### D4_wha — WHA participation (weight 20%)
- **8 countries: REAL DATA** — C_participation_clean_.xlsx (WHA77) + C_Exclusiones.xlsx
  - VEN = 0 (Art. 7 suspension; voting rights revoked at WHA77, confirmed in source file)
  - BRA, HND: 62.5 pts (leadership role)
  - BOL, CHL, CRI, CUB: 37.5 pts (participation, 1 event)
  - URY: 25.0 pts (administrative role)
- **10 countries:** carry-forward 2023

### D5_norm_change — Normative change (weight 15%)
- **2020–2021:** PANDEM-C index (real data)
- **2022:** transition value (65.0 for all countries)
- **2023–2024:** derived from V-Dem v15 indicators + expert coding
- **CRITICAL NOTE:** D5 in the R pipeline is built from `pandem_index` and `lex_emergency_score`. It does NOT use `ge_est`, `rl_est`, `gov_unified`, or `n_veto_players`. Those governance variables are external predictors, not ICI components. This is a critical distinction from the Python pipeline.

### External predictors (model variables)
| Source | 2024 data status |
|--------|-----------------|
| V-Dem v15 (libdem, polyarchy, etc.) | Real data |
| WGI (va, rl, rq, cc, ge, pv) | Real data (World Bank API) |
| WDI (pop, life expectancy, health exp) | Real data / partial carry-forward |
| log_gdp_pc | Carry-forward (CUB, VEN — no World Bank data) |
| v2exl_legitlead (V-Dem) | Carry-forward 2023 (V-Dem v15 no 2024 for this variable) |
| DPI variables (ideology, seats, etc.) | Carry-forward from DPI 2020 |
| populism_score | Carry-forward |

---

## 5. Anti-Circularity Status

**The R pipeline (rf_external_strict) is CLEAN.**

- Gate 2 passed (2026-05-04): 44 external predictors confirmed. No ICI component (D1–D5) used as predictor.
- `ny_gdp_pcap_pp_kd` excluded from model (NA for CUB/VEN); replaced by `log_gdp_pc`.
- `ghsi_score` correctly excluded from strict model.
- `v2ex_legconhog` excluded (skewed distribution; sensitivity only).
- `who_contrib_pc` excluded (time-invariant; sensitivity only).
- `wha_engagement` is used as a predictor in the strict R model. This is the base variable for D4, not D4 itself. The codebook justifies this as "allowed with caution." Downstream users should note this is a borderline decision.
- Script `00_audit_bootstrap_circularity.R` performs a programmatic STOP if any prohibited variable appears in the trained model's feature names.

**The Python pipeline is CIRCULAR and must not be used.**

- `D5_reform_cap` (Python) is built from `ge_est`, `rl_est`, `gov_unified`, `n_veto_players` — the same variables used as external predictors. This contaminates D5 in the Python ICI.
- `health_capacity` (Python) contains `spar_cap1` (= D1_legal) at 50% weight — creating a circular predictor with r = 0.732 against ICI.
- `spar_cap1` appears directly in Python SHAP as a predictor. This is circular.
- All Python SHAP results and Python ICI values must be treated as methodologically invalid.

---

## 6. Validation Performance

| Version | RMSE | MAE | R² | N |
|---------|------|-----|----|---|
| Original (22 countries, 2011–2023) | 10.82 | 8.94 | 0.072 | 286 |
| Continental base (18 countries, 2011–2023) | 8.994 | 7.223 | 0.057 | 216 |
| Continental + Cuba, carry-forward | 8.965 | 7.309 | 0.086 | 252 |
| **Continental + Cuba, real D1+D4 ★** | **9.016** | **7.194** | **0.044** | **252** |

**Validation method:** Leave-One-Country-Out Cross-Validation (LOOCV), 18 iterations.
**Each fold:** trained on 17 countries, evaluated on the 18th.
**No data leakage** between train/test confirmed.

### Per-country LOOCV-MAE (final version)
Countries with LOOCV-MAE ≤ 5 (acceptable fit): MEX (3.3), PAN (3.9), BRA (4.3), CUB (4.3), URY (4.5), COL (5.0), GTM (5.0).
Countries with LOOCV-MAE > 10 (poor fit): ARG (12.4), SLV (14.4; structural discontinuity).

### Critical performance interpretation
The overall R² of 0.044 is near zero. This means **the random forest model does not strongly generalise across countries** when each country is excluded. The model's main signal is likely path-dependence (within-country trajectory) rather than cross-national transferability. The PHASE2 validation template (`05_docs/PHASE2_VALIDATION_AND_STRATEGY_REPORT.md`) contains unfilled tables — baseline comparison and temporal validation outputs are not yet generated. These gaps mean:

- We cannot confirm whether Model C beats a lag-1 persistence baseline.
- We cannot confirm whether temporal validation meets "ACCEPTABLE" threshold.
- The project documentation correctly flags this: "If Model C does not beat lag-1 persistence: *The main signal is path dependence rather than transferable cross-country prediction.*"

---

## 7. File Registry — Confirmed Source-of-Truth Outputs

| File | Status | Use |
|------|--------|-----|
| `01_data/processed/panel_with_ICI_2024.csv` | ✅ Verified | Full panel (252 obs, all ICI variables) |
| `01_data/processed/panel_with_ICI_base18.csv` | ✅ Verified | 2011–2023 base panel |
| `01_data/codebook/variable_roles.csv` | ✅ Verified | Variable classification, circularity flags |
| `01_data/raw/espar_ihr_2024_raw.csv` | ✅ Real 2024 | Source for D1_legal 2024 |
| `01_data/raw/vdem_raw_2011_2024.csv` | ✅ Real (V-Dem v15) | External predictors |
| `01_data/raw/wgi_raw_2011_2024.csv` | ✅ Real (WB API) | External predictors |
| `01_data/raw/wdi_raw_2011_2024.csv` | ✅ Real (WB WDI) | External predictors |
| `04_outputs/tables/ici_2024_country_summary_R.csv` | ✅ Verified | ICI 2024 by country with components |
| `04_outputs/tables/loocv_overall_metrics_full2024_updated_R.csv` | ✅ Verified | LOOCV metrics (RMSE, MAE, R²) |
| `04_outputs/tables/loocv_predictions_full2024_updated_R.csv` | ✅ Verified | Per-country LOOCV predictions |
| `04_outputs/tables/feature_importance_full2024_updated_R.csv` | ✅ Verified | Feature importance (RF permutation) |
| `04_outputs/tables/model_comparison_versions_R.csv` | ✅ Verified | Cross-version comparison |
| `04_outputs/tables/strategic_configuration_assignments_R.csv` | ✅ Verified | Cluster assignments (k-medoids) |
| `04_outputs/_audit/audit_report_continental_2024.md` | ✅ Internal audit | Five gates passed (2026-05-04) |
| `04_outputs/_audit/audit_summary_2024.csv` | ✅ Verified | Imputation flags by variable |
| `04_outputs/_audit/imputation_flags_2024.csv` | ✅ Verified | 302 imputation flags |
| `03_models/rf_external_strict_R.rds` | ✅ Verified | Clean model object |

**Do not use without caveats:** Python pipeline outputs, PHASE2 tables with unfilled blanks.

---

## 8. Limitations Summary (for downstream use)

1. **Near-zero global R²:** The model does not strongly generalise cross-nationally. Predictive claims must be framed as exploratory.
2. **Carry-forward saturation:** D2, D3, D5, and most DPI variables carry forward from earlier years into 2024. Year 2024 is therefore the strongest year for ICI components (D1, D4 are real) but weaker for the model's predictors.
3. **wha_engagement as predictor:** This is the base variable for D4. Its inclusion in the R strict model is a documented borderline decision. Sensitivity analyses should test its removal.
4. **SLV structural break:** The ICI 2024 = 85.0 for El Salvador is grounded in real IHR data but creates a LOOCV anomaly. This country should be treated as an outlier in any cross-national regression or machine learning inference.
5. **PHASE2 gaps:** Baseline comparison and temporal validation scripts have not been executed with final outputs. The PHASE2 report template contains unfilled tables.
6. **No causal identification:** This is a predictive/descriptive exercise. No causal effects are identified or claimed.

---

*End of report. Proceed to STEP 2 (EMPIRICAL_CORE_SUMMARY.md) using the confirmed outputs listed in §7.*
