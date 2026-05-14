# VISUAL SPECIFICATIONS
## Analytical Diagrams — Global Health Obligation Internalisation Research Package

**Author:** Adela Beatriz Santos Domínguez, Global Health Centre, Geneva Graduate Institute
**Compiled:** 2026-05-14
**Purpose:** Specification documents for five analytical visuals. These are production-ready briefs for a graphic designer or for rendering in tools such as Mermaid, draw.io, R/ggplot2, or Python/matplotlib. Each specification defines: content, layout logic, encoding decisions, labelling requirements, and what must NOT be shown.

> **Design principle for the entire set:** Visuals must be honest about uncertainty.
> No line should imply causation. Every arrow is a "may influence" or "is associated with."
> Empirical findings, theoretical structure, and hypothesised systems pathways use
> distinct visual encodings. Audiences must be able to distinguish them by visual code alone.

---

## VISUAL 1 — Research Architecture Diagram
### "How the three evidence layers connect"
**Intended use:** First figure in any paper or presentation introducing the research programme.
**Target audience:** All academic audiences; mixed governance/methods readership.
**Format:** Landscape, single page (A4 or 16:9 slide). No animation required.

---

### 1.1 Purpose
This diagram shows the overall architecture of the research package: three methodologically distinct components (ML/ICI, NormTrace, BPE-ICR), what each produces, and how their outputs relate to the central research question. It must make unmistakably clear that the three components are not a unified causal model — they are three separate lenses on the same problem.

---

### 1.2 Layout

**Three vertical columns**, one per evidence layer, with a shared research question banner at top and a shared "inference zone" at bottom:

```
┌─────────────────────────────────────────────────────────────────────┐
│ RESEARCH QUESTION: What domestic legal-institutional architecture     │
│ determines whether international health obligations become durable    │
│ domestic capacity?                                                    │
└─────────────────────────────────────────────────────────────────────┘

   COLUMN 1                COLUMN 2               COLUMN 3
   ML / ICI MODEL          NORMTRACE              BPE-ICR
   (Empirical-statistical) (Legal-qualitative)    (Systems-structural)

   [Panel data box]        [Legal corpus box]     [21-node graph box]
   18 countries            Mexico federal law      Directed graph
   2011-2024               45 IHR obligations      31 edges
   N=252                   18 instruments          5 feedback loops

        ↓                        ↓                      ↓
   [Output box]            [Output box]           [Output box]
   ICI scores              Anchoring profile      IR/CR/LPS scores
   Feature importance      Gap typology           Leverage candidates
   Configurations          Structural risks       Fragile chains

                     ↓ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ↓
         ┌───────────────────────────────────────────────────┐
         │ CONVERGENT STRUCTURAL HYPOTHESIS (not causal proof)│
         │ Legal anchoring as candidate conversion bottleneck │
         │ Path-dependence as dominant structural dynamic     │
         └───────────────────────────────────────────────────┘
```

---

### 1.3 Visual encoding rules

**Column separators:** Solid thick lines separate the three columns. No arrows cross columns (cross-column arrows imply the outputs were inputs to each other, which is not true).

**Method boxes:** Each column's method box uses a distinct background fill:
- Column 1 (ML/ICI): mid-blue background (empirical/quantitative coding)
- Column 2 (NormTrace): warm amber/ochre background (legal/qualitative coding)
- Column 3 (BPE-ICR): light grey with thin blue border (structural/hypothetical coding)

**Arrows within columns:** Single-headed, solid arrows indicating "produces."

**Bottom convergence zone:** Dashed-border box. The dashed border signals that the convergence is interpretive, not derived. Label clearly: "Convergent structural hypothesis — not a unified model." Font should be italic, one size smaller than main labels.

**Limitations footnote (must include):** One-line footnote below the diagram: "NormTrace outputs are AI-assisted and preliminary. BPE-ICR edge weights are researcher-assigned hypotheses. ML R² = 0.044."

---

### 1.4 What must NOT appear

- No causal arrows between columns.
- No unified "model" box that aggregates all three.
- No numbers from BPE-ICR (LPS values) in this diagram — they belong in Visual 4 or 5.
- No country names except in a legend for the ML column.

---

---

## VISUAL 2 — Propagation Flow Diagram
### "How an international obligation travels (or stalls) through the domestic system"
**Intended use:** Core analytical figure for methods/theory sections of the paper.
**Target audience:** Health governance scholars, policy audiences familiar with institutional analysis.
**Format:** Portrait, single page. Linear flow with lateral attenuation indicators.

---

### 2.1 Purpose
This diagram shows the five-stage conversion chain as a directed flow, with signal attenuation at each stage represented visually. It must communicate: (a) what happens at each stage; (b) what can block or weaken the signal; (c) which evidence layer documents each stage; (d) Mexico's anchoring profile mapped onto the stages.

---

### 2.2 Layout

Five horizontal stages arranged as a left-to-right flow pipeline:

```
STAGE 1         STAGE 2         STAGE 3         STAGE 4         STAGE 5
International   Legal           Administrative  Legislative     Implementation
Obligation      Anchoring       Coordination    Oversight       Durability
  [N01/N03]      [N02]           [N04/N05]       [N09/N10]       [N13]
  D2_ratif.      D1_legal        rq_est          v2exrescon      year_trend

    │ ─────────→ │ ─────────→ │ ─────────→ │ ─────────→ │
    │  GATEWAY   │  ANCHOR    │  ROUTE     │  CORRECT   │  STORE
                                                                    
  ML evidence:                                              ML evidence:
  D2 high         D1 < D2                                  year_trend #2
  (100 for Mexico) (60 for Mexico)                         (path dependence)

  NormTrace:                NormTrace:       NormTrace:
  Treaty                    avg 1.76/5        Congress
  ratification              anchoring         betweenness=0
  complete                  (31% at 0-1)

    ↓               ↓               ↓               ↓
  [BLOCKER]       [BLOCKER]       [BLOCKER]       [BLOCKER]
  Low formal      Obsolete reg.   Exec bypass     Weak oversight
  engagement      (1985 Reglam.)  (exec. decree)  (no monitoring)
  E01 weak        FL-5 active     E22 negative     FL-3 absent
```

---

### 2.3 Visual encoding rules

**Signal width metaphor:** The flow pipeline should be visualised as a pipe (or arrow with varying width) that narrows at points of known attenuation. Use graduated width — widest at Stage 1 entry, potentially narrower at Stage 2 (ratification→anchoring gap), Stage 3 (coordination capacity), etc. Mexico-specific widths should reflect its empirical/legal profile.

**Stage boxes:** Uniform rectangular boxes with stage number and label. Inside each box: the relevant ICI dimension and its Mexico 2024 value.

**Blockers:** Below each stage transition arrow, a downward-pointing blocker indicator (small red or orange triangle) with label. Blockers correspond to documented failure modes, not hypothetical ones. Each blocker cites its evidence source in parentheses: (ML), (NormTrace), or (hypothesis).

**Two evidence lanes:** Below the main pipeline, two horizontal annotation lanes:
- Lane A (ML evidence): documents what the statistical model shows about each stage.
- Lane B (NormTrace evidence): documents what the legal analysis shows about Mexico.
Keep these lanes visually distinct from the pipeline — different background shade, smaller text.

**Feedback loop indicators:** Two small feedback arrows (semi-circular) placed at: Stage 1→Stage 4 (FL-3, balancing, dashed because it is unmodelled) and Stage 5→Stage 2 (FL-2, reinforcing, solid because it is modelled). Label each: "FL-3 (hypothesised)" and "FL-2 (modelled)".

**Legend:** Required. Four items: (1) Stage box; (2) Blocker triangle; (3) ML evidence lane; (4) NormTrace evidence lane. Plus note: "Dashed feedback arrows = theorised, not modelled in BPE-ICR."

---

### 2.4 What must NOT appear

- No LPS numbers in this diagram.
- No claim that the pipeline is causal — if a title is needed, use: "Conversion stages and documented blockages" not "How internalisation works."
- No feedback arrow for FL-1 (path dependence) — it belongs in Visual 3.
- No attenuation percentages — all width differences should be illustrative only, not quantified.

---

---

## VISUAL 3 — Signal Loss Map
### "Where and why the signal attenuates"
**Intended use:** Companion to Visual 2 in methods sections; useful for capacity-building audiences.
**Target audience:** Policy practitioners, public health legal officers, capacity-building planners.
**Format:** Portrait, one page. Annotated node-and-edge map focused on attenuation points.

---

### 3.1 Purpose
This visual identifies the specific nodes and edges where signal attenuation is most severe (lowest edge weights or documented gaps) and codes them by evidence type. It answers the question: "Where specifically does the internalisation signal get lost?"

---

### 3.2 Layout

**Left half:** A simplified version of the BPE-ICR graph showing only the nodes and edges in the core conversion pathway (N01 → N03 → N02 → N04 → N05 → N11 → N12 → N13). Peripheral nodes are collapsed into category labels at the margins.

**Right half:** An annotated "attenuation register" — a simple two-column table listing each major attenuation point with:
- Node/Edge where signal weakens
- Evidence base (ML / NormTrace / BPE-ICR hypothesis)
- Observed value or gap indicator
- Rescue condition (what would restore signal)

```
ATTENUATION REGISTER

Location          │ Evidence    │ Indicator              │ Rescue condition
──────────────────┼─────────────┼────────────────────────┼────────────────────────────
E03: D2 → D1      │ EMP+LEG     │ MEX D2=100, D1=60       │ Legal reform updating 1985
                  │             │ 40pt gap                │ Reglamento to IHR 2005 std
──────────────────┼─────────────┼────────────────────────┼────────────────────────────
N02 avg anchoring │ LEG (prelim)│ 1.76/5; 31% at 0-1     │ Procedural codification;
                  │             │                         │ statutory update
──────────────────┼─────────────┼────────────────────────┼────────────────────────────
E21/E22: Exec.    │ HYP+EMP     │ Sign ambivalent;        │ Institutional circuit design
bypass            │             │ E22 negative            │ that survives emergency use
──────────────────┼─────────────┼────────────────────────┼────────────────────────────
FL-3: Oversight   │ THE         │ Congress betw.=0.000    │ Parliamentary health
feedback absent   │             │ NormTrace network       │ committee oversight mandate
──────────────────┼─────────────┼────────────────────────┼────────────────────────────
N21 → N02:        │ LEG         │ 1985 Reglamento         │ Regulatory update law;
Obsolescence      │             │ anchors 25/78 rows      │ IHR 2024 alignment reform
──────────────────┼─────────────┼────────────────────────┼────────────────────────────
N20: Federal gap  │ LEG (prelim)│ LGS Art.13 does not     │ Federal-state health law
                  │             │ operationalise subn.    │ framework; NOM development
```

---

### 3.3 Visual encoding on the graph (left half)

**Edge thickness:** Proportional to intensity_numeric. Thin lines = low weight. E28 (Obsolescence → Legal, −0.7) and E22 (Executive → Coordination, −0.5) should be thinner and red-coloured to indicate dampening.

**Node colour code:**
- Green: node has documented proxy with data available (N02, N11, N12, N13)
- Orange: node is theorised with partial proxy (N04, N05, N09)
- Red: node represents documented gap/vulnerability (N21, N20)
- Grey: exogenous context (N14 in this context)

**Signal flow animation description (for slide version only):** If animated, a dot should travel from N01 with full brightness, losing brightness at each attenuating edge, arriving at N13 as a dim dot — viscerally illustrating loss of signal.

**Evidence type legend:** Three icons (bar chart = ML empirical; scales/gavel = NormTrace legal; dashed circle = BPE-ICR hypothesis) placed adjacent to each attenuation annotation.

---

### 3.4 What must NOT appear

- LPS scores (belong in Visuals 4/5).
- "Causal" in any label.
- Rescue conditions framed as policy recommendations — frame as "conditions associated with signal recovery" not "what governments should do."

---

---

## VISUAL 4 — Simplified Systems Map (Systems-Thinking Audiences)
### "Feedback structure of the internalisation system"
**Intended use:** Presentations to complex systems, global health governance, or inter-disciplinary research audiences.
**Target audience:** Systems theorists, complexity researchers, interdisciplinary health governance scholars.
**Format:** Landscape, single page. Causal loop diagram (CLD) conventions.

---

### 4.1 Purpose
This visual uses standard Causal Loop Diagram (CLD) conventions to show the five feedback loops, emphasising their type (reinforcing/balancing), their evidence basis, and the uncertainty of their dynamics. It is designed for audiences who know CLD conventions and understand that a CLD is a structural hypothesis, not a causal model.

---

### 4.2 Layout

Use CLD conventions (Sterman 2000):
- Nodes as variable labels (not boxes)
- Arrows with + (reinforcing) or − (dampening) polarity markers at arrowhead
- Loop labels with R (reinforcing) or B (balancing) and a loop number
- Loop polarity determined by counting negative signs

**Variables to include (from node list, simplified labels):**

```
Legal Anchoring ─────────(+)──────────→ Regulatory Quality ─(+)──→ ICI Score
        ↑                                      ↑                         │
        │                                      │                         │
        (−)                              Admin Coordination         Impl. Durability
        │                                      │ ↑                        │
Regulatory                            (+)   (+)│                (R1: Path Dep.)
Obsolescence                   Focal Point     │                         ↓
(FL-5: R−)                      Mandate        │                   Regulatory Quality
                                              (−)              (FL-2: R+, uncertain)
                           Executive ─(−)────→│
                           Discretion          
                              ↑    ↑                    
                            (+)  (±)  ←─ Normative Change
                          Populism/    (FL-4: conditional)
                          Political
                          Config.

Reporting ─(+)─→ WHA Engagement ─ ─ ─(?)─ ─→ [Reputational
Capacity                                         Pressure]─ ─→ Legal Anchoring
                                         (FL-3: B, dashed = unmodelled)
```

---

### 4.3 Visual encoding rules

**Line style:**
- Solid arrows: modelled in BPE-ICR (edge exists in edges.csv)
- Dashed arrows: theorised but not modelled (FL-3 reputational pressure path)
- Dotted arrows: hypothesised with high uncertainty (FL-4 conditional loop)

**Loop polarity labels:** R+ (reinforcing positive), R− (reinforcing negative), B (balancing), and "?" for FL-3 (unresolved). Each loop label includes its empirical grounding code: (ML), (ML+THE), (THE), (LEG+THE).

**Evidence quality shading:** Each arrow has a small circle at its base coded by evidence type (blue=ML, amber=NormTrace, grey=theoretical). Where multiple evidence types support an edge, use a divided circle.

**Uncertainty register:** Small legend box in the corner with three items:
- Highest uncertainty edges: E22 (sign ambivalent), E24/E25 (veto players), FL-3 (mechanism off-graph)
- "All polarity labels are structural hypotheses. Loop dynamics require simulation."

---

### 4.4 What must NOT appear

- LPS or IR/CR numbers — these are BPE-ICR outputs, not CLD concepts.
- Country-specific data (this is a cross-national structural diagram).
- Phrases like "lever" or "intervention point" — CLDs show structure, not policy handles.
- Any claim that the loop directions are confirmed — all must be labelled as "proposed."

---

---

## VISUAL 5 — Academically Conservative Architecture (Governance / Legal Scholars)
### "Institutional conversion chain with documented gaps"
**Intended use:** Legal and public administration journals; WHO/PAHO policy briefs; legal scholar audiences.
**Target audience:** International health lawyers, public health law scholars, comparative constitutionalists, governance researchers.
**Format:** Portrait, one page. Tabular/textual hybrid, minimal arrows.

---

### 5.1 Purpose
This visual takes a deliberate step away from the dynamic-systems aesthetic of Visuals 2–4. For legal and governance scholars, a diagram full of arrows with ± signs and feedback loops may read as scientism. This visual instead presents the conversion architecture as a structured descriptive table with conditional annotations — an approach legible to legal analysts and policy lawyers.

---

### 5.2 Layout

**Two-panel layout:**

**Panel A (top): The Conversion Architecture**

A five-row table (one row per conversion stage) with three columns:

| Stage | What is required | Documented in Mexico | Status |
|-------|-----------------|----------------------|--------|
| 1. Signal reception | Treaty ratification; WHA engagement | D2 = 100; D4 = 43.8 | Partial — ratification complete; WHA engagement moderate |
| 2. Legal anchoring | Domestic legal instrument explicitly incorporating the obligation | Avg anchoring 1.76/5; 31% at 0–1 | Gap — systematic procedural underanchoring |
| 3. Administrative operationalisation | Designated focal agency with inter-ministerial mandate | DGE designated (2025); coordination mechanisms not codified | Partial — NFP designated; coordination informal |
| 4. Accountability and feedback | Parliamentary oversight; civil society monitoring | Congress betweenness = 0.000; no formal IHR review mechanism | Gap — implementation monitoring absent |
| 5. Institutional durability | Embedded routines surviving government transitions | Best-fit LOOCV trajectory (MAE=3.3) consistent with path stability | Path stability observed but mechanisms informal |

**Colour coding for Status column:** Three colours only — Partial (amber), Gap (red), Functional (green). No other visual complexity.

**Panel B (bottom): Three critical legal gaps**

A three-box row, each box describing one gap with:
- Gap label
- Instrument(s) affected
- Evidence type (LEG/ML)
- Scale of uncertainty (Preliminary / Validated)

```
┌──────────────────────┐  ┌──────────────────────┐  ┌──────────────────────┐
│ REGULATORY            │  │ FEDERAL-STATE         │  │ IHR 2024 READINESS   │
│ OBSOLESCENCE          │  │ COORDINATION GAP      │  │ GAPS                 │
│                       │  │                       │  │                      │
│ 1985 Reglamento       │  │ LGS Art.13 does not   │  │ National IHR         │
│ anchors 25/78 mapping │  │ operationalise        │  │ Authority, sus.fin., │
│ rows; no IHR 2005     │  │ subnational IHR       │  │ equitable access     │
│ alignment             │  │ obligations           │  │ unanchored           │
│                       │  │                       │  │                      │
│ Evidence: LEG (prelim)│  │ Evidence: LEG (prelim)│  │ Evidence: LEG (prelim│
│ Uncertainty: HIGH     │  │ Uncertainty: HIGH     │  │ + IHR 2024 text)     │
└──────────────────────┘  └──────────────────────┘  └──────────────────────┘
```

---

### 5.3 Visual encoding rules

**Typography-driven:** Hierarchy through font weight and size, not colour gradients or complex shapes. Legal audiences expect tables, not diagrams.

**Colour palette:** Maximum four colours — white background, black text, amber (partial), red (gap). No gradients, no transparency.

**Footnote block (mandatory):**
> "Stage descriptions synthesise ICI empirical data (ML model, R², LOOCV) and NormTrace preliminary legal analysis (AI-assisted; not yet expert-validated). The 'Status' column reflects the current state of documentation, not a legal compliance assessment. All NormTrace findings require expert legal review before any compliance or policy inference."

**No feedback loops, no edge weights, no LPS:** This audience needs the substantive claim without the methodological machinery. The machinery is documented elsewhere and can be cited.

---

### 5.4 What must NOT appear

- Circulatory/immune metaphor imagery — this audience will find it reductive.
- Probability or confidence interval language — this audience will want legal source citations instead.
- The word "leverage" in connection with any specific legal reform — this implies prescription the analysis cannot support.
- ML-specific terminology (R², LOOCV, feature importance) in the main body — relegate to footnote for the methodologically curious.

---

---

## Cross-Visual Consistency Notes

All five visuals must share the following encoding conventions:

**Evidence type coding** (used in Visuals 1, 2, 3, 4):
- Blue fill / blue solid line = ML empirical (ICI/RF)
- Amber fill / amber solid line = NormTrace legal (Mexico, preliminary)
- Grey dashed = BPE-ICR systems hypothesis
- No fill / white = theoretical literature (Koh, Chayes & Chayes, etc.)

**Uncertainty signal** (used in all five visuals):
- Dashed lines / dashed borders = theorised, not modelled or validated
- Asterisk (*) or small annotation = "preliminary, requires expert review"
- Thin-weight line = low confidence / high uncertainty

**What no visual should ever show:**
- A continuous solid pathway from international obligation to implemented capacity without attenuation indicators — this would imply the mechanism is established end-to-end.
- Any claim that the BPE-ICR produces "policy recommendations" — they produce "structural hypotheses."
- The ML R² = 0.044 omitted — it is a required contextual fact for any visual that cites ML results.

---

*End of VISUAL_SPECIFICATIONS.md.*
