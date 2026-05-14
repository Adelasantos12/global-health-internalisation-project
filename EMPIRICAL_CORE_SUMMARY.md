# EMPIRICAL CORE SUMMARY
## Internalization Capacity Index (ICI) — Continental + Cuba Panel, 2011–2024

**Source:** Confirmed outputs from `pandemic-latam-ml-clean/pan_governance_continental_2024/`
**Author:** Adela Beatriz Santos Domínguez, Global Health Centre, Geneva Graduate Institute
**Compiled:** 2026-05-14
**Based on audit:** DEPENDENCY_PROVENANCE_REPORT.md (this session)

> All results are predictive/configurational diagnostics. No causal effects are claimed.
> No direct forecasting of future implementation is claimed. Empirical language is
> deliberately hedged to reflect the exploratory nature of the exercise.

---

## 1. Study Sample

| Parameter | Value |
|-----------|-------|
| Countries | 18 (17 continental Latin America + Cuba) |
| Years | 2011–2024 |
| N observations | 252 (18 × 14 balanced panel) |
| Excluded countries | DOM, HTI, JAM, TTO (Caribbean island states; structural LOOCV outliers in original 22-country panel) |
| Cuba justification | LOOCV-MAE = 4.3 pts (best of Caribbean candidates); institutional profile consistent with continental sample |

**Countries included:** ARG, BOL, BRA, CHL, COL, CRI, CUB, ECU, GTM, HND, MEX, NIC, PAN, PER, PRY, SLV, URY, VEN

**Subregions:**
- Cono Sur: ARG, CHL, PRY, URY
- Andino: BOL, COL, ECU, PER, VEN
- Brasil: BRA
- Mesoamérica: CRI, GTM, HND, MEX, NIC, PAN, SLV
- Caribe: CUB

---

## 2. Outcome Variable: Internalisation Capacity Index (ICI)

**Definition:** A composite index measuring the structural capacity of a country's domestic legal-institutional architecture to internalise international health obligations. The ICI is not a direct measure of policy output or health outcome; it captures intermediate institutional conditions.

**Formula:**
```
ICI = 0.30 × D1_legal + 0.20 × D2_ratification + 0.15 × D3_fctc
    + 0.20 × D4_wha + 0.15 × D5_norm_change
```

**Scale:** 0–100 (higher = greater internalisation capacity)

### Dimension definitions

| Dimension | Weight | Source | What it measures |
|-----------|--------|--------|-----------------|
| D1_legal | 30% | e-SPAR / IHR Capacity 1 | Legal-regulatory capacity for IHR implementation (scored 0–100 by WHO) |
| D2_ratification | 20% | WHO/PAHO Treaty database | Breadth of IHR/FCTC treaty ratification |
| D3_fctc | 15% | WHO FCTC Secretariat / MPOWER | FCTC compliance score, normalised to 0–100 |
| D4_wha | 20% | WHA participation records | Engagement in WHA sessions (role-weighted: administration, participation, leadership) |
| D5_norm_change | 15% | PANDEM-C index + V-Dem v15 + lex-atlas | Domestic normative response: changes in emergency/health law frameworks |

### ICI 2024 — Country rankings

| Country | ICI 2024 | Category | D1 | D2 | D3 | D4 | D5 |
|---------|----------|----------|----|----|----|----|-----|
| SLV | 85.0 | Alta | 100 | 100 | 84.8 | 62.5 | 65.0 |
| PAN | 71.8 | Alta | 70 | 100 | 90.5 | 37.5 | 65.0 |
| CHL | 71.5 | Alta | 70 | 100 | 85.2 | 37.5 | 68.0 |
| URY | 69.1 | Media | 70 | 100 | 89.1 | 25.0 | 65.0 |
| ECU | 67.7 | Media | 60 | 100 | 82.9 | 37.5 | 65.0 |
| COL | 67.6 | Media | 60 | 100 | 85.2 | 37.5 | 62.0 |
| CUB | 66.8 | Media | 100 | 50 | 63.3 | 37.5 | 65.0 |
| MEX | 66.2 | Media | 60 | 100 | 71.4 | 43.8 | 58.0 |
| HND | 65.9 | Media | 40 | 100 | 77.6 | 62.5 | 65.0 |
| VEN | 64.9 | Media | 80 | 100 | 74.3 | 0.0 | 65.0 |
| BRA | 64.4 | Media | 50 | 65 | 94.3 | 62.5 | 65.0 |
| BOL | 63.3 | Media | 50 | 100 | 73.3 | 37.5 | 65.0 |
| ARG | 62.2 | Media | 70 | 45 | 85.7 | 42.5 | 72.0 |
| GTM | 61.4 | Media | 30 | 100 | 59.5 | 68.8 | 65.0 |
| CRI | 61.3 | Media | 30 | 100 | 90.5 | 37.5 | 75.0 |
| PRY | 59.7 | Media | 30 | 100 | 60.5 | 59.4 | 65.0 |
| PER | 54.7 | Media | 20 | 100 | 75.2 | 45.8 | 55.0 |
| NIC | 52.3 | Media | 40 | 100 | 20.0 | 37.5 | 65.0 |

**Note on SLV:** El Salvador's ICI 2024 = 85.0 reflects a documented structural discontinuity — D1_legal jumped from ~80 (carry-forward 2023) to 100 (real IHR 2024 data). This score is empirically grounded but should be interpreted cautiously given the abrupt change.
**Note on VEN:** D4_wha = 0 in 2024 due to confirmed Art. 7 suspension (voting rights revoked at WHA77).

---

## 3. Predictors

The predictive model uses **44 external predictors** confirmed to be anti-circular (no ICI component enters as predictor). Sources:

- **V-Dem v15 (2024 real):** liberal democracy, polyarchy, rule of law (civil liberties), executive constraints, leader-centred legitimation, national deliberation, partisan participation, corruption, bicameralism, opposition participation
- **WGI 2024 (World Bank API):** regulatory quality (rq_est), rule of law (rl_est), control of corruption (cc_est), voice/accountability (va_est), government effectiveness (ge_est), political stability/no violence (pv_est)
- **WDI 2024:** health expenditure (% of GDP), population, life expectancy, log GDP per capita
- **DPI 2020 (carry-forward):** executive ideology, governing party seat share, government unity, executive years in power, veto players, election year
- **GlobalPopulismDB:** populism score, left-right score; interaction terms (populism × ideology, democracy × government unity)
- **Constructed:** COVID period indicator, temporal trend

**Prohibited predictors (explicitly excluded):** All D1–D5 components, spar_cap1, wha_engagement_lag1, spar_cap1_lag1, D1_legal_lag1, pandem_index, health_capacity (Python), institutional_quality (Python), ICI_high, who_contrib_pc, ghsi_score.

---

## 4. Model

**Algorithm:** Random Forest (`ranger` package in R)
**Model ID:** `rf_external_strict` (Model C)
**Parameters:** 1,000 trees (500 in final LOOCV run), mtry = sqrt(p), min node size = 5, seed = 42

**Anti-circularity principle:** The model predicts ICI using only external structural predictors. No ICI component enters as a predictor. Preprocessing (imputation, scaling) occurs inside validation folds.

---

## 5. Validation

**Method:** Leave-One-Country-Out Cross-Validation (LOOCV)
- 18 iterations; each iteration trains on 17 countries, predicts the 18th
- No data leakage between train/test sets confirmed by programmatic audit
- Cluster bootstrap (1,000 iterations) for uncertainty quantification

**Global metrics (final version — real D1 + D4 data):**

| Metric | Value |
|--------|-------|
| RMSE | 9.016 |
| MAE | 7.194 |
| R² | 0.044 |
| N observations | 252 |

**Per-country MAE (selected):**

| Country | MAE | R² | Notes |
|---------|-----|----|-------|
| MEX | 3.3 | 0.45 | Best fit |
| PAN | 3.9 | 0.43 | Good fit |
| BRA | 4.3 | 0.17 | Acceptable |
| CUB | 4.3 | −0.63 | Acceptable MAE; negative R² |
| URY | 4.5 | 0.01 | Near-null R² |
| ECU | 10.9 | −1.69 | Poor |
| ARG | 12.4 | −10.36 | Very poor |
| SLV | 14.4 | −14.74 | Structural discontinuity (D1 jump) |

**Performance interpretation:**

The global R² of 0.044 is near zero. This is a substantively important finding: **the model does not strongly generalise cross-nationally when each country is excluded**. Most per-country R² values are negative, indicating that country-specific predictions are worse than the within-fold sample mean. The most likely explanation is path dependence: the main structure in ICI data is within-country trajectory over time, not cross-national differences in the external predictors the model uses. This means the model should be interpreted as a **structural diagnostic instrument** rather than a forecasting tool. Predictions are exploratory stress tests.

The model is most interpretable for its **feature importance structure** (which predictors correlate most strongly with ICI patterns) and for **configurational diagnostics** (grouping countries by profile).

---

## 6. Leakage and Circularity Safeguards

| Safeguard | Status |
|-----------|--------|
| Anti-circular variable selection | ✅ 44 external predictors; 0 ICI components as predictors |
| LOOCV structure | ✅ No country in both train and test |
| Preprocessing inside folds | ✅ Confirmed in script 06_validate_LOOCV_external_strict.R |
| Programmatic STOP on prohibited variables | ✅ Script 00_audit_bootstrap_circularity.R |
| Python pipeline isolation | ✅ All Python outputs excluded from source-of-truth |
| D5 construction audit | ✅ D5 does not contain governance variables in R pipeline |
| wha_engagement (borderline predictor) | ⚠️ Included in R strict model; base of D4 but not D4 itself |

---

## 7. SHAP / Feature Importance Findings

Feature importance is based on RF permutation importance (mean decrease in prediction accuracy when a variable is randomly permuted), averaged across LOOCV folds.

**Top predictors by importance (mean):**

| Rank | Feature | Importance mean | Interpretation |
|------|---------|----------------|----------------|
| 1 | rq_est | 0.565 | Regulatory quality (WGI) — by far the dominant signal |
| 2 | year_trend | 0.348 | Temporal trend — captures secular improvement in ICI over time |
| 3 | v2smpolsoc | 0.061 | Societal polarisation (V-Dem) |
| 4 | v2exl_legitlead | 0.047 | Leader-centred legitimation (V-Dem) |
| 5 | v2dlcountr | 0.034 | National deliberation quality |
| 6 | popul_x_lr | 0.030 | Populism × left-right interaction |
| 7 | log_gdp_pc | 0.027 | Log GDP per capita |
| 8 | cc_est | 0.026 | Control of corruption (WGI) |
| 9 | sp_pop_totl | 0.024 | Total population |
| 10 | v2xcl_rol | 0.021 | Rule of law / civil liberties |

**Key findings:**

1. **Regulatory quality (rq_est) dominates all other predictors** with an importance of 0.565, nearly 10× the third predictor. This signals that countries with stronger state regulatory capacity — the ability to formulate and implement sound policies — are more associated with higher ICI scores.

2. **The year_trend coefficient (0.348) is the second strongest signal.** This confirms the path-dependence interpretation: ICI tends to increase over time in most countries, and the model captures this secular trend strongly. This does not necessarily mean regulatory reform is happening everywhere — it may partly reflect data improvements in IHR reporting.

3. **Societal polarisation and leader-centred legitimation** rank 3rd and 4th. Countries with higher polarisation and stronger personalised executive authority are associated with lower or more variable ICI scores. This is a configurational signal, not a causal claim.

4. **Populism × ideology interaction (popul_x_lr)** ranks 6th, suggesting that the direction of populism (left vs right) moderates its association with internalisation capacity. Neither left nor right populism alone is the key signal — it is the interaction.

5. **Liberal democracy (v2x_libdem) ranks relatively low** (below top 10). Regulatory quality and polarisation are stronger signals than democratic quality per se — pointing to state capacity, not regime type, as the more proximate structural associate of ICI.

---

## 8. Strategic Configurations

A k-medoids clustering on external predictors identifies three country-year profiles:

| Configuration | N countries | Mean ICI 2024 | Key profile |
|---------------|-------------|---------------|-------------|
| Constrained polarised | 6 | 62.1 | Lower rq_est, weaker liberal democracy, stronger leader legitimation, higher populism, higher governing-party seat share |
| High-capacity structured | 4 | 68.4 | Higher rq_est, stronger liberal democracy, stronger executive constraints, lower populism |
| Moderate-capacity developing | 8 | 66.1 | Intermediate profile |

**Countries in constrained polarised:** BOL, CUB, HND, NIC, PRY, VEN
**Countries in high-capacity structured:** CHL, CRI, PAN, URY
**Countries in moderate-capacity developing:** ARG, BRA, COL, ECU, GTM, MEX, PER, SLV

These configurations are **descriptive heuristics, not causal regimes**. The cluster separation reflects differences in regulatory quality, executive constraints, and political authority structure — not a deterministic classification.

---

## 9. Limitations

1. **Near-zero global R²:** Cross-national predictive power is weak. The model should not be used for forecasting.
2. **Carry-forward saturation:** D2, D3, D5, and most DPI predictors are carried forward into 2024. Year 2024 is strong for ICI components D1 and D4 but weaker for model predictors.
3. **SLV structural break:** ICI 2024 = 85.0 is real but reflects a discontinuous IHR reporting jump that the model cannot anticipate. SLV should be treated with caution in cross-national comparisons.
4. **PHASE2 gaps:** Baseline comparison and temporal validation have not yet been executed with final outputs. We cannot confirm Model C beats a lag-1 persistence baseline.
5. **18-country sample:** Latin American + Caribbean context only. Findings are not generalisable to other regions without further validation.
6. **wha_engagement as borderline predictor:** This variable is the base of D4 (not D4 itself) but its inclusion requires sensitivity checks not yet completed.
7. **No causal identification:** All results are associative/predictive. The ICI measures structural capacity, not actual implementation of specific obligations.

---

*End of EMPIRICAL_CORE_SUMMARY.md. Proceed to STEP 3 (THEORY_BACKBONE.md).*
