# DYNAMIC INSTITUTIONAL PROPAGATION MODEL
## International Health Obligation Internalisation — Systems Map

**Author:** Adela Beatriz Santos Domínguez, Global Health Centre, Geneva Graduate Institute
**Compiled:** 2026-05-14
**Status:** Working document — part of integrated research package

> **Epistemological framing:** This model is an exploratory systems-structure map, not a causal model.
> Directed edges represent theorised influence pathways, not identified causal effects. Signs and
> intensities are hypotheses derived from three distinct evidence layers (ML, legal/NormTrace,
> theoretical) and should be treated with corresponding uncertainty. The model is designed to be
> edited, challenged, and updated as evidence accumulates.

---

## 1. What This Document Is

This document formalises the dynamic propagation logic implicit in the theory backbone (THEORY_BACKBONE.md) and the Mexico legal illustration (MEXICO_LEGAL_ILLUSTRATION.md). It provides a structured graph of nodes, directed edges, signs, intensities, evidence bases, and feedback loops that can be used to:

- ground the BPE-ICR prototype in Step 7;
- identify candidate leverage points for capacity-building analysis;
- connect empirical findings (ML), legal observations (NormTrace), and theoretical claims (literature) in a transparent, auditable structure.

---

## 2. Source Separation

**What the ML model shows (empirical associations, n=18 countries, 2011–2024):**
- Regulatory quality (rq_est) is the dominant predictor of ICI (importance 0.565)
- Temporal trend (year_trend) is the second strongest signal (0.348) — consistent with path dependence
- Societal polarisation (v2smpolsoc), leader-centred legitimation (v2exl_legitlead), and deliberation quality (v2dlcountr) are statistically associated with ICI variation
- Populism × ideology interaction has modest but consistent importance
- Liberal democracy, legislative opposition participation, and executive constraints have lower but non-zero importance
- R² = 0.044 (near-zero global predictive power) — the main structure is within-country over time, not cross-national
- Configurational profiles: constrained polarised, high-capacity structured, moderate-capacity developing

**What NormTrace observes (Mexico legal-institutional diagnosis):**
- 31% of IHR 2005 obligations have no or indirect domestic anchoring (level 0–1)
- 58% have partial anchoring (level 2) — statutory basis without operational procedures
- Only 11% have strong anchoring (level 3–5)
- Dominant gap types: procedural (34%), regulatory (30%), rights safeguard (12%)
- The 1985 Reglamento Sanidad Internacional anchors 25/78 rows — systemic obsolescence risk
- NFP designation is legally grounded but procedurally underdeveloped
- Federal-state coordination gap is structural
- Legislative oversight is ratification-focused, not implementation-monitoring
- Executive discretion (CSG, Art. 29 CPEUM) is constitutionally significant
- D1_legal = 60 despite D2 = 100 (the ratification-implementation gap)

**What the systems model hypothesises (theorised, not empirically confirmed):**
- Legal anchoring quality mediates the conversion of international obligations into domestic capacity
- Administrative coordination quality moderates whether legal anchoring translates to operational implementation
- Legislative oversight provides the feedback loop that corrects implementation drift
- Executive discretion has non-linear effects: stabilising in acute emergencies, potentially eroding over time
- Regulatory quality aggregates the effects of legal anchoring, coordination, and accountability
- Path dependence dominates: accumulated capacity (stocks) drives future capacity more than any single policy intervention (flow)

---

## 3. Node Definitions

| Node ID | Label | Description | ICI Dimension / Predictor |
|---------|-------|-------------|--------------------------|
| N01 | International_Obligation | Obligation entering domestic system (IHR, FCTC, Pandemic Agreement, WHA resolution) | External trigger |
| N02 | Legal_Anchoring | Quality and specificity of domestic legal vehicle for the obligation (constitutional, statutory, regulatory) | D1_legal |
| N03 | Treaty_Ratification | Formal ratification of international instruments; breadth of treaty engagement | D2_ratification |
| N04 | Focal_Point_Mandate | Designation of institution(s) with formal operational responsibility for IHR/health governance | Theorised mediator |
| N05 | Admin_Coordination | Inter-ministerial, inter-agency, and federal-state coordination capacity | Proxied by rq_est |
| N06 | WHA_Engagement | Active participation in WHO governance; WHA session engagement by role | D4_wha |
| N07 | FCTC_Compliance | Compliance with FCTC/MPOWER obligations; tobacco control governance capacity | D3_fctc |
| N08 | Normative_Change | Domestic normative adaptation; emergency law changes; post-crisis legal evolution | D5_norm_change |
| N09 | Legislative_Oversight | Parliamentary committee oversight; budget approval; treaty ratification; audit functions | v2exrescon; v2lgoppart |
| N10 | Reporting_Capacity | e-SPAR submissions; WHA reporting; domestic accountability reporting | D4_wha (partial) |
| N11 | Regulatory_Quality | State capacity to formulate and implement sound policies and regulations | rq_est (top predictor) |
| N12 | ICI_Score | Composite Internalisation Capacity Index (0–100) | Outcome |
| N13 | Impl_Durability | Embedded institutional routines that survive government transitions | year_trend; D5 |
| N14 | Executive_Discretion | Use of decree/emergency powers; personalised executive health governance | v2exl_legitlead; D5 |
| N15 | Deliberation_Quality | Quality of national deliberative processes; civil society engagement | v2dlcountr |
| N16 | Liberal_Democracy | Democratic accountability constraints; rule of law; civil liberties | v2x_libdem; v2xcl_rol |
| N17 | Veto_Players | Number of institutional actors whose agreement is required for policy change | n_veto_players |
| N18 | Populism_Config | Populism score interacted with left-right ideology; political-authority configuration | popul_x_lr |
| N19 | GDP_Capacity | State material resources (log GDP per capita; health expenditure) | log_gdp_pc; health_exp_gdp |
| N20 | Federal_State_Gap | Degree of misalignment between federal legal obligations and subnational implementation | Theorised; proxied by coordination gaps in NormTrace |
| N21 | Regulatory_Obsolescence | Age/currency of key domestic regulatory instruments relative to current international obligations | Theorised; observed in Mexico (1985 Reglamento) |

---

## 4. Directed Edges

Format: `Source → Target | Sign | Intensity | Evidence Basis | Uncertainty`

**Sign:** + (positive/reinforcing), − (negative/dampening), ± (conditional/ambivalent)
**Intensity:** Strong (S), Moderate (M), Weak/uncertain (W)
**Evidence basis:** E = empirical (ML), L = legal/NormTrace, T = theoretical literature, H = hypothesis only

---

### 4.1 Core conversion pathway

| Edge ID | Source | Target | Sign | Intensity | Evidence | Uncertainty | Notes |
|---------|--------|--------|------|-----------|----------|-------------|-------|
| E01 | N01_International_Obligation | N03_Treaty_Ratification | + | M | L, T | Low | Signal received via ratification gateway |
| E02 | N01_International_Obligation | N06_WHA_Engagement | + | M | E, L | Low | Participation in WHO governance reinforces obligation salience |
| E03 | N03_Treaty_Ratification | N02_Legal_Anchoring | + | M | T, L | Moderate | Ratification triggers but does not guarantee legal anchoring; gap documented in Mexico (D2=100, D1=60) |
| E04 | N02_Legal_Anchoring | N04_Focal_Point_Mandate | + | S | L, T | Moderate | Legal anchor provides the mandate for institutional focal point designation |
| E05 | N04_Focal_Point_Mandate | N05_Admin_Coordination | + | M | L, T | Moderate | Focal point drives inter-agency coordination; Mexico DGE → multi-ministry coordination |
| E06 | N05_Admin_Coordination | N08_Normative_Change | + | M | T | High | Coordination enables legislative/regulatory adaptation; theorised, not directly tested |
| E07 | N02_Legal_Anchoring | N10_Reporting_Capacity | + | M | L, T | Moderate | Legal mandate creates reporting obligations; procedural gaps in Mexico weaken this |
| E08 | N10_Reporting_Capacity | N06_WHA_Engagement | + | M | E, L | Moderate | Reporting feeds back into WHA participation quality |
| E09 | N12_ICI_Score | N13_Impl_Durability | + | S | E | Low | ICI accumulation → institutional memory (year_trend dominance in ML model) |
| E10 | N13_Impl_Durability | N12_ICI_Score | + | S | E, T | Low | Core path-dependence link: past ICI → future ICI |

### 4.2 Regulatory quality as aggregating node

| Edge ID | Source | Target | Sign | Intensity | Evidence | Uncertainty | Notes |
|---------|--------|--------|------|-----------|----------|-------------|-------|
| E11 | N02_Legal_Anchoring | N11_Regulatory_Quality | + | S | E, T | Moderate | Legal capacity is a component of regulatory quality |
| E12 | N05_Admin_Coordination | N11_Regulatory_Quality | + | S | E, T | Moderate | Coordination capacity is a component of regulatory quality |
| E13 | N09_Legislative_Oversight | N11_Regulatory_Quality | + | M | E, T | Moderate | Oversight reinforces regulatory accountability |
| E14 | N11_Regulatory_Quality | N12_ICI_Score | + | S | E | Low | Strongest empirical signal (rq_est importance = 0.565) |
| E15 | N19_GDP_Capacity | N11_Regulatory_Quality | + | M | E | Low | Material resources enable regulatory infrastructure (log_gdp_pc importance = 0.027) |

### 4.3 Democratic and political structure

| Edge ID | Source | Target | Sign | Intensity | Evidence | Uncertainty | Notes |
|---------|--------|--------|------|-----------|----------|-------------|-------|
| E16 | N16_Liberal_Democracy | N09_Legislative_Oversight | + | M | E, T | Moderate | Democratic systems maintain legislative oversight functions |
| E17 | N16_Liberal_Democracy | N11_Regulatory_Quality | + | M | E | Moderate | Correlated in data; direction of effect is theoretically plausible |
| E18 | N15_Deliberation_Quality | N10_Reporting_Capacity | + | M | E, T | Moderate | Deliberative capacity enables use of monitoring information |
| E19 | N15_Deliberation_Quality | N09_Legislative_Oversight | + | M | T | High | Theorised; civil society engagement strengthens legislative accountability |
| E20 | N18_Populism_Config | N14_Executive_Discretion | + | M | E, T | Moderate | Populist-authoritarian configurations associated with stronger personalised governance |
| E21 | N14_Executive_Discretion | N08_Normative_Change | ± | S | E, L | Moderate | Executive bypass can accelerate normative change (stabilising) or displace it (eroding); empirical and Mexico observation |
| E22 | N14_Executive_Discretion | N05_Admin_Coordination | − | M | L, T | High | Chronic executive bypass may weaken inter-agency coordination circuits; theorised |
| E23 | N18_Populism_Config | N11_Regulatory_Quality | − | M | E | Moderate | Constrained polarised profile has lower rq_est; direction partly established in ML |
| E24 | N17_Veto_Players | N02_Legal_Anchoring | ± | W | T | High | High veto players hinder new legal anchoring but protect existing anchors; Tsebelis ambivalence |
| E25 | N17_Veto_Players | N08_Normative_Change | − | W | T | High | High veto players slow normative adaptation; theorised |

### 4.4 Structural/contextual edges

| Edge ID | Source | Target | Sign | Intensity | Evidence | Uncertainty | Notes |
|---------|--------|--------|------|-----------|----------|-------------|-------|
| E26 | N20_Federal_State_Gap | N05_Admin_Coordination | − | M | L, T | Moderate | Federal-state gap weakens effective coordination; observed in Mexico NormTrace |
| E27 | N20_Federal_State_Gap | N10_Reporting_Capacity | − | M | L, T | Moderate | Implementation gaps at subnational level degrade aggregate reporting capacity |
| E28 | N21_Regulatory_Obsolescence | N02_Legal_Anchoring | − | S | L | Low | Obsolete regulation = anchoring that fails to cover current obligations; directly observed in Mexico (1985 Reglamento) |
| E29 | N21_Regulatory_Obsolescence | N04_Focal_Point_Mandate | − | M | L, H | Moderate | Old mandates may not reflect current institutional architecture |
| E30 | N19_GDP_Capacity | N05_Admin_Coordination | + | M | E | Moderate | Wealthier states have more administrative infrastructure (health_exp_gdp importance) |
| E31 | N06_WHA_Engagement | N03_Treaty_Ratification | + | W | T | High | Engagement may support future treaty uptake; weak and speculative |

---

## 5. Feedback Loops

### FL-1: Path Dependence Loop (Reinforcing)
**ICI → Durability → ICI (R+)**

`N12_ICI_Score → N13_Impl_Durability → N12_ICI_Score`

This is the dominant structural loop in the system, consistent with the empirical finding that year_trend is the second strongest predictor. Countries that accumulate ICI capacity build institutional memory that makes future capacity accumulation cheaper and more likely. This is a *reinforcing (positive) feedback loop* — it amplifies both capacity building and capacity deficits. Countries on a high-capacity trajectory tend to continue improving; countries on a low-capacity trajectory face increasing costs to catch up.

**Evidence basis:** E (year_trend dominance); T (Arthur, Sterman)
**Mexico observation:** MEX LOOCV-MAE = 3.3 (most predictable trajectory) is consistent with this loop being the dominant dynamic.

### FL-2: Regulatory Quality Feedback Loop (Reinforcing)
**Legal_Anchoring → Regulatory_Quality → ICI → Durability → Regulatory_Quality (R+)**

`N02 → N11 → N12 → N13 → N11` (via embedded institutional capacity)

Stronger legal anchoring contributes to regulatory quality; regulatory quality drives ICI; high ICI embeds institutional capacity; embedded capacity maintains and strengthens regulatory infrastructure. This is a reinforcing loop with a longer time constant than FL-1.

**Evidence basis:** E, T
**Uncertainty:** High — the feedback from ICI to regulatory quality is theorised, not directly estimated.

### FL-3: Deliberation-Monitoring-Correction Loop (Balancing)
**Reporting_Capacity → WHA_Engagement → International_Accountability → (pressure) → Legal_Anchoring**

`N10 → N06 → (international signal) → N01 → N02` (via reputational/normative pressure)

When reporting capacity is high, WHA engagement quality improves; better engagement signals performance gaps to the international community; this can create reputational pressure that motivates domestic legal reform. This is a *balancing (negative) feedback loop* — it provides correction when performance diverges from obligation. In Dai (2005)'s terms: monitoring information feeds back into domestic mobilisation.

**Evidence basis:** T, L
**Uncertainty:** High — the causal pathway from WHA engagement to domestic legal reform is theorised and politically contingent.

### FL-4: Executive Discretion Loop (Conditional)
**Populism_Config → Executive_Discretion → Admin_Coordination (−) → Regulatory_Quality → ICI**

`N18 → N14 → N05 (−) → N11 → N12`

In high-populism/high-personalisation contexts, executive discretion tends to bypass coordination circuits. Weakened coordination reduces regulatory quality, reducing ICI. This is a *potentially reinforcing negative loop* in low-capacity contexts — executive bypass reinforces the conditions that make it likely to continue. In acute emergencies the sign of E21 (executive → normative change) is positive, but chronic reliance on executive governance produces negative effects through E22.

**Evidence basis:** E (populism/legitlead importance), L (Mexico COVID observation), T (O'Donnell)
**Uncertainty:** Moderate — the sign of E22 is the key uncertainty; the net loop direction depends on duration and extent of executive bypass.

### FL-5: Regulatory Obsolescence Trap (Reinforcing Negative)
**Regulatory_Obsolescence → Legal_Anchoring (−) → Focal_Point_Mandate (−) → Admin_Coordination → Regulatory_Quality**

`N21 → N02 (−) → N04 (−) → N05 → N11`

When key regulatory instruments become obsolete, legal anchoring quality degrades. This weakens focal point mandates and coordination capacity, reducing regulatory quality. If this loop runs without correction (i.e., without regulatory update — which requires political will and veto player navigation), it can lock a country into nominal compliance (high D2, low D1). Mexico's 1985 Reglamento Sanidad Internacional is the empirical reference for this trap.

**Evidence basis:** L (NormTrace Mexico), T (Chayes & Chayes)
**Uncertainty:** Moderate — the lock-in dynamic is plausible but the severity depends on whether informal procedures substitute for formal anchoring.

---

## 6. Propagation Logic

**General rule:** A signal (international obligation) entering the system at N01 must traverse the conversion chain before it can produce durable domestic capacity at N13. Each edge in the chain can attenuate, amplify, or block the signal.

**Key transmission principles:**

1. *Ratification without anchoring = signal received but not transmitted downstream.* E01+E03 exist, but if E03 is weak (D2≠D1 gap), the obligation reaches the legal layer only nominally. All downstream nodes receive a diminished signal.

2. *Focal point without coordination = signal routed but not delivered.* E04+E05 transmit to the coordination layer, but if coordination capacity (rq_est) is low, the signal dissipates across agencies and ministries without producing integrated action. The Mexico federal-state gap (N20) is the structural manifestation of this failure mode.

3. *Legal anchoring without oversight = no correction mechanism.* Without FL-3 (balancing loop), implementation drift is not corrected. The system may appear functional based on formal documents while actual capacity diverges from legal prescription.

4. *High regulatory quality as a bypass:* Because N11 (regulatory quality) aggregates inputs from N02, N05, and N09, improvements in any one of these can partially compensate for deficits in others. This is why the ML model's dominant predictor is rq_est (the aggregate) rather than any single institutional variable — the model is detecting the composite outcome of multiple institutional pathways.

5. *Path dependence dominance:* FL-1 (path dependence loop) means that the current level of N12 (ICI) is the strongest predictor of future N12. This has two implications: (a) countries on good trajectories need maintenance, not transformation; (b) countries in low-capacity equilibria may need external shocks or sustained policy effort to escape the reinforcing negative loop.

---

## 7. Uncertainty Register

| Edge / Loop | Uncertainty source | Direction of risk |
|-------------|-------------------|------------------|
| E03 (Ratification → Legal Anchoring) | Political will to translate; veto players | May be weaker than assumed |
| E06 (Coordination → Normative Change) | Political economy of regulatory reform | May require legislative alignment |
| E22 (Executive Discretion → Coordination, −) | Sign depends on duration; ambivalent | May be positive short-term, negative long-term |
| E24/E25 (Veto Players) | Ambivalent direction in theory | Net effect empirically unresolved |
| FL-3 (Deliberation-Monitoring) | Causal pathway through international reputational pressure is long | May not operate at sufficient speed |
| FL-4 (Executive Discretion Loop) | Conditional on political context | Context-specific; cannot be generalised |

---

## 8. Data Proxies

For use in the BPE-ICR prototype (Step 7), nodes can be proxied by the following available variables:

| Node | Proxy variable | Source |
|------|---------------|--------|
| N02 Legal_Anchoring | D1_legal (ICI component) | e-SPAR IHR Capacity 1 |
| N03 Treaty_Ratification | D2_ratification | WHO/PAHO treaty database |
| N06 WHA_Engagement | D4_wha | WHA participation records |
| N07 FCTC_Compliance | D3_fctc | WHO FCTC Secretariat |
| N08 Normative_Change | D5_norm_change | PANDEM-C + V-Dem v15 |
| N09 Legislative_Oversight | v2exrescon, v2lgoppart | V-Dem v15 |
| N11 Regulatory_Quality | rq_est | WGI (World Bank) |
| N12 ICI_Score | ICI | Constructed (this project) |
| N14 Executive_Discretion | v2exl_legitlead, D5 | V-Dem v15; ICI |
| N15 Deliberation_Quality | v2dlcountr | V-Dem v15 |
| N16 Liberal_Democracy | v2x_libdem | V-Dem v15 |
| N17 Veto_Players | n_veto_players | DPI 2020 |
| N18 Populism_Config | popul_x_lr | GlobalPopulismDB |
| N19 GDP_Capacity | log_gdp_pc, health_exp_gdp | WDI |
| N04 Focal_Point_Mandate | NormTrace anchoring score (OBL-001) | NormTrace (qualitative → ordinal) |
| N20 Federal_State_Gap | NormTrace gap_type=federal_implementation_gap (count) | NormTrace |
| N21 Regulatory_Obsolescence | NormTrace: regulatory obsolescence flags | NormTrace |

---

*End of DYNAMIC_INSTITUTIONAL_PROPAGATION_MODEL.md. Proceed to STEP 7 (BPE-ICR prototype).*
