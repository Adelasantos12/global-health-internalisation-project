# BPE-ICR SENSITIVITY REPORT
## Monte Carlo Edge-Weight Perturbation Analysis — N02 Legal_Anchoring Rank Stability

**Author:** Adela Beatriz Santos Domínguez, Global Health Centre, Geneva Graduate Institute  
**Executed:** 2026-05-14  
**Script:** `bpe_sensitivity.py` (Monte Carlo wrapper around BPE-ICR path enumeration)  
**Parameters:** ±50% uniform perturbation; 1,000 draws per edge; path length L=3  
**Status:** Fix 11 — executed. Results require downgrade of LPS claims.

---

## 1. Preliminary Finding: Node Classification Correction

Before reporting sensitivity results, a prior analytical issue must be documented.

The original analysis (MINIMUM_VIABLE_PUDDING.md, Section 7) identified **N16, N18, N19, N20, N21** as "exogenous context variables" with inflated LPS due to zero Control Reach (CR=0). This was correct but **incomplete**. Three additional nodes — **N01 (International_Obligation), N15 (Deliberation_Quality), N17 (Veto_Players)** — also have zero or near-zero CR at L=3 in the actual graph, because they have no incoming edges from other modelled nodes. Their LPS values (N01=1680, N15=1177, N17=575) are therefore also arithmetic artifacts of the CR=0 formula, not genuine leverage signals.

When the full non-exogenous set is correctly restricted to **nodes with both incoming and outgoing edges in the conversion chain**, the ranking at L=3 is:

| Rank | Node | Label | LPS | IR | CR | Note |
|------|------|-------|-----|----|----|------|
| 1 | N14 | Executive_Discretion | 2.778 | 1.392 | 0.500 | Ambivalent sign |
| 2 | N02 | Legal_Anchoring | 2.317 | 3.599 | 1.552 | **Highest IR** |
| 3 | N09 | Legislative_Oversight | 1.635 | 1.310 | 0.800 | |
| 4 | N03 | Treaty_Ratification | 1.535 | 1.500 | 0.976 | |
| 5 | N05 | Admin_Coordination | 0.752 | 2.234 | 2.970 | High IR, high CR |
| 6 | N04 | Focal_Point_Mandate | 0.639 | 1.365 | 2.136 | |
| 7 | N10 | Reporting_Capacity | 0.286 | 0.512 | 1.792 | |
| 8 | N11 | Regulatory_Quality | 0.267 | 1.620 | 6.073 | Very high CR |
| 9 | N06 | WHA_Engagement | 0.264 | 0.416 | 1.572 | |
| 10 | N13 | Impl_Durability | 0.217 | 0.800 | 3.680 | |
| 11 | N12 | ICI_Score | 0.122 | 0.800 | 6.542 | Outcome node |
| 12 | N08 | Normative_Change | 0.000 | 0.000 | 2.070 | No outgoing edges |

**Prior claim:** "N02 LPS = 2.42, highest non-exogenous LPS."  
**Corrected baseline finding:** N02 LPS = 2.317, **second highest** among conversion-chain nodes (after N14). N02's primary structural distinction is not LPS but **Impact Reach (IR = 3.599)**, which is the highest in the conversion chain — higher than N14 (1.392), N05 (2.234), and N11 (1.620).

The more defensible claim for N02 is therefore: **highest Impact Reach among nodes embedded in the conversion chain**, not highest LPS.

---

## 2. Monte Carlo Results: Per-Edge Perturbation

For each of the five highest-IR-contributing edges, 1,000 draws were taken from a ±50% uniform distribution around the baseline weight. All other edge weights were held at nominal values.

| Edge | Source → Target | Baseline w | N02 in top-3 | N02 mean rank | N02 mean LPS ± SD | Stability |
|------|----------------|-----------|-------------|--------------|-------------------|----------|
| E14 | Regulatory_Quality → ICI | 0.900 | 0% | 5.0 | 2.276 ± 0.125 | UNSTABLE |
| E03 | Treaty_Ratification → Legal_Anchoring | 0.400 | 0% | 5.0 | 2.364 ± 0.333 | UNSTABLE |
| E11 | Legal_Anchoring → Regulatory_Quality | 0.600 | 0% | 4.9 | 2.319 ± 0.297 | UNSTABLE |
| E10 | Impl_Durability → ICI | 0.800 | 0% | 5.0 | 2.317 ± 0.000 | UNSTABLE |
| E28 | Regulatory_Obsolescence → Legal_Anchoring | 0.700 | 0% | 4.9 | 2.371 ± 0.306 | UNSTABLE |

**N02 is in the top-3 in 0% of draws across all five single-edge perturbation experiments.** N14 (Executive_Discretion) consistently occupies ranks 1–3 due to lower CR, while N02 stays around rank 4–5.

---

## 3. Joint Perturbation: All Five Edges Simultaneously

| Statistic | Value |
|-----------|-------|
| N02 in top-3 | **0%** |
| N02 in top-5 | **79%** |
| N02 mean rank | 5.0 |
| N02 LPS: mean ± SD | 2.376 ± 0.603 |
| N02 rank distribution | {4: 222, 5: 564, 6: 177, 7: 37} |

Under joint perturbation of all five edges, **N02 never reaches the top-3** in any of the 1,000 draws. It consistently occupies ranks 4–7, with rank 5 being the modal outcome (56% of draws). N02 falls to rank 6 or lower in 21% of joint draws.

**Displacement pattern**: When N02 falls from rank 5, it is displaced by N09 (Legislative_Oversight) or N03 (Treaty_Ratification) as the latter's LPS fluctuates with E03 perturbation.

---

## 4. IR Stability: N02 Maintains High IR Under Perturbation

While LPS is unstable, N02's **Impact Reach (IR)** shows a different pattern. Under perturbation of E11 (the key outgoing edge from N02), N02 IR drops significantly; under perturbation of E03 (the key incoming edge to N02), N02 IR remains stable.

| Perturbation | N02 IR range (approx.) | Stability |
|-------------|----------------------|----------|
| E11 ±50% | 2.5 – 4.7 | Moderate (directly controls N02 outflows) |
| E03 ±50% | 3.3 – 3.9 | Stable (E03 is incoming, doesn't change IR directly) |
| E28 ±50% | 3.3 – 3.9 | Stable |
| E14 ±50% | 3.6 (unchanged) | Stable (E14 is not an N02 edge) |
| E10 ±50% | 3.6 (unchanged) | Stable (E10 is not an N02 edge) |

This is important: **N02's Impact Reach (3.599) is more stable than its LPS rank**. The LPS instability arises from the denominator (CR) being sensitive to how upstream paths are weighted. The IR reflects N02's actual outgoing structural footprint, which is less sensitive to how the path-dependence loop (E09/E10) is weighted.

---

## 5. Sensitivity Verdict and Required Language Changes

### Verdict

**DOWNGRADE REQUIRED.** The LPS-based claim "N02 is the highest-LPS non-exogenous node and the key leverage candidate" does not survive ±50% perturbation. N02 never ranks top-3 under any single-edge or joint perturbation tested.

The defensible structural claim shifts from LPS to IR: **N02 has the highest Impact Reach among conversion-chain nodes (IR = 3.599), meaning that changes in its quality propagate broadly to downstream nodes.** This is a structural reachability claim, not a leverage point claim in the Meadows sense.

### Required language changes

| Old claim | Corrected claim |
|-----------|----------------|
| "N02 LPS = 2.42, highest non-exogenous LPS" | "N02 IR = 3.599, highest Impact Reach among conversion-chain nodes" |
| "N02 is the key leverage candidate" | "N02 is the highest-reach conversion node; its LPS rank (4–6 under sensitivity) is unstable" |
| "Three methods independently converge on N02 as leverage point" | See TRIANGULATION_REWRITE.md |
| "Executive_Discretion LPS = 3.18, genuine leverage" | "N14 has the highest LPS (2.78) at L=3 among conversion-chain nodes, but its sign is ambivalent; it is a structural reach candidate, not a confirmed leverage point" |

### What is NOT downgraded

The structural interpretation of N02 as the **conversion chain node with the broadest downstream reach** remains sound:
- IR = 3.599 is consistently the highest among nodes with both incoming and outgoing edges
- This reflects the graph structure: N02 has outgoing paths to N04, N05, N07 (via indirect), N10, N11, and through these to N12 and N13
- The substantive interpretation — that legal anchoring quality propagates broadly to downstream institutional capacity — is supported by the IR finding, independent of LPS

The finding that **N11 (Regulatory_Quality) has the highest CR (6.073)** also survives — it is heavily controlled by upstream inputs, consistent with the ML finding that rq_est is an aggregate measure.

---

## 6. Technical Notes

**L=3 vs L=4**: The original MINIMUM_VIABLE_PUDDING.md used L=4 for the full-graph analysis. This sensitivity analysis uses L=3 (primary analysis depth per BPE_ICR_METHOD_NOTE.md). The difference explains the slight LPS discrepancy (N02 was 2.42 at L=4 vs 2.317 at L=3). Key qualitative finding is the same at both depths: N02 is second (after N14) among conversion-chain nodes by LPS, and first by IR.

**Seed**: random.seed(42) used for all Monte Carlo draws.

**Computation**: Pure Python, stdlib only. 6,000 total draws (5 edges × 1,000) plus 1,000 joint draws = 7,000 BPE-ICR runs. Runtime: ~45 seconds on Linux sandbox.

---

*End of BPE_ICR_SENSITIVITY_REPORT.md.*
