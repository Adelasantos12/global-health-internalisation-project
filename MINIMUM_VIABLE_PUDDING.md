# MINIMUM VIABLE PUDDING
## Integrated Research Package — Global Health Obligation Internalisation

**Author:** Adela Beatriz Santos Domínguez, Global Health Centre, Geneva Graduate Institute
**Date:** 2026-05-14
**Status:** Working document — this is the synthesis layer; each section links to its source document

> **How to read this:** Each section is a summary tile. It is complete enough to stand alone,
> but links to the full source document for every substantive claim. This document is designed
> to be ADHD-friendly: you can read any section independently and know what it says, what it
> is based on, and where to go for more.
>
> **Rule of thumb for every claim:** If it says "the ML model shows," it is from the ICI data.
> If it says "NormTrace observes," it is from the Mexico legal mapping. If it says "the theory
> predicts" or "the model hypothesises," it is from the systems framework. These three are kept
> separate throughout.

---

## 1. Research Problem

### What we are trying to explain

International health obligations — the IHR 2005, FCTC, WHA resolutions, and the emerging Pandemic Agreement — create legal commitments for states. But formal commitment and operational implementation are not the same thing. A country can ratify every relevant treaty and still lack the domestic legal-institutional infrastructure to convert those obligations into functioning health emergency systems.

This project asks: **what domestic legal-institutional architecture determines whether international health obligations become durable domestic capacity?**

### Why this matters now

The WHA77.17 amendments to the IHR (2024) and the adoption of the WHO Pandemic Agreement (2025) have added new and more demanding obligations to the international health governance architecture. States now face requirements for National IHR Authorities, sustainable financing mechanisms, equitable access frameworks, and participation in review committees that did not exist a decade ago. Knowing which domestic structural conditions make these obligations more or less likely to be effectively internalised is directly policy-relevant.

### What we are not claiming

This project does not establish causal effects. It does not predict future pandemics. It does not evaluate whether any specific country is compliant with the IHR or any other instrument. It does not produce legal opinions. All empirical results are associative and exploratory.

**Source document:** This document synthesises all six preceding steps. See also `DEPENDENCY_PROVENANCE_REPORT.md`.

---

## 2. Empirical Core

### What we measured

The **Internalization Capacity Index (ICI)** is a composite index measuring the structural capacity of a country's domestic legal-institutional architecture to internalise international health obligations. Scale: 0–100.

**Formula:**
```
ICI = 0.30 × D1_legal + 0.20 × D2_ratification + 0.15 × D3_fctc
    + 0.20 × D4_wha + 0.15 × D5_norm_change
```

### Sample

18 Latin American + Cuban countries, 2011–2024. N = 252 panel observations. Confirmed source of truth: `pan_governance_continental_2024/`.

### Key results

**ICI 2024 range:** 52.2 (NIC) to 85.0 (SLV). Most countries cluster between 60–70 (medium capacity).

**What the machine learning model finds:** A Random Forest model trained on 44 external structural predictors (no ICI components used as predictors — anti-circular design) was validated by Leave-One-Country-Out Cross-Validation (LOOCV).

- **#1 predictor: Regulatory quality (rq_est, WGI).** Importance 0.565 — nearly 10× the third predictor. Countries with stronger state regulatory capacity are strongly associated with higher ICI.
- **#2 predictor: Temporal trend (year_trend).** Importance 0.348. The main structure in ICI data is within-country trajectory over time, not cross-national differences. This is the empirical signature of **path dependence**: accumulated institutional capacity drives future capacity more than any single policy variable.
- **#3–6 predictors:** Societal polarisation (v2smpolsoc), leader-centred legitimation (v2exl_legitlead), national deliberation quality (v2dlcountr), and populism × ideology interaction (popul_x_lr).

**Critical limitation:** Global R² = 0.044. The model does not strongly generalise cross-nationally. It is a structural diagnostic instrument, not a forecasting tool.

**Strategic configurations (k-medoids clustering):**
- *Constrained polarised* (BOL, CUB, HND, NIC, PRY, VEN): lower regulatory quality, stronger executive legitimation, higher populism. Mean ICI = 62.1.
- *High-capacity structured* (CHL, CRI, PAN, URY): higher regulatory quality, stronger executive constraints, lower populism. Mean ICI = 68.4.
- *Moderate-capacity developing* (ARG, BRA, COL, ECU, GTM, MEX, PER, SLV): intermediate profile. Mean ICI = 66.1.

**Source document:** `EMPIRICAL_CORE_SUMMARY.md`

---

## 3. Theory Backbone

### Core claim

International health obligations do not implement themselves. They must be converted through domestic legal-institutional architectures operating as complex adaptive systems. The conversion occurs in five stages: signal arrival (treaty ratification, WHA engagement) → legal anchoring → administrative coordination → legislative oversight and feedback → implementation durability.

### Why complex adaptive systems?

Because domestic governance systems are not unitary actors. They are multi-agent, feedback-laden, path-dependent, and non-linear. A building-block perspective (Holland 1992) explains why countries with accumulated institutional capacity find future internalisation cheaper (Arthur 1994; Sterman 2000). A leverage-point perspective (Meadows 2008) motivates the BPE-ICR prototype: in complex systems, stocks and feedback loops are more powerful than flows.

### Why the international layer matters

The international architecture — IHR, FCTC, WHA processes, WHO normative frameworks — is not a hierarchical authority that enforces compliance. It is a regime complex (Keohane & Victor 2011) that creates reputational incentives and normative pressure. Whether those incentives are converted into domestic action depends entirely on domestic institutional architecture (Gostin 2014; Frenk & Moon 2013).

### Why compliance theory?

Because ratification without anchoring is the central empirical problem. Koh's (1997) transnational legal process sequence — interaction → interpretation → internalisation — maps directly onto the ICI dimensions (D2, D1, D5). Chayes & Chayes (1995) explain why: most non-compliance is capacity-based, not wilful. The ICI measures capacity; political will is a separate question.

### What the empirical findings support

The dominance of regulatory quality over liberal democracy in the ML model suggests that **state capacity, not regime type** is the more proximate structural associate of internalisation. The significance of deliberation quality is consistent with Dai's (2005) argument that monitoring information feeds into domestic accountability only when deliberative infrastructure exists to use it.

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

**The key insight from the metaphor:** A government that governs health emergencies primarily through executive decree is like an immune system that never develops adaptive immunity. Rapid response is possible; durable institutional memory is not.

**Limits:** The metaphor is rhetorical and analytical — it is not a causal model. Institutions are designed and politically contested in ways that biological systems are not. Institutional memory is far more fragile than biological immune memory.

**Source document:** `STORYTELLING_METAPHOR.md`

---

## 5. Mexico Legal Illustration

### Why Mexico

Mexico is in the moderate-capacity developing configuration (ICI 2024 = 66.2). Its LOOCV-MAE = 3.3 is the best in the 18-country sample — indicating the most predictable institutional trajectory. It has full treaty ratification (D2 = 100) but only moderate legal framework capacity (D1_legal = 60). This D2–D1 gap is the core theoretical problem illustrated in concrete legal terms.

### What NormTrace finds (preliminary, AI-assisted, requires expert validation)

**45 IHR 2005 obligations mapped against 18 federal instruments:**
- Average anchoring: 1.76 / 5
- 31% of obligations at level 0–1 (no or indirect anchoring)
- 58% at level 2 (statutory basis without operational procedures)
- 11% at level 3–5 (strong anchoring)
- Dominant gap: procedural (34%)

**Structural strengths:**
- Legally designated NFP: DGE (Reglamento Interior SS 2025, Art. 35 frac. XIX)
- Notification framework: LGS Art. 136 + Reglamento Sanidad Internacional Art. 14
- PoE designation: Reglamento Sanidad Internacional Art. 10 (level 3)
- Data protection: LGPDPPSO Art. 16 (level 3)

**Critical vulnerability:**
The Reglamento LGS en Materia de Sanidad Internacional (1985) is the principal regulatory anchor for 25/78 mapping rows. It has never been updated for IHR 2005 alignment. This 40-year-old instrument is now the weakest structural link in Mexico's IHR internalisation chain as IHR 2024 amendments enter into force.

**Key propagation risks:**
1. Procedural gap cascade: 34% of obligations lack codified procedures; vulnerable to government transitions
2. Federal-state decoupling: subnational implementation not operationalised in federal instruments
3. Regulatory obsolescence: the 1985 Reglamento Sanidad Internacional cannot anchor IHR 2024 obligations
4. Executive bypass: COVID-19 governance was heavily personalised; risk of institutional circuit erosion
5. IHR 2024 readiness gaps: National IHR Authority, sustainable financing, equitable access all unanchored

**Network finding (NormTrace network analysis):** Secretaría de Salud has network degree = 59 (dominant actor); Congress has degree = 7 but betweenness centrality = 0.000 — it is ratification gateway, not implementation monitor.

**Source document:** `MEXICO_LEGAL_ILLUSTRATION.md`

---

## 6. Propagation Model

### System structure (21 nodes, 31 edges)

The propagation model formalises the conversion chain as a directed graph. Nodes represent institutional components; edges represent theorised influence pathways with sign, intensity, and evidence basis.

**Five feedback loops identified:**

| Loop | Type | Nodes | Empirical grounding |
|------|------|-------|-------------------|
| FL-1: Path Dependence | Reinforcing (+) | ICI ↔ Durability | year_trend dominance in ML |
| FL-2: Regulatory Quality | Reinforcing (+) | Legal → Regulatory Quality → ICI → Durability → RQ | rq_est dominance |
| FL-3: Deliberation-Monitoring | Balancing (−) | Reporting → WHA → Int'l pressure → Legal reform | Dai (2005) |
| FL-4: Executive Bypass | Conditional (±) | Populism → Executive → Coordination (−) → RQ | legitlead importance |
| FL-5: Obsolescence Trap | Reinforcing (−) | Obsolescence → Legal (−) → Focal Point → Coordination | Mexico 1985 Reglamento |

**Critical separation maintained:**
- ML shows: regulatory quality and path dependence dominate
- NormTrace observes: procedural gaps, obsolescence, and federal gaps are the specific failure modes
- Systems model hypothesises: feedback loops create lock-in or virtuous cycles

**Source document:** `DYNAMIC_INSTITUTIONAL_PROPAGATION_MODEL.md`

---

## 7. BPE-ICR Prototype

### What it does

The BPE-ICR prototype enumerates all directed pathways through the institutional graph (lengths 2, 3, and 4 edges) and calculates:

- **Impact Reach (IR):** Total weighted downstream influence from each node
- **Control Reach (CR):** Total upstream control over each node
- **Leverage Point Score (LPS):** IR / (CR + ε) — identifies nodes that propagate widely but are not heavily controlled by others
- **Feedback-embedded pathways:** Paths that pass through reinforcing or balancing loops
- **Fragile chains:** Paths where the weakest link has intensity < 0.3

### Key findings (full-graph analysis, L≤4)

Among nodes where interventions are theoretically feasible (not purely exogenous context):

| Node | LPS | IR | CR | Interpretation |
|------|-----|----|----|----------------|
| Executive_Discretion (N14) | 3.18 | 1.59 | 0.50 | Moderate leverage — shaped by political configuration; influences coordination and normative change |
| Legal_Anchoring (N02) | 2.42 | 3.82 | 1.58 | **Highest non-exogenous IR** — key conversion bottleneck; improving it propagates broadly downstream |
| Treaty_Ratification (N03) | 1.82 | 1.83 | 1.00 | Moderate — gateway node; high CR but also high IR |
| Legislative_Oversight (N09) | 1.64 | 1.31 | 0.80 | Moderate leverage — influences regulatory quality through accountability |
| Focal_Point_Mandate (N04) | 0.74 | 1.62 | 2.19 | Controlled more than it controls — improving requires upstream legal anchoring and coordination |
| Admin_Coordination (N05) | 0.73 | 2.23 | 3.07 | High CR — heavily upstream-dependent; coordination quality depends on many preconditions |

**Candidate leverage point interpretation:**

*Legal Anchoring (N02)* has the highest impact reach among actionable institutional nodes. This is consistent with the Koh (1997) / Chayes & Chayes (1995) theoretical claim: converting ratification into anchored domestic law is the single most impactful stage of the conversion chain. It is also the stage most clearly reflected in Mexico's D1/D2 gap.

*Executive Discretion (N14)* is the most interesting ambivalent node: it has genuine leverage (LPS 3.18) but its direction is conditional on political context. Managing executive discretion — building institutional circuits that survive emergency bypass — may be a higher-order leverage point than direct legal reform.

**Note:** Nodes N16 (Liberal Democracy), N18 (Populism Config), N19 (GDP), N20 (Federal Gap), and N21 (Regulatory Obsolescence) have LPS > 1000 but zero CR — they are exogenous context variables, not intervention targets. Their high LPS is an arithmetic artifact.

**Epistemological reminder:** All edge weights are researcher-assigned hypotheses. Changing any weight in `edges.csv` and re-running `bpe_icr_analysis.py` will change all scores. Sensitivity testing is essential before drawing conclusions from this prototype.

### Files produced

```
systems_mapping/
├── nodes.csv                    — 21 nodes with definitions and proxy variables
├── edges.csv                    — 31 directed edges with sign, intensity, evidence
├── evidence_register.csv        — 25 evidence entries linking edges to sources
├── pathway_scores.csv           — Full-graph LPS/IR/CR results (L≤4)
├── BPE_ICR_METHOD_NOTE.md       — Transparent formulas and assumption documentation
├── bpe_icr_analysis.py          — Runnable Python script
└── output/                      — All raw outputs from the analysis run
    ├── pathway_scores.csv
    ├── node_ir_cr_lps.csv
    ├── top_leverage_points.csv
    ├── feedback_pathways.csv
    ├── fragile_chains.csv
    ├── full_graph_lps.csv
    └── summary_report.txt
```

**Source document:** `systems_mapping/BPE_ICR_METHOD_NOTE.md`

---

## 8. Limitations

### Empirical limitations
1. **Near-zero global R²:** The ML model does not generalise cross-nationally. It is a structural diagnostic, not a forecasting tool.
2. **18-country sample:** Latin American + Caribbean only. Findings cannot be extrapolated to other regions.
3. **Carry-forward saturation:** Several 2024 values (D2, D3, D5, most DPI predictors) are carried forward from prior years.
4. **SLV structural break:** ICI 2024 = 85.0 is real but reflects a discontinuous IHR reporting jump; should be treated as an outlier.
5. **PHASE2 gaps:** Baseline comparison and temporal validation have not yet been executed with final outputs.
6. **wha_engagement as predictor:** A borderline decision requiring sensitivity testing.

### Legal/NormTrace limitations
7. **AI-assisted, not validated:** All NormTrace outputs are preliminary and require expert legal review. No compliance assessment is implied.
8. **Federal corpus only:** State-level legislation, administrative circulars, and operational guidelines not covered.
9. **Single country case:** Mexico illustrates the conversion architecture. It is not a representative sample.

### Systems model limitations
10. **Edge weights are hypotheses:** All IR/CR/LPS results are sensitive to weight choices. Sensitivity testing is required.
11. **No time delays:** The graph is static; dynamic lags are not modelled.
12. **No causal identification:** The propagation model maps structure, not causation.
13. **Feedback dynamics not simulated:** BPE-ICR identifies feedback-embedded pathways but does not simulate loop dynamics (which require differential equations or agent-based models).

---

## 9. Next Steps

### Immediate (within this research package)
- [ ] Execute PHASE2 validation scripts (baseline comparison, temporal validation) to fill the unfilled tables in `05_docs/PHASE2_VALIDATION_AND_STRATEGY_REPORT.md`
- [ ] Run sensitivity analysis on BPE-ICR edge weights (±50% on top 5 edges)
- [ ] Expert legal review of NormTrace Mexico outputs — particularly anchoring scores and gap classifications
- [ ] Identify whether the 1985 Reglamento Sanidad Internacional update is pending or in process in Mexico's legislative agenda

### Medium-term (next phase)
- [ ] Expand NormTrace to a second country (Switzerland — Phase 2 is planned in the repository)
- [ ] Comparative Mexico–Switzerland analysis against the ICI model predictions
- [ ] Run BPE-ICR from multiple starting nodes (not just N01) to map the full structural landscape
- [ ] Add the Pandemic Agreement (WHA78.1) as a new `N01_PA` input node and trace its propagation pathways separately from IHR

### Longer-term (publication and expansion)
- [ ] Complete PHASE2 ML outputs and write up in a working paper
- [ ] Develop the BPE-ICR prototype into a validated quantitative method with bootstrapped sensitivity bounds
- [ ] Expand ICI panel beyond Latin America (PAHO region would be a natural next step)
- [ ] Write the methodology paper on the NormTrace-IHR pilot (v0.1 is in `04_outputs/reports/normtrace_ihr_mexico_methodology_paper_v0_1.md`)
- [ ] Submit the integrated framework — empirical ICI + NormTrace + BPE-ICR — as a research programme proposal

---

## File Index (complete research package)

| File | Description |
|------|-------------|
| `DEPENDENCY_PROVENANCE_REPORT.md` | Audit of empirical source of truth |
| `EMPIRICAL_CORE_SUMMARY.md` | ICI data, ML model, SHAP findings |
| `THEORY_BACKBONE.md` | Five-layer theoretical framework |
| `STORYTELLING_METAPHOR.md` | Circulatory/immune system metaphor |
| `MEXICO_LEGAL_ILLUSTRATION.md` | NormTrace Mexico legal diagnosis |
| `DYNAMIC_INSTITUTIONAL_PROPAGATION_MODEL.md` | 21-node 31-edge systems map |
| `MINIMUM_VIABLE_PUDDING.md` | This document — synthesis layer |
| `systems_mapping/nodes.csv` | Node definitions |
| `systems_mapping/edges.csv` | Edge definitions with weights |
| `systems_mapping/evidence_register.csv` | Evidence for each edge |
| `systems_mapping/pathway_scores.csv` | BPE-ICR results (full-graph L≤4) |
| `systems_mapping/BPE_ICR_METHOD_NOTE.md` | Formula documentation |
| `systems_mapping/bpe_icr_analysis.py` | Runnable Python script |

---

*End of MINIMUM_VIABLE_PUDDING.md.*
*Total integrated research package: 7 documents + 5 CSV files + 1 Python script.*
*Do not expand beyond this plan without a new scoping session.*
