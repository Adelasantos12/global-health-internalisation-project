# UPDATED MINIMUM VIABLE PUDDING
## Integrated Research Package — Global Health Obligation Internalisation
### Version 2 — Post-Fix Corrections Applied

**Author:** Adela Beatriz Santos Domínguez, Global Health Centre, Geneva Graduate Institute  
**Original date:** 2026-05-14 | **Updated:** 2026-05-14  
**Status:** Working document — four methodological fixes applied (see Change Log below)

> **How to read this:** This document supersedes MINIMUM_VIABLE_PUDDING.md for citation purposes.
> The source documents (EMPIRICAL_CORE_SUMMARY.md, DYNAMIC_INSTITUTIONAL_PROPAGATION_MODEL.md,
> systems_mapping/) retain their original analysis for provenance. This version corrects
> four specific claims. The rest is unchanged.
>
> **Change log (bottom of document):** Every change is documented with the original text,
> the corrected text, and which fix it applies.

---

## 1. Research Problem

### What we are trying to explain

International health obligations — the IHR 2005, FCTC, WHA resolutions, and the WHO Pandemic Agreement — create legal commitments for states. But formal commitment and operational implementation are not the same thing. A country can ratify every relevant treaty and still lack the domestic legal-institutional infrastructure to convert those obligations into functioning health emergency systems.

This project asks: **what domestic legal-institutional architecture determines whether international health obligations become durable domestic capacity?**

### Why this matters now

The WHA77.17 amendments to the IHR (2024) and the adoption of the WHO Pandemic Agreement (2025) have added new and more demanding obligations. States now face requirements for National IHR Authorities, sustainable financing mechanisms, equitable access frameworks, and participation in review committees that did not exist a decade ago. Knowing which domestic structural conditions make these obligations more or less likely to be effectively internalised is directly policy-relevant.

### What we are not claiming

This project does not establish causal effects. It does not predict future pandemics. It does not evaluate whether any specific country is compliant with the IHR or any other instrument. It does not produce legal opinions. All empirical results are associative and exploratory.

---

## 2. Empirical Core

### What we measured

The **Internalization Capacity Index (ICI)** is a composite index measuring the structural capacity of a country's domestic legal-institutional architecture to internalise international health obligations. Scale: 0–100. Weights are researcher-assigned (0.30/D1; 0.20/D2; 0.15/D3; 0.20/D4; 0.15/D5) and have not been empirically validated against alternative weighting schemes.

### Sample

18 Latin American + Cuban countries, 2011–2024. N = 252 panel observations.

### Key results

**ICI 2024 range:** 52.3 (NIC) to 85.0 (SLV). Most countries cluster between 60–70 (medium capacity).

**What the machine learning model finds:** A Random Forest model trained on 44 external structural predictors (anti-circular design) was validated by Leave-One-Country-Out Cross-Validation (LOOCV).

- **#1 associate: Regulatory quality (rq_est, WGI).** Statistical importance 0.565. Countries with stronger state regulatory capacity are strongly associated with higher ICI scores across the panel.
- **#2 associate: Temporal trend (year_trend).** Importance 0.348. The main structure in ICI data is within-country trajectory over time, not cross-national differences in governance predictors.
- **#3–6 associates:** Societal polarisation (v2smpolsoc), leader-centred legitimation (v2exl_legitlead), national deliberation quality (v2dlcountr), and populism × ideology interaction (popul_x_lr).

> *[Fix 1 applied]* **Critical validation result:** Model C does **not** outperform the lag-1 persistence baseline (ICI predicted by prior year's ICI). LOOCV results: RF RMSE = 8.890 vs lag-1 RMSE = 7.687; RF MAE = 7.173 vs lag-1 MAE = 5.423. Model C beats only the global-mean naive baseline. The year-mean baseline (RMSE = 8.817) also outperforms Model C. **Classification: BEATS_SOME_BASELINES — DOES NOT BEAT PERSISTENCE.**
>
> **Implication:** Model C is a **structural characterisation and configurational diagnostic instrument**, not a cross-country forecasting model. Feature importance findings describe statistical correlates in a model with near-zero cross-national predictive power. They are not validated predictors of future ICI trajectories.

**Strategic configurations (k-medoids clustering, k=3; choice not formally validated):**
- *Constrained polarised* (BOL, CUB, HND, NIC, PRY, VEN): lower regulatory quality, stronger executive legitimation, higher populism. Mean ICI = 62.1.
- *High-capacity structured* (CHL, CRI, PAN, URY): higher regulatory quality, stronger executive constraints, lower populism. Mean ICI = 68.4.
- *Moderate-capacity developing* (ARG, BRA, COL, ECU, GTM, MEX, PER, SLV): intermediate profile. Mean ICI = 66.1.

**Source documents:** `EMPIRICAL_CORE_SUMMARY.md`; `PHASE2_BASELINE_RESULTS.md`

---

## 3. Theory Backbone

### Core claim

International health obligations do not implement themselves. They must be converted through domestic legal-institutional architectures operating as complex adaptive systems. The conversion occurs in five stages: signal arrival (treaty ratification, WHA engagement) → legal anchoring → administrative coordination → legislative oversight and feedback → implementation durability.

### Why complex adaptive systems?

Because domestic governance systems are not unitary actors. They are multi-agent, feedback-laden, path-dependent, and non-linear. A building-block perspective (Holland 1992) explains why countries with accumulated institutional capacity find future internalisation cheaper (Arthur 1994; Sterman 2000). A leverage-point perspective (Meadows 2008) motivates the BPE-ICR prototype — though the prototype implements network reachability analysis, not Meadows-style leverage point identification.

### Why compliance theory?

Because ratification without anchoring is the central empirical problem. Koh's (1997) transnational legal process sequence — interaction → interpretation → internalisation — maps directly onto the ICI dimensions. Chayes & Chayes (1995) explain why: most non-compliance is capacity-based, not wilful.

### What the empirical findings support

The dominance of rq_est in statistical importance is consistent with state capacity arguments. However, Model C does not outperform the lag-1 persistence baseline, which means the feature importance structure describes associative patterns, not predictors with confirmed cross-national validity. The CAS framing remains theoretically motivated; it is not independently tested in this project's data.

**Source document:** `THEORY_BACKBONE.md`

---

## 4. Visual Metaphor

### The institutional circulatory / immune system

Domestic internalisation works like a biological system that receives, routes, and stores signals from the environment.

| Biological element | Institutional analogue |
|---|---|
| Signal (pathogen / antigen) | International health obligation |
| Receptor | Legal anchoring |
| Transmission node | Focal-point mandate |
| Circulation | Administrative coordination |
| Monitoring / correction | Legislative oversight |
| Feedback | Reporting capacity |
| Institutional memory | Implementation durability |
| Emergency response (innate) | Executive bypass |
| Signal loss | Weak anchoring → no downstream propagation |

**Note on executive bypass:** The innate-response analogy does not imply that executive bypass deterministically forecloses institutional development. Executive actors may bypass in acute crises while also building institutional circuits in normal periods. The metaphor describes a structural risk, not a deterministic outcome.

**Limits:** The metaphor is rhetorical and analytical — it is not a causal model. Institutions are designed and politically contested in ways that biological systems are not.

**Source document:** `STORYTELLING_METAPHOR.md`

---

## 5. Mexico Legal Illustration

### Why Mexico

Mexico is in the moderate-capacity developing configuration (ICI 2024 = 66.2). Its LOOCV-MAE = 4.942 is one of the lowest in the 18-country sample — indicating a highly predictable within-country ICI trajectory. It has full treaty ratification (D2 = 100) but only moderate legal framework capacity (D1_legal = 60). This D2–D1 gap is the core theoretical problem illustrated in concrete legal terms.

### What NormTrace finds (preliminary, AI-assisted, requires expert validation)

**45 IHR 2005 obligations mapped against 18 federal instruments.**

> *[Fix 7 applied]* The overall average (1.76/5) obscures important heterogeneity. Disaggregated by obligation category:

| Category | N | Mean | Level 0–1 | Level 2 | Level 3+ |
|----------|---|------|-----------|---------|---------|
| Procedural Obligations | 4 | **1.00** | 75% | 25% | 0% |
| PoE & Traveller Measures | 23 | 1.74 | 30% | 61% | 9% |
| Core Capacities | 12 | 1.83 | 25% | 67% | 8% |
| Governance & Coordination | 3 | 2.00 | 33% | 33% | 33% |
| Rights Safeguards | 3 | **2.33** | 0% | 67% | 33% |
| **Overall** | 45 | 1.76 | 31% | 58% | 11% |

**Key disaggregated findings:**
- Procedural obligations are the weakest category (mean 1.00): no domestic self-assessment mandate (IHR-OBL-011, Level 0 full gap); no codified biological substances transport procedure (Level 0/1).
- PoE & Traveller Measures (51% of all obligations) are governed predominantly by the 1985 Reglamento Sanidad Internacional — not updated for IHR 2005. Updating this single instrument would directly affect the anchoring of approximately half of all mapped obligations.
- Rights Safeguards are the strongest category (mean 2.33), driven by Mexico's data protection law (LGPDPPSO, 2025) providing level-3 anchoring for Art. 45. This reflects non-IHR law providing IHR-functional coverage.
- Governance & Coordination: NFP designation is level 3 (Art. 4; DGE, Reglamento Interior SS 2025); but periodic review (Art. 43(6)) and inter-state collaboration (Art. 44(1)) are weak.

**Structural strengths:** NFP designation (level 3); airport/port designation (level 3); notification chain for Art. 6(1) (level 3); data protection framework (level 3).

**Critical vulnerability:** The 1985 Reglamento anchors PoE obligations at levels 1–2 through outdated standards. Its modernisation is the highest-priority structural repair identified by this preliminary analysis.

**Source documents:** `MEXICO_LEGAL_ILLUSTRATION.md`; `NORMTRACE_DISAGGREGATED_ANCHORING.md`

---

## 6. Propagation Model

### System structure (21 nodes, 31 edges)

The propagation model formalises the conversion chain as a directed graph. Nodes represent institutional components; edges represent theorised influence pathways with sign, intensity, and evidence basis.

**Five feedback loops identified:**

| Loop | Type | Nodes | Grounding |
|------|------|-------|-----------|
| FL-1: Path Dependence | Reinforcing (+) | ICI ↔ Durability | year_trend in ML (associative) |
| FL-2: Regulatory Quality | Reinforcing (+) | Legal → RQ → ICI → Durability → RQ | Theoretical; closing edge unconfirmed |
| FL-3: Deliberation-Monitoring | Balancing (−) | Reporting → WHA → Int'l pressure → Legal | Theoretical; not modelled in BPE-ICR graph |
| FL-4: Executive Bypass | Conditional (±) | Populism → Executive → Coordination (−) → RQ | legitlead importance (associative) + theoretical |
| FL-5: Obsolescence Trap | Reinforcing (−) | Obsolescence → Legal (−) → Focal Point → Coordination | Mexico 1985 Reglamento (legal observation) |

**Critical source separation maintained:**
- ML shows: regulatory quality and temporal trend are dominant statistical associates of ICI variation
- NormTrace observes: procedural obligations and PoE measures are most weakly anchored; rights safeguards strongest
- Systems model hypothesises: feedback loops create lock-in or virtuous cycles — these are structural hypotheses, not confirmed dynamics

**Source document:** `DYNAMIC_INSTITUTIONAL_PROPAGATION_MODEL.md`

---

## 7. BPE-ICR Prototype

### What it does

The BPE-ICR prototype enumerates all directed pathways through the institutional graph (lengths 2–4 edges) and calculates Impact Reach (IR), Control Reach (CR), and Leverage Point Score (LPS) for each node. Edge weights are researcher-assigned hypotheses.

### Key findings (full-graph analysis, Monte Carlo sensitivity applied)

> *[Fix 11 applied]* The prior claim that "N02 has the highest non-exogenous LPS" was based on an incomplete exclusion of zero-CR nodes. Correctly accounting for all zero-CR nodes (N01, N15, N17, N16, N18, N19, N20, N21), the ranking among conversion-chain nodes is:

| Node | LPS | IR | CR | Interpretation |
|------|-----|----|----|----------------|
| Executive_Discretion (N14) | 2.778 | 1.392 | 0.500 | Highest LPS — but sign ambivalent; direction context-dependent |
| **Legal_Anchoring (N02)** | 2.317 | **3.599** | 1.552 | **Highest IR** — broadest downstream propagation in the conversion chain |
| Legislative_Oversight (N09) | 1.635 | 1.310 | 0.800 | Moderate reach — influences RQ through accountability |
| Treaty_Ratification (N03) | 1.535 | 1.500 | 0.976 | Gateway node |
| Admin_Coordination (N05) | 0.752 | 2.234 | 2.970 | High IR but also high CR — upstream-dependent |
| Regulatory_Quality (N11) | 0.267 | 1.620 | 6.073 | Highest CR — aggregate of multiple upstream inputs |

**Monte Carlo sensitivity (±50% perturbation on top 5 IR-contributing edges, 1,000 draws):**
- N02 is **never** in the top-3 by LPS in any single-edge perturbation (1,000 draws each).
- Under joint perturbation of all five edges, N02 is in top-5 in 79% of draws, never in top-3.
- N02's **Impact Reach is more stable** than its LPS rank; IR = 3.599 is consistently highest among conversion-chain nodes.

**Defensible structural claim for N02:** Legal_Anchoring has the highest downstream structural reach in the conversion chain. Changes at N02 propagate to more downstream nodes than changes at any other conversion-chain node. This is a structural reachability claim, not a leverage point claim.

> *[Fix 15 applied]* **Triangulation note:** Two methodologically independent approaches — the ML panel analysis and the NormTrace legal mapping — are consistent with legal anchoring as the primary conversion bottleneck. The BPE-ICR analysis is a dependent structural formalisation: its edge weights were partly calibrated from ML feature importance results. It is consistent with the ML/NormTrace findings but does not independently confirm them. The two-method consistency (ML + NormTrace) is suggestive; it does not constitute independent confirmation.

**Source documents:** `systems_mapping/BPE_ICR_METHOD_NOTE.md`; `BPE_ICR_SENSITIVITY_REPORT.md`; `TRIANGULATION_REWRITE.md`

---

## 8. Limitations

### Empirical limitations
1. **Model C does not beat the lag-1 persistence baseline.** RMSE = 8.890 vs persistence RMSE = 7.687. The model is a structural characterisation instrument, not a cross-country forecaster. Feature importance findings are associative, not validated predictors.
2. **Near-zero global R²** (0.044–0.086). Cross-national predictive power is weak.
3. **18-country sample.** Latin American + Caribbean only.
4. **Carry-forward saturation.** Several 2024 predictor values are carried forward from prior years.
5. **SLV structural break.** ICI 2024 = 85.0 reflects a reporting discontinuity; treat as outlier.
6. **ICI weights not validated.** The 0.30/0.20/0.15/0.20/0.15 weighting scheme is researcher-assigned; no empirical validation of alternative weight schemes has been conducted.
7. **wha_engagement as predictor.** A borderline decision requiring sensitivity testing not yet completed.

### Legal/NormTrace limitations
8. **AI-assisted, not validated.** All NormTrace outputs are preliminary and require expert legal review.
9. **Federal corpus only.** State-level legislation, NOMs (beyond NOM-017), circulars, and operational guidelines not covered. Procedural obligations identified as "full gaps" may be partially covered by instruments outside the corpus.
10. **Single country case.** Mexico illustrates the conversion architecture. No generalisation is warranted.
11. **Disaggregated means are ordinal estimates.** Category averages (1.00 for Procedural, 2.33 for Rights Safeguards) are ordinal-scale estimates from AI-assisted scoring, not cardinal measurements.

### Systems model limitations
12. **Edge weights are hypotheses, not estimates.** All IR/CR/LPS results are sensitive to weight choices. Monte Carlo sensitivity shows N02 LPS rank is unstable under ±50% perturbation.
13. **BPE-ICR is not causal.** It is a network reachability analysis; it does not identify Meadows-style leverage points.
14. **No time delays.** The static graph cannot capture temporal dynamics.
15. **FL-3 not modelled in graph.** The deliberation-monitoring-correction loop passes through an off-graph mechanism (international reputational pressure) and is not tracked by BPE-ICR.
16. **Triangulation is partial.** BPE-ICR edge weights were partly calibrated from ML results; the two methods are not independent.

---

## 9. Next Steps (unchanged from original)

### Immediate (within this research package)
- [x] Execute PHASE2 baseline comparison (Fix 1 — completed)
- [x] Disaggregate NormTrace anchoring by category (Fix 7 — completed)
- [x] BPE-ICR Monte Carlo sensitivity (Fix 11 — completed)
- [x] Rewrite triangulation claims (Fix 15 — completed)
- [ ] Expert legal review of NormTrace Mexico outputs — top 10 high-salience obligations
- [ ] Sensitivity analysis on ICI weights (±50% on D1; equal weights; D4-heavy scheme)
- [ ] Run model without year_trend to test rq_est importance stability
- [ ] Compute SHAP values as complement to permutation importance

### Medium-term
- [ ] Switzerland NormTrace pilot (comparative analysis)
- [ ] Formal loop verification in BPE-ICR graph adjacency matrix
- [ ] Supplementary betweenness/eigenvector centrality alongside LPS

---

## File Index (complete research package — updated)

| File | Description | Version |
|------|-------------|---------|
| `DEPENDENCY_PROVENANCE_REPORT.md` | Audit of empirical source of truth | v1 |
| `EMPIRICAL_CORE_SUMMARY.md` | ICI data, ML model, SHAP findings | v1 (see Fix 1 note) |
| `THEORY_BACKBONE.md` | Five-layer theoretical framework | v1 |
| `STORYTELLING_METAPHOR.md` | Circulatory/immune system metaphor | v1 |
| `MEXICO_LEGAL_ILLUSTRATION.md` | NormTrace Mexico legal diagnosis | v1 (see Fix 7 for update) |
| `DYNAMIC_INSTITUTIONAL_PROPAGATION_MODEL.md` | 21-node 31-edge systems map | v1 |
| `MINIMUM_VIABLE_PUDDING.md` | Original synthesis layer | v1 — superseded |
| **`UPDATED_MINIMUM_VIABLE_PUDDING.md`** | **This document — four fixes applied** | **v2** |
| `EPISTEMIC_BOUNDARIES.md` | Claim-by-claim epistemic audit | v1 |
| `VISUAL_SPECIFICATIONS.md` | Five analytical visual briefs | v1 |
| `CRITICAL_ATTACK.md` | Four-perspective adversarial review | v1 |
| `PHASE2_BASELINE_RESULTS.md` | Fix 1 — lag-1 baseline comparison | **NEW** |
| `BPE_ICR_SENSITIVITY_REPORT.md` | Fix 11 — Monte Carlo sensitivity | **NEW** |
| `NORMTRACE_DISAGGREGATED_ANCHORING.md` | Fix 7 — category-level NormTrace | **NEW** |
| `TRIANGULATION_REWRITE.md` | Fix 15 — replacement language | **NEW** |
| `systems_mapping/nodes.csv` | Node definitions | v1 |
| `systems_mapping/edges.csv` | Edge definitions with weights | v1 |
| `systems_mapping/evidence_register.csv` | Evidence for each edge | v1 |
| `systems_mapping/pathway_scores.csv` | BPE-ICR results | v1 |
| `systems_mapping/BPE_ICR_METHOD_NOTE.md` | Formula documentation | v1 |
| `systems_mapping/bpe_icr_analysis.py` | Runnable Python script | v1 |

---

## Change Log

| Fix | Original text | Corrected text | Location |
|-----|--------------|----------------|----------|
| Fix 1 | "Model C provides cross-national predictive signal" | "Model C does not outperform the lag-1 persistence baseline (RMSE 8.890 vs 7.687); it is a structural characterisation instrument" | Section 2 |
| Fix 1 | Feature importance presented as predictive | Feature importance presented as statistical associates in a low-R² model | Section 2 |
| Fix 7 | "Average anchoring 1.76/5" as primary finding | Disaggregated by category: Procedural (1.00) — PoE (1.74) — Core Cap. (1.83) — Governance (2.00) — Rights (2.33) | Section 5 |
| Fix 7 | "Dominant gap: procedural (34%)" | Category analysis shows PoE is the largest gap cluster by count (51% of obligations); procedural obligations are the weakest by mean score; Rights Safeguards are the strongest | Section 5 |
| Fix 11 | "N02 LPS = 2.42, highest non-exogenous LPS" | "N02 IR = 3.599, highest downstream reach among conversion-chain nodes; LPS rank (4–5) is unstable under Monte Carlo" | Section 7 |
| Fix 11 | "N02 is the key leverage candidate" | "N02 is the highest-IR conversion node; LPS claim is not reproducible under ±50% perturbation" | Section 7 |
| Fix 15 | "Three independent methods converge" | "Two methodologically independent methods (ML + NormTrace) are consistent; BPE-ICR is a dependent formalisation calibrated on ML results" | Sections 2, 7 |
| Fix 15 | "Triangulation confirms legal anchoring" | "Two-method consistency is suggestive; it does not constitute independent confirmation" | Section 7 |

---

*End of UPDATED_MINIMUM_VIABLE_PUDDING.md.*  
*Total research package: 11 synthesis/analysis documents + 4 fix documents + 5 CSV files + 1 Python script.*  
*Do not expand beyond this plan without a new scoping session.*
