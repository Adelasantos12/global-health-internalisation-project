# BPE-ICR METHOD NOTE
## Bounded Pathway Enumeration with Impact and Control Reach
### Exploratory Systems-Structure Analysis — Domestic Health Obligation Internalisation

**Author:** Adela Beatriz Santos Domínguez, Global Health Centre, Geneva Graduate Institute
**Compiled:** 2026-05-14
**Status:** Prototype — exploratory only

---

## 1. What This Is (and Is Not)

**This is:** An exploratory systems-structure analysis that traces propagation pathways through a theorised graph of institutional nodes. It uses simple weighted-graph arithmetic to identify which pathways carry the most potential influence, which nodes have the broadest reach, which chains are most fragile, and which nodes might be candidate leverage points for capacity-building.

**This is not:** A causal model. A prediction model. A policy recommendation. A simulation of real institutional dynamics. The edge weights are researcher-assigned hypotheses, not empirically estimated parameters. Results should be treated as structural diagnostics that motivate further research, not as findings.

**The appropriate claim:** "The graph structure suggests that [X] is a candidate leverage point, assuming the edge weights reflect approximately the relative importance of each institutional link. This is a hypothesis that should be tested empirically."

---

## 2. Why BPE-ICR?

**Bounded Pathway Enumeration (BPE)** traces all directed paths between pairs of nodes up to a specified length. Limiting path length (L=2, 3, 4) prevents the combinatorial explosion of long paths while still capturing the multi-hop propagation that characterises institutional cascade effects.

**Impact Reach (IR)** of a node = the total weighted influence that node can exert on downstream nodes across all bounded pathways. A high-IR node is a potential amplifier: changes in it propagate widely.

**Control Reach (CR)** of a node = the total weighted influence that upstream nodes exert on it across all bounded pathways. A high-CR node is sensitive to changes elsewhere in the system: improving it depends on many preconditions being in place.

**Leverage Point Score (LPS)** = IR / (CR + epsilon). Nodes with high IR relative to CR are candidate leverage points: they amplify widely but are not themselves heavily controlled by other nodes. These are where targeted interventions might have disproportionate downstream effects.

**Fragile Chain Score (FCS)** = the minimum edge weight along a pathway. A chain where one link has very low weight (representing high uncertainty or weak connection) is fragile: its end-to-end effect is constrained by the weakest link.

---

## 3. Graph Specification

**Nodes:** 21 nodes (N01–N21), as defined in `nodes.csv`.

**Edges:** 31 directed edges (E01–E31), as defined in `edges.csv`.

**Edge weights:** Each edge has an `intensity_numeric` value in `edges.csv`, ranging from −0.7 to 0.9. For pathway calculations:
- Positive edges use the absolute value of intensity
- Negative edges (sign = "negative") invert the cumulative product logic — a negative edge represents attenuation or opposition, not amplification
- Ambivalent edges (sign = "ambivalent") are treated as having intensity = 0.5 * magnitude (conservative handling of uncertainty)

**For pathway scoring, all weights are treated as absolute values** (ignoring sign). The sign is preserved in the edges table and in the evidence register for interpretive purposes. The pathway score is an upper-bound estimate of transmission magnitude, not a signed causal claim.

---

## 4. Formulas

All formulas are transparent and every weight is user-editable in `edges.csv`.

### 4.1 Path score

For a directed path P = (n₁ → n₂ → ... → nₖ), the path score is:

```
PathScore(P) = Π |w(nᵢ → nᵢ₊₁)| for i = 1 to k-1
```

Where `w(nᵢ → nᵢ₊₁)` is the `intensity_numeric` of the edge.

For a path of length k edges, PathScore is the product of k edge weights.

### 4.2 Impact Reach (IR)

For a source node S, Impact Reach at length L is:

```
IR(S, L) = Σ PathScore(P) for all paths P of length ≤ L starting at S
```

### 4.3 Control Reach (CR)

For a target node T, Control Reach at length L is:

```
CR(T, L) = Σ PathScore(P) for all paths P of length ≤ L ending at T
```

### 4.4 Leverage Point Score (LPS)

```
LPS(N, L) = IR(N, L) / (CR(N, L) + 0.001)
```

The epsilon (0.001) prevents division by zero for nodes with no incoming paths.

### 4.5 Feedback-embedded pathway

A feedback-embedded pathway is any path that passes through at least one pair of nodes (A, B) where both A → B and B → A exist (directly or via loop edges). These paths are flagged in the output because they represent circular causation — the path's eventual effect feeds back into its own cause.

### 4.6 Fragile Chain Score (FCS)

For a path P = (n₁ → n₂ → ... → nₖ):

```
FCS(P) = min(|w(nᵢ → nᵢ₊₁)|) for i = 1 to k-1
```

A path is classified as fragile if FCS < 0.3. This threshold is user-editable.

---

## 5. Output Tables

The script produces the following output tables (before any visualisations):

1. **`pathway_scores.csv`** — All enumerated paths at L=2, 3, 4 with path score, fragile flag, and feedback flag
2. **`node_ir_cr_lps.csv`** — Node-level Impact Reach, Control Reach, and LPS at each path length
3. **`top_leverage_points.csv`** — Top nodes ranked by LPS at L=3 (primary analysis depth)
4. **`feedback_pathways.csv`** — Paths that pass through feedback loops (FL-1 through FL-5)
5. **`fragile_chains.csv`** — Paths where FCS < 0.3 (weakest-link-constrained)

---

## 6. Assumptions and Limitations

1. **Edge weights are researcher hypotheses.** They reflect a synthesis of empirical feature importance, NormTrace gap severity, and theoretical literature. They have not been estimated from data. All results are sensitive to weight changes; sensitivity testing is strongly recommended.

2. **All negative edges are treated as absolute values for pathway scores.** This means the pathway score represents potential influence magnitude, not directionality. Negative pathways (where influence is suppressive) are flagged separately and should be interpreted accordingly.

3. **Ambivalent edges receive conservative treatment** (0.5 × magnitude). This understates potential influence through these edges.

4. **The graph does not include time delays.** In reality, different edges have different temporal dynamics (ratification to legal anchoring may take years; regulatory quality changes are slow; executive discretion can be very fast). The static graph cannot capture these lags.

5. **Feedback loops are flagged but not dynamically simulated.** True feedback dynamics (whether a loop is amplifying or damping over time) require differential equation modelling, not path enumeration. The BPE-ICR prototype identifies the existence of feedback-embedded pathways; it does not simulate the dynamics.

6. **N01 (International_Obligation) is treated as the input node** in all pathway analyses. Paths start at N01 unless specified otherwise.

7. **Nodes N20 (Federal_State_Gap) and N21 (Regulatory_Obsolescence) have limited proxy data.** Their edges are included in the graph but have high uncertainty; results involving these nodes should be interpreted with extra caution.

8. **This prototype is built on a 21-node graph.** Expanding the graph to include additional nodes or edges will change all scores. Version control should be maintained if the graph is updated.

---

## 7. How to Edit Weights

All edge weights are in `edges.csv`, column `intensity_numeric`. To change a weight:

1. Open `edges.csv`
2. Find the row by `edge_id` or `source`/`target` combination
3. Change `intensity_numeric` to a value between −1.0 and 1.0
4. Re-run `bpe_icr_analysis.py`
5. Compare outputs before/after in `pathway_scores.csv` and `node_ir_cr_lps.csv`

Recommended sensitivity checks:
- Halve the weight of E14 (Regulatory_Quality → ICI) — the dominant empirical link
- Set E22 (Executive_Discretion → Coordination) to −0.7 — a stronger executive bypass scenario
- Set E28 (Regulatory_Obsolescence → Legal_Anchoring) to −0.9 — a worse obsolescence scenario

---

## 8. Citation and Replication

This prototype should be cited as a methodological appendix to the research project:

> Santos Domínguez, A.B. (2026). *BPE-ICR Prototype: Bounded Pathway Enumeration for
> Institutional Capacity Reach Analysis.* Global Health Centre, Geneva Graduate Institute.
> Working document — part of the Domestic Legal Internalisation of Global Health Obligations
> research package. Version 0.1, 2026-05-14.

The graph specification (`nodes.csv`, `edges.csv`, `evidence_register.csv`) and the script (`bpe_icr_analysis.py`) are the replication materials. All weights and assumptions are documented in `evidence_register.csv`.

---

*End of BPE_ICR_METHOD_NOTE.md.*
