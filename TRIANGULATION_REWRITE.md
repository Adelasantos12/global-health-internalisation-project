# TRIANGULATION REWRITE
## Replacement Language for "Three Independent Methods Converge" Claims

**Author:** Adela Beatriz Santos Domínguez, Global Health Centre, Geneva Graduate Institute  
**Compiled:** 2026-05-14  
**Purpose:** Fix 15 — replaces all "three independent methods converge" formulations in the research package. Every replacement preserves the substantive claim while correcting the independence assertion.

---

## 1. Why the Original Formulation Was Incorrect

The MINIMUM_VIABLE_PUDDING.md and EMPIRICAL_CORE_SUMMARY.md used formulations such as:

> "Three methodologically distinct approaches are all consistent with legal anchoring as a structural bottleneck."

> "Convergence of ML, NormTrace, and BPE-ICR findings..."

These formulations imply that three independent lines of evidence reached the same conclusion. This is partially false:

**BPE-ICR edge weights were calibrated against ML feature importance.** Specifically:
- E14 (Regulatory_Quality → ICI): intensity = 0.9, assigned because rq_est importance = 0.565
- E03 (Treaty_Ratification → Legal_Anchoring): intensity = 0.40, assigned consistent with the D2→D1 conversion gap signal from the ML analysis
- E11 (Legal_Anchoring → Regulatory_Quality): intensity = 0.60, theorised with reference to ML rq_est dominance

BPE-ICR is therefore a **dependent structural formalisation** of the ML findings, not an independent evidence source. When BPE-ICR "converges" with the ML finding that regulatory quality and legal anchoring are central, this is expected — the model was built to formalise that interpretation.

The **genuinely independent pair** is ML (statistical panel analysis) and NormTrace (legal text analysis). These two methods have entirely different data sources, methodologies, and outputs. Their consistency on legal anchoring as a bottleneck is the real triangulation finding.

---

## 2. Replacement Formulations

### 2A — For the synthesis summary (MINIMUM_VIABLE_PUDDING.md Section 7 and general)

**REPLACE:**
> "Three independent methods converge on legal anchoring as the conversion bottleneck. The ML model, NormTrace legal analysis, and BPE-ICR structural analysis all identify legal anchoring quality as the most impactful stage of the conversion chain."

**WITH:**
> "Two methodologically independent approaches — the ML/ICI panel analysis and the NormTrace legal mapping — are consistent with legal anchoring as the primary conversion bottleneck. The ML analysis identifies the D2/D1 gap (ratification without legal framework capacity) as a cross-national structural pattern; NormTrace independently documents this gap in Mexico's federal legal corpus at obligation-by-obligation resolution. The BPE-ICR structural analysis is a dependent formalisation: its edge weights were partly calibrated from ML feature importance results. Its finding that N02 (Legal_Anchoring) has the highest Impact Reach among conversion-chain nodes (IR = 3.599) is therefore consistent with — but not independent of — the ML signal. This two-method consistency is suggestive; it does not constitute independent confirmation."

---

### 2B — For the empirical core section (MINIMUM_VIABLE_PUDDING.md Section 2)

**REPLACE:**
> "The dominance of regulatory quality over liberal democracy in the ML model suggests that state capacity, not regime type, is the more proximate structural associate of internalisation."

**WITH (unchanged — this formulation was already correct):**
> "Within this model specification, regulatory quality (rq_est) shows stronger statistical association with ICI variation than regime-type indicators. This ordering may not be stable across alternative model specifications." *(Add italicised note: "Model C does not outperform the lag-1 persistence baseline. Feature importance findings describe associative patterns in a model with near-zero cross-national predictive power, not causal determinants.")*

---

### 2C — For any sentence containing "converge" or "independent confirmation"

**REPLACE any of:**
- "three methods independently confirm"
- "convergent evidence from ML, NormTrace, and BPE-ICR"
- "independent triangulation"
- "three lines of evidence confirm"

**WITH (choose the appropriate version):**

*Short version (for in-text citations):*
> "Two methodologically independent approaches (ML panel analysis and NormTrace legal mapping) are consistent with this finding; BPE-ICR formalises this interpretation rather than independently testing it."

*Long version (for methodology sections):*
> "The research package uses three analytical approaches, but only two are methodologically independent. The ML/ICI panel model identifies regulatory quality and path dependence as the dominant statistical associates of ICI variation across 18 Latin American countries. NormTrace legal mapping independently documents — at obligation-by-obligation resolution in Mexico's federal corpus — a systematic gap between treaty ratification and domestic legal anchoring. These two findings, derived from entirely distinct data sources and methods, are mutually consistent. The BPE-ICR prototype formalises the conversion chain hypothesis in graph form; its edge weights draw on ML feature importance, making it a structured elaboration of the ML findings rather than an independent test. The BPE-ICR's value is not additional independent confirmation but analytical precision: it specifies which structural relationships the ML findings imply, and which of those structural relationships carry the most downstream propagation potential."

---

### 2D — For the "candidate leverage point" claim (MINIMUM_VIABLE_PUDDING.md Section 7)

**REPLACE:**
> "Legal Anchoring (N02) has the highest non-exogenous LPS — the key conversion bottleneck; improving it propagates broadly downstream."

**WITH:**
> "Legal Anchoring (N02) has the highest Impact Reach (IR = 3.599) among nodes embedded in the conversion chain — meaning structural changes at N02 propagate most broadly to downstream institutional capacity. N02's LPS rank (4–5 in the baseline, never reaching top-3 under Monte Carlo edge-weight sensitivity) is less stable than its IR rank. The defensible structural claim is: N02 is the highest-reach node in the conversion chain, not the highest LPS node. Executive_Discretion (N14) has the highest LPS (2.778) but with ambivalent sign; its direction of influence is context-dependent."

---

### 2E — For the BPE-ICR section overall description

**REPLACE:**
> "Candidate leverage point interpretation: Legal Anchoring (N02) has the highest impact reach among actionable institutional nodes. This is consistent with the Koh (1997) / Chayes & Chayes (1995) theoretical claim: converting ratification into anchored domestic law is the single most impactful stage of the conversion chain."

**WITH:**
> "Structural reach analysis: Legal Anchoring (N02) has the highest Impact Reach (IR = 3.599) among conversion-chain nodes — meaning that structural changes at N02 propagate most broadly to downstream nodes in this hypothesised graph. This is consistent with the Koh (1997) / Chayes & Chayes (1995) theoretical claim about the centrality of legal anchoring. However, N02's LPS rank is sensitive to edge-weight assumptions: under ±50% Monte Carlo perturbation of the five highest-IR edges, N02 never ranks in the top 3 by LPS. The IR finding is more stable. Treat N02 as a structural reach candidate, not a confirmed leverage point."

---

## 3. Locations Where Replacement Must Be Applied

| Document | Section | Action |
|----------|---------|--------|
| MINIMUM_VIABLE_PUDDING.md | Section 2 (Empirical Core) | Add lag-1 baseline note |
| MINIMUM_VIABLE_PUDDING.md | Section 7 (BPE-ICR) | Replace LPS claim; use IR claim |
| MINIMUM_VIABLE_PUDDING.md | Section 8 (Limitations) | Add triangulation dependency as limitation |
| EMPIRICAL_CORE_SUMMARY.md | Section 5 (Validation) | Add note that Model C does not beat lag-1 |
| EMPIRICAL_CORE_SUMMARY.md | Section 7 (Feature Importance) | Qualify importance as associative not predictive |
| EPISTEMIC_BOUNDARIES.md | E3 | Already correctly identifies the dependency — no change needed |
| CRITICAL_ATTACK.md | Section 1.5 | Already correctly identifies the issue — no change needed |

All replacements are applied in **UPDATED_MINIMUM_VIABLE_PUDDING.md**. The source documents (EMPIRICAL_CORE_SUMMARY.md, BPE_ICR_METHOD_NOTE.md) are not modified; they retain their original analysis for provenance. Researchers who need the updated framing should cite UPDATED_MINIMUM_VIABLE_PUDDING.md alongside the source documents.

---

*End of TRIANGULATION_REWRITE.md.*
