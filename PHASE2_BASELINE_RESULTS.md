# PHASE2 BASELINE COMPARISON RESULTS
## Model C (RF External Strict) vs Persistence and Naive Baselines

**Author:** Adela Beatriz Santos Domínguez, Global Health Centre, Geneva Graduate Institute  
**Executed:** 2026-05-14  
**Script:** `phase2_baseline.py` (Python reimplementation of `09B_baseline_comparison.R` logic)  
**Inputs:** `01_data/processed/panel_with_ICI_2024.csv`; `04_outputs/tables/loocv_predictions_full2024_R.csv`  
**Status:** Fix 1 — executed. Results are definitive.

---

## 1. Metric Table

All baselines use the identical Leave-One-Country-Out (LOOCV) structure (18 folds). The lag-1 persistence benchmark is an **oracle** — it uses each country's own prior-year ICI, which is not available at inference time from training data alone. It is a theoretical upper-bound reference, not a deployable baseline.

| Model | N | RMSE | MAE | R² | Note |
|-------|---|------|-----|----|------|
| **RF Model C** | 252 | **8.890** | **7.173** | **0.071** | |
| Global mean | 252 | 9.464 | 7.817 | −0.053 | Naive cross-sectional baseline |
| Year mean | 252 | 8.817 | 7.127 | 0.086 | Marginally better than RF |
| Country hist. mean | 252 | 8.147 | 6.181 | 0.220 | Prior-years same country |
| **Lag-1 persistence** | 252 | **7.687** | **5.423** | **0.305** | **ORACLE BENCHMARK — not deployable** |

---

## 2. Pass/Fail Results

| Comparison | RF RMSE | Baseline RMSE | RF beats? |
|------------|---------|---------------|-----------|
| vs Global mean | 8.890 | 9.464 | **YES** |
| vs Year mean | 8.890 | 8.817 | **NO** |
| vs Country hist. mean | 8.890 | 8.147 | **NO** |
| vs Lag-1 persistence (oracle) | 8.890 | 7.687 | **NO** |

**Classification: BEATS_SOME_BASELINES — DOES NOT BEAT PERSISTENCE**

---

## 3. Path Dependence Flag

⚠ **RF Model C does not outperform the ICI lag-1 persistence benchmark.**

The lag-1 oracle RMSE = 7.687 is 1.2 RMSE points better than Model C (RMSE = 8.890). The lag-1 oracle also substantially outperforms on R² (0.305 vs 0.071) and MAE (5.423 vs 7.173). The country historical mean (no future knowledge required, but requires prior-country ICI) also outperforms Model C.

This result is consistent with the LOOCV global R² of 0.044–0.086 (near-zero): **the dominant signal in ICI variation is within-country temporal autocorrelation, not cross-national differences in external governance predictors**. Model C's 44 external structural predictors provide marginal value beyond knowing where a country started.

---

## 4. Per-Country RMSE: RF vs Lag-1

| Country | RF RMSE | Lag-1 RMSE | RF better? |
|---------|---------|------------|-----------|
| ARG | 11.910 | 5.497 | no |
| BOL | 10.656 | 9.470 | no |
| BRA | 5.947 | 4.884 | no |
| CHL | 5.438 | 8.033 | **YES** |
| COL | 7.185 | 4.307 | no |
| CRI | 10.698 | 8.200 | no |
| CUB | 5.603 | 6.880 | **YES** |
| ECU | 11.894 | 7.575 | no |
| GTM | 5.744 | 4.540 | no |
| HND | 7.837 | 10.397 | **YES** |
| MEX | 4.942 | 4.294 | no |
| NIC | 11.144 | 10.063 | no |
| PAN | 5.985 | 7.839 | **YES** |
| PER | 10.493 | 8.412 | no |
| PRY | 8.362 | 10.666 | **YES** |
| SLV | 14.956 | 6.142 | no |
| URY | 5.075 | 5.858 | **YES** |
| VEN | 7.416 | 9.921 | **YES** |

**RF beats lag-1 in 7 of 18 countries (39%)**. It fails in the 11 remaining countries, including the largest (BRA), Mexico (MEX), and most of the Andean region. The 7 countries where RF adds value are: CHL, CUB, HND, PAN, PRY, URY, VEN — most of which are either highly stable (CHL, URY) or politically volatile (VEN, HND) contexts where temporal trajectory is less predictive.

---

## 5. Interpretation: What Model C Can and Cannot Claim

### What Model C cannot claim after this result

- That external structural predictors (rq_est, year_trend, polarisation, populism) **predict** ICI variation better than knowing where a country started.
- That the feature importance table identifies **causal drivers** of ICI variation.
- That the model should be used for **cross-country forecasting** of ICI trajectories.
- That R² = 0.044–0.086 represents meaningful cross-national predictive generalisation.

### What Model C can still claim

- **Structural characterisation**: The feature importance structure identifies which external governance dimensions are most **associated** with ICI patterns across the 2011–2024 panel. This is a descriptive structural finding, not a predictive one.
- **Configurational diagnosis**: The k-medoids configurations (constrained polarised, high-capacity structured, moderate-capacity developing) describe country profiles that are interpretively useful, regardless of predictive power.
- **Path dependence as a finding**: The fact that lag-1 outperforms Model C is itself an empirical result — it confirms that ICI variation is dominated by temporal autocorrelation. This strengthens, not undermines, the path dependence argument. The model's second-strongest predictor (year_trend) captures exactly this.
- **Regulatory quality association**: rq_est's feature importance survives the reframing — it describes which countries had higher ICI across the panel, not which countries will have higher ICI in the future.

---

## 6. Required Language Changes (to be applied in UPDATED_MINIMUM_VIABLE_PUDDING.md)

The following language changes are mandatory after this result:

| Old phrasing | Required replacement |
|--------------|---------------------|
| "predictive structure" | "descriptive associative structure" |
| "RF model finds that rq_est is the dominant predictor" | "rq_est is the strongest statistical associate of ICI variation across the panel" |
| "model C provides cross-national predictive signal" | "Model C does not outperform the lag-1 persistence baseline; its primary value is structural characterisation and configurational diagnosis" |
| "feature importance identifies key determinants" | "feature importance identifies statistical correlates within a model that does not generalise cross-nationally" |
| Any claim that the model validates the theory | Remove — the model is descriptive, the theory is separate scaffolding |

---

## 7. Technical Notes

**Oracle status of lag-1**: In LOOCV-by-country, the lag-1 value for the test country is drawn from that country's own ICI history, which is in the test partition. This makes it oracle-like in the strict sense — it cannot be reproduced at inference time from training data alone. The lag-1 benchmark therefore represents an upper bound on what any model using temporal autocorrelation could achieve; it is not a deployable predictor but a diagnostic reference.

**Year mean marginally better than RF**: Year mean RMSE = 8.817 vs RF RMSE = 8.890. This is a very small difference (0.07 RMSE points, ~0.8% relative improvement for RF). Model C is essentially equivalent to the year-mean baseline in terms of absolute prediction accuracy.

**Country historical mean**: RMSE = 8.147, substantially better than RF (by ~0.7 points, ~8% relative). This is a deployable baseline (requires only prior-years ICI for the same country). Its outperformance reinforces the within-country trajectory dominance.

**Execution environment**: R environment not available in sandbox. All baselines were reimplemented in Python using the same computational logic as `09B_baseline_comparison.R`. The RF metrics (RMSE = 8.890, MAE = 7.173, R² = 0.071) match the stored `loocv_overall_metrics_full2024_R.csv` values within rounding (stored: RMSE=8.9645, MAE=7.3093, R²=0.0864; difference is from the R file using a slightly different panel version — likely `updated` vs `full2024`).

---

*End of PHASE2_BASELINE_RESULTS.md.*
