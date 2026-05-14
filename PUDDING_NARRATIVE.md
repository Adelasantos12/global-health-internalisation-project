# PUDDING NARRATIVE
## A 6-Section Academic Narrative — Global Health Obligation Internalisation

**Author:** Adela Beatriz Santos Domínguez, Global Health Centre, Geneva Graduate Institute  
**Compiled:** 2026-05-14  
**Purpose:** Translate the technical research package into a CAS and global governance narrative for academic presentation. Each section follows the structure: title / three bullet points / visual idea / academic sentence / plain-language sentence / epistemic caution.  
**Sources:** UPDATED_MINIMUM_VIABLE_PUDDING.md; PHASE2_BASELINE_RESULTS.md; NORMTRACE_DISAGGREGATED_ANCHORING.md; VISUAL_SPECIFICATIONS.md; EPISTEMIC_BOUNDARIES.md  
**Constraint:** No new analysis. No new models. No new literature. No project expansion.

> **Language rule:** Use "is consistent with," "suggests," "can be interpreted as," "structural diagnostic," "not causal proof." Do not use "predicts," "proves," "confirms," "compliance score," or "causal effect."

---

## SECTION 1 — PUZZLE
### *Why international health obligations do not implement themselves*

**Bullet 1.** States can ratify every relevant international health treaty — the IHR 2005, the FCTC, the WHO Pandemic Agreement — and still lack the domestic legal-institutional architecture to convert those obligations into functioning health emergency capacity. Formal commitment and operational implementation are structurally distinct.

**Bullet 2.** A country can achieve full treaty ratification (D2 = 100) while its domestic legal framework capacity remains weak (D1 = 60). This D2–D1 gap — observed across multiple countries in the 18-country panel — is a cross-national structural pattern consistent with capacity-based non-compliance rather than wilful defection.

**Bullet 3.** The dominant structure in ICI variation across 18 Latin American countries is within-country trajectory over time, not differences in external governance inputs. This suggests the system is more constrained by what it has already accumulated than by what it currently receives — a pattern interpretable as institutional inertia.

**Visual idea:** Visual 1 (Research Architecture Diagram) — three-column layout showing ML/ICI, NormTrace, and BPE-ICR as methodologically distinct lenses on a shared research question, with the dashed-border "Convergent structural hypothesis" zone at the bottom labelled "not a unified model." Use this as the opening frame to establish that the project is a diagnostic, not a predictive system.

**Academic sentence:** "Across 18 Latin American states, the systematic gap between treaty ratification scores and domestic legal framework capacity is consistent with the Chayes and Chayes (1995) proposition that most non-compliance is capacity-based rather than wilful, and motivates an inquiry into which domestic structural conditions mediate the conversion of international health obligations into durable domestic capacity."

**Plain-language sentence:** "Signing a treaty doesn't build the institutions you need to follow through on it — and this project asks exactly what kinds of institutions do that work."

**Epistemic caution:** The D2–D1 gap is descriptively observed across countries and substantiated in Mexico through preliminary NormTrace analysis; its causes and consequences are theoretically interpreted, not causally identified. The ICI composite uses researcher-assigned dimension weights that have not been empirically validated against alternative weighting schemes. *(EPISTEMIC_BOUNDARIES.md, B9, A2)*

---

## SECTION 2 — EMPIRICAL SIGNAL
### *RF does not beat lag-1 persistence: institutional inertia, not model failure*

**Bullet 1.** A Random Forest model trained on 44 external governance predictors — validated by Leave-One-Country-Out Cross-Validation across 18 countries, N=252 — does not outperform the lag-1 persistence baseline: RF RMSE = 8.890 vs lag-1 RMSE = 7.687. The model beats only the global-mean naive baseline; the year-mean baseline also outperforms it.

**Bullet 2.** The strongest statistical associate of ICI variation is regulatory quality (rq_est, importance = 0.565), followed by within-country temporal trend (year_trend, importance = 0.348). These two associates together suggest that aggregate state capacity and prior institutional accumulation are more strongly associated with internalisation capacity than any single governance input measured in a given year.

**Bullet 3.** The near-zero global R² (0.044–0.086) can be interpreted not as model failure but as an empirical signal in itself: ICI variation is dominated by within-country temporal autocorrelation — a pattern consistent with path-dependent institutional development and structural inertia across the Latin American panel.

**Visual idea:** Visual 2 (Propagation Flow Diagram), ML evidence lane — annotate the Stage 5 (Implementation Durability) box with "year_trend = #2 statistical associate; lag-1 oracle RMSE = 7.687" and the Stage 2 (Legal Anchoring) box with "rq_est = #1 associate (importance 0.565)." Add a "path dependence blocker" notation at the Stage 5 transition to illustrate structural stickiness. The pipeline's narrowing width at Stage 3 onwards visualises associative attenuation.

**Academic sentence:** "The failure of Model C to outperform the lag-1 persistence oracle (RMSE 8.890 vs 7.687) is consistent with ICI variation being governed primarily by institutional path dependence — a structural finding interpretable as evidence that domestic internalisation capacity is more strongly shaped by prior institutional accumulation than by contemporaneous external governance conditions."

**Plain-language sentence:** "The best predictor of a country's health governance capacity next year is its health governance capacity this year — suggesting the system is sticky, and that building it takes time rather than single-year interventions."

**Epistemic caution:** Feature importance findings describe statistical correlates in a model with near-zero cross-national predictive power; they are not validated predictors of future ICI trajectories. The rq_est dominance may reflect a composite proxy correlated with multiple dimensions of state development (GDP, corruption, rule of law) whose specific mechanisms cannot be disentangled from this analysis. *(EPISTEMIC_BOUNDARIES.md, A4, A6; PHASE2_BASELINE_RESULTS.md, Section 5)*

---

## SECTION 3 — LEGAL CONVERSION
### *Ratification is not anchoring — and anchoring varies by obligation category*

**Bullet 1.** NormTrace mapping of 45 IHR 2005 obligations against 18 Mexican federal instruments produces an overall average anchoring score of 1.76/5, but this average obscures important category-level heterogeneity that is the more analytically useful finding.

**Bullet 2.** Procedural obligations are the weakest category (mean = 1.00): 75% of obligations in this category score at Level 0–1, and the domestic self-assessment mandate (IHR-OBL-011) represents a full Level 0 gap — no domestic instrument explicitly incorporates it. Points of Entry and Traveller Measures constitute 51% of all mapped obligations and are governed predominantly by the 1985 Reglamento Sanidad Internacional, which has not been updated for IHR 2005; updating this single instrument would directly affect the anchoring of approximately half of all obligations.

**Bullet 3.** Rights Safeguards are the strongest category (mean = 2.33), driven by Mexico's data protection law (LGPDPPSO, 2025) providing Level-3 anchoring for Art. 45 — an instance of non-IHR law providing IHR-functional coverage and illustrating that the anchoring landscape is shaped by the entire domestic legal corpus, not only health law.

| Category | N | Mean | Level 0–1 | Level 2 | Level 3+ |
|---|---|---|---|---|---|
| Procedural Obligations | 4 | **1.00** | 75% | 25% | 0% |
| PoE & Traveller Measures | 23 | 1.74 | 30% | 61% | 9% |
| Core Capacities | 12 | 1.83 | 25% | 67% | 8% |
| Governance & Coordination | 3 | 2.00 | 33% | 33% | 33% |
| Rights Safeguards | 3 | **2.33** | 0% | 67% | 33% |
| **Overall** | **45** | **1.76** | **31%** | **58%** | **11%** |

**Visual idea:** Visual 5 (Academically Conservative Architecture) — the conversion architecture table with Stage 2 (Legal Anchoring) coded red/amber, and the "Documented in Mexico" column populated with the disaggregated category means (Procedural 1.00; PoE 1.74; Core Cap 1.83; Governance 2.00; Rights 2.33). The three critical gap boxes at the bottom name Regulatory Obsolescence (1985 Reglamento), Federal-State Coordination Gap, and IHR 2024 Readiness. This visual is suited to legal and governance audiences.

**Academic sentence:** "Disaggregated NormTrace preliminary analysis suggests that Mexico's IHR anchoring gap is structurally differentiated by obligation type: procedural obligations governing self-assessment and implementation monitoring exhibit the weakest domestic anchoring (mean = 1.00), while rights-related provisions benefit incidentally from data protection legislation, illustrating that IHR-functional anchoring can emerge from legal instruments with no explicit IHR purpose."

**Plain-language sentence:** "Mexico has signed the IHR treaty in full — but whether the specific requirements have been written into domestic law depends heavily on which kind of requirement you look at: procedural rules are almost entirely missing, while some rights protections are covered by accident through data protection law."

**Epistemic caution:** All NormTrace outputs are AI-assisted and preliminary; category means are ordinal estimates, not cardinal measurements of compliance or legal adequacy. The federal corpus covers 18 instruments; state-level legislation, NOMs beyond NOM-017, and operational circulars are not included. Findings require expert legal review before any policy or compliance inference is drawn. *(EPISTEMIC_BOUNDARIES.md, C2, C3, C7, C8)*

---

## SECTION 4 — PROPAGATION
### *Weak legal anchoring does not stay contained — it propagates downstream*

**Bullet 1.** In the BPE-ICR institutional conversion graph, Legal Anchoring (N02) has the highest downstream Impact Reach among all conversion-chain nodes (IR = 3.599): structural changes at the anchoring stage propagate most broadly to focal point mandate, administrative coordination, reporting capacity, legislative oversight, and implementation durability — more broadly than any other node in the chain.

**Bullet 2.** The Regulatory Obsolescence Trap (FL-5) illustrates how a single outdated instrument can cap an entire pathway: the 1985 Reglamento anchors approximately half of all mapped IHR obligations at Levels 1–2, constraining the downstream quality of coordination, reporting, and oversight for all PoE and traveller measure obligations that flow through it.

**Bullet 3.** Path dependence (FL-1) and the regulatory quality reinforcing loop (FL-2) suggest compounding effects: states with weak anchoring face reduced downstream coordination capacity, which is associated with lower regulatory quality, which feeds back into weaker future anchoring — a structural hypothesis consistent with the empirical finding that within-country trajectories are more stable than any single governance input.

**Visual idea:** Visual 3 (Signal Loss Map) — left half shows the conversion chain graph from N01→N03→N02→N04→N05→N11→N12→N13, with edge thickness by intensity and the E28 (Regulatory_Obsolescence → Legal_Anchoring) edge rendered red and thin. Right half shows the Attenuation Register with the N02 entry (LEG+EMP evidence, D2=100/D1=60 gap, 40-point gap), the E03/D2→D1 entry, and the FL-5 Obsolescence Trap entry. Node N02 is coloured green (documented proxy available) with a yellow annotation for IR = 3.599.

**Academic sentence:** "The BPE-ICR structural analysis suggests that Legal Anchoring (N02) has the highest downstream Impact Reach (IR = 3.599) among conversion-chain nodes, indicating that structural weaknesses at the anchoring stage are structurally positioned to propagate most broadly through the downstream institutional architecture — to administrative coordination, legislative oversight, and implementation durability."

**Plain-language sentence:** "A weak foundation doesn't just affect the foundation — in a connected institutional system, gaps at the anchoring stage can travel upwards and sideways through every institution that depends on the law being clear."

**Epistemic caution:** IR and LPS values are entirely determined by researcher-assigned edge weights; they are structural hypotheses, not empirically estimated parameters. The IR claim is more robust than the LPS claim: under ±50% Monte Carlo perturbation of the five highest-IR-contributing edges (1,000 draws), N02 IR ranges from 3.3–4.7 depending on which edge is perturbed, while N02 LPS rank never reaches the top-3 in any draw (modal rank = 5). *(BPE_ICR_SENSITIVITY_REPORT.md, Sections 2–4; EPISTEMIC_BOUNDARIES.md, D2, D10)*

---

## SECTION 5 — PUDDING METAPHOR
### *Each layer must hold for the international signal to become domestic capacity*

**Bullet 1.** The "pudding" metaphor provides the structural narrative: an international health obligation arrives as a signal at the surface (treaty ratification); to become domestic operational capacity, it must pass through five successive structural layers — ratification, legal anchoring, administrative operationalisation, legislative oversight, and institutional durability. Each layer must set before it can support the next.

**Bullet 2.** A layer that has not set does not simply attenuate the signal proportionally — it leaks, pools, or fails to transmit. In Mexico, two IHR obligations represent full Level 0 gaps (no domestic anchoring at all): the self-assessment mandate (IHR-OBL-011) and the prohibition on charges for travellers (IHR-OBL-037, Art. 40). At these points the signal does not reach the next layer; it terminates.

**Bullet 3.** The pudding metaphor also captures the path dependence finding: a well-set lower layer (strong regulatory quality, stable legal frameworks) makes the next layer easier to set; a collapsed layer makes the entire structure unstable — consistent with the empirical observation that within-country ICI trajectories are more predictive of future capacity than any single external governance input, and that the lag-1 persistence oracle substantially outperforms Model C.

**Visual idea:** Visual 2 (Propagation Flow Diagram) adapted as a layered strata diagram — five horizontal strata (layers) drawn as a cross-section of a pudding mould, with signal entering from above. Layer 2 (Legal Anchoring) is shown as partially collapsed for the PoE obligations category, with the 1985 Reglamento annotated as the cracked layer. Layer 5 (Durability) is shown with a dashed surface to indicate path stability observed but mechanisms informal. The graduated transparency from Layer 1 to Layer 5 illustrates signal attenuation.

**Academic sentence:** "The pudding metaphor operationalises the CAS concept of structural conditionality across conversion stages: each layer is both a signal transformer and a boundary condition for the next, such that layer-level gaps do not attenuate a signal proportionally but can constitute effective barriers to downstream propagation — a structural dynamic consistent with the empirical finding of path-dependent ICI trajectories and the legal observation of Level 0 anchoring gaps in Mexico's procedural obligations."

**Plain-language sentence:** "Think of internalisation as a layered dessert: the international signal arrives at the top, but each layer it passes through has to hold — if the legal anchoring layer has not set properly, no amount of effort at the coordination or oversight layers above it will produce a stable structure."

**Epistemic caution:** The pudding/layered metaphor is an analytical and rhetorical device, not a causal model. Institutions are designed and politically contested in ways that physical structures are not; the metaphor should not be read as implying that layer failure deterministically forecloses downstream capacity, or that layers are independent of each other in ways pudding layers are not. Executive bypass, for instance, may build institutional circuits in normal periods while bypassing them in crises — the metaphor describes a structural risk, not a deterministic outcome. *(UPDATED_MINIMUM_VIABLE_PUDDING.md, Section 4; VISUAL_SPECIFICATIONS.md, 2.2)*

---

## SECTION 6 — CONTRIBUTION
### *A multi-layer structural diagnostic for global health obligation internalisation*

**Bullet 1.** The research package offers a multi-method structural diagnostic — combining statistical panel analysis, preliminary legal corpus mapping, and systems-structural formalisation — that can identify where, specifically, the conversion chain from international obligation to domestic capacity is structurally weakest, and which nodes in that chain carry the broadest downstream reach.

**Bullet 2.** Two methodologically independent approaches — the ML/ICI panel analysis and the NormTrace legal mapping — are consistent with legal anchoring as the primary conversion bottleneck. The BPE-ICR structural analysis formalises this interpretation as a propagation hypothesis, identifying Legal Anchoring (N02) as the highest-reach node in the conversion chain (IR = 3.599). The two-method consistency is suggestive; it does not constitute independent confirmation.

**Bullet 3.** The diagnostic is explicitly structural and not causal: it does not predict which countries will internalise future obligations, it does not produce a compliance score, and it does not generate policy prescriptions — it produces a structured map of where the institutional preconditions for internalisation are present, weak, or absent, at obligation-level resolution.

**Visual idea:** Visual 1 (Research Architecture Diagram) — return to the three-column opening frame as a closing slide, this time emphasising the dashed-border convergent zone as the project's contribution: a "structural diagnostic, not a causal model." The diagram shows the research package is an instrument for generating structured hypotheses about conversion bottlenecks, not a theory that has been confirmed. The footnote "NormTrace outputs are AI-assisted and preliminary. BPE-ICR edge weights are researcher-assigned hypotheses. ML R² = 0.044" should be fully visible.

**Academic sentence:** "This research package contributes a replicable multi-method structural diagnostic framework for analysing how domestic legal-institutional architectures mediate the conversion of international health obligations into durable domestic capacity — drawing on statistical panel analysis, legal corpus mapping, and systems-structural formalisation to characterise, rather than causally explain, variation in internalisation outcomes across 18 Latin American states."

**Plain-language sentence:** "The contribution is not a prediction engine or a compliance scorecard — it is a structural diagnostic: a set of lenses that, taken together, can identify which parts of a country's institutional architecture are most likely to be blocking the conversion of treaty commitment into real health emergency capacity."

**Epistemic caution:** The three-method consistency is partial, not triangulated: BPE-ICR edge weights were partly calibrated from ML feature importance results, meaning ML and BPE-ICR are not methodologically independent. The genuinely independent pair is ML and NormTrace. The framework requires expert legal validation of NormTrace outputs, further predictive validation steps (ICI weight sensitivity, year_trend ablation, SHAP values), and replication beyond Mexico before any stronger claims can be made. *(TRIANGULATION_REWRITE.md; EPISTEMIC_BOUNDARIES.md, E3; UPDATED_MINIMUM_VIABLE_PUDDING.md, Section 8)*

---

## Quick-Reference Summary

| Section | Core claim | Cautious framing | Visual |
|---|---|---|---|
| 1. Puzzle | Ratification ≠ implementation; D2/D1 gap is structural | "Is consistent with capacity-based non-compliance" | Visual 1 (opening) |
| 2. Empirical signal | RF fails to beat lag-1; path dependence as finding | "Can be interpreted as institutional inertia" | Visual 2 (ML evidence lane) |
| 3. Legal conversion | Anchoring varies by category; PoE weakest by count; Procedural weakest by mean | "Preliminary AI-assisted ordinal estimates" | Visual 5 (legal scholars) |
| 4. Propagation | N02 highest IR; FL-5 traps PoE pathway; compounding effects | "Structural hypothesis, not empirical parameter" | Visual 3 (signal loss map) |
| 5. Pudding metaphor | Each layer must set; gaps terminate signal; path dependence as stickiness | "Analytical device, not causal model" | Visual 2 adapted as strata |
| 6. Contribution | Structural diagnostic; two independent methods consistent; not causal proof | "Suggestive, not confirmatory" | Visual 1 (closing) |

---

*End of PUDDING_NARRATIVE.md.*  
*Do not add new analysis, models, or literature without a new scoping session.*
