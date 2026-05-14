# THEORY BACKBONE
## International Health Obligations and Domestic Legal-Institutional Conversion

**Author:** Adela Beatriz Santos Domínguez, Global Health Centre, Geneva Graduate Institute
**Compiled:** 2026-05-14
**Status:** Working document — part of integrated research package

> **Core claim:** International health obligations do not implement themselves. They must be converted
> through domestic legal-institutional architectures. This conversion occurs inside complex adaptive
> systems where legal anchoring, legislative oversight, administrative coordination and feedback
> routines shape whether global commitments become durable domestic capacity.
>
> All theoretical arguments below are expressed with cautious language. The literature cited
> provides plausible explanatory pathways; no single citation is claimed to establish the causal
> mechanism operating in this project's empirical context.

---

## 1. Why Theory?

The empirical work documents variation in the ICI across 18 Latin American countries over 14 years. It finds that regulatory quality and temporal trend dominate, that polarisation and leader-centred legitimation are associated with lower capacity, and that configurational profiles (constrained polarised, high-capacity structured, moderate-capacity developing) describe meaningful groupings. These findings are descriptive. Without theoretical scaffolding, they float free of interpretive anchoring — they cannot be connected to mechanisms, to prior research, or to policy implication.

This document provides that scaffolding across four bodies of literature: (a) complex adaptive systems / systems dynamics; (b) global governance and regime complexity; (c) global health law and governance; (d) compliance and legal internalisation; (e) domestic institutions and legislatures.

---

## 2. Layer 1 — Complex Adaptive Systems and Systems Dynamics

The starting ontology for this project is that states are not unitary actors that implement international rules mechanically. They are complex adaptive systems (CAS): internally differentiated, with multiple interacting agents (ministries, legislatures, courts, civil society), feedback loops between levels, non-linear responses to inputs, and emergent properties that cannot be predicted from the properties of individual components.

**Holland (1992, 1995)** established that CAS are characterised by the accumulation of building blocks — existing structural arrangements that constrain and enable adaptation. A domestic legal system's ability to internalise an international obligation depends on whether it already possesses building blocks (existing legal frameworks, focal-point agencies, budget lines, reporting routines) that can be repurposed. Countries that lack these blocks face higher conversion costs. This maps directly onto the ICI's construction: D1_legal (legal framework capacity), D2 (treaty ratification), D4 (WHA engagement), and D5 (normative change) each represent a class of building blocks.

**Gell-Mann (1994)** and **Arthur (1994, 1999)** emphasise path dependence and increasing returns in complex systems. Once a country develops legal-institutional capacity for health governance, this capacity attracts further investment, strengthens feedback routines, and makes future adaptation cheaper. The dominance of `year_trend` in the ICI model's feature importance is consistent with this: the strongest predictor of a country's ICI in a given year is its trajectory over time — path-dependent accumulation. Conversely, countries that fall into low-capacity equilibria face lock-in: the absence of regulatory infrastructure, focal points, and accountability creates increasing returns to under-investment.

**Mitchell (2009)** and **Meadows (2008)** stress that in complex systems, leverage points — places in the structure where small interventions can produce large changes — are typically not where practitioners expect to find them. Stocks (accumulated capacity) and feedback loops are more powerful than flows (individual policy decisions). The BPE-ICR prototype in this project's Step 7 is explicitly designed to identify candidate leverage points in the domestic institutional graph by tracing propagation pathways. This theoretical claim grounds that exercise: if internalisation is a CAS, then mapping the graph structure is the appropriate first step toward identifying where capacity-building investment may have disproportionate returns.

**Sterman (2000)** offers a caution that is directly applicable: complex system models are prone to policy resistance. An intervention aimed at one variable may trigger compensatory changes elsewhere. If a government strengthens D1_legal (legal framework) without also strengthening D4 (WHA engagement) and D5 (normative follow-through), the legal anchor may remain nominal. The ICI's composite structure already reflects this intuition — no single dimension is sufficient.

**Axelrod and Cohen (1999)** connect CAS thinking to institutional design: harnessing complexity requires building systems that can learn, adapt, and maintain diversity of strategies. Domestic health governance systems that lack deliberative capacity, legislative oversight, and feedback routines are less able to adapt to new international requirements. The `v2dlcountr` (national deliberation) variable appearing in the model's feature importance set is consistent with this claim.

---

## 3. Layer 2 — Global Governance and Regime Complexity

The external layer of the system — the international architecture that generates obligations — is not a single hierarchical authority. It is a complex of overlapping regimes, informal norms, and multi-level governance structures.

**Rosenau (1992)** introduced the concept of governance without government: international health governance operates through a web of authoritative structures that extend beyond the state but do not constitute a supranational authority capable of enforcement. The International Health Regulations (IHR 2005) and the Framework Convention on Tobacco Control (FCTC) are precisely this type of architecture — they create legal obligations and monitoring structures, but enforcement depends entirely on domestic uptake.

**Keohane and Nye (2001)** proposed complex interdependence as the condition under which international regimes become consequential: when states are deeply embedded in multi-channel networks, the costs of defection from regime obligations increase. Latin American states are embedded in the Pan-American Health Organization (PAHO), the WHO, regional integration frameworks (MERCOSUR, CAN, SICA), and global treaty architectures. This embedding creates reputational and relational incentives for compliance — but only if domestic institutions are capable of translating those incentives into legal and administrative action.

**Zürn (2018)** argues that the growing authority of international institutions has produced a counter-movement of politicisation and backlash. Domestic political entrepreneurs — including populist governments — may frame international health obligations as threats to sovereignty. The presence of `v2exl_legitlead` (leader-centred legitimation) and `populism_score` in the ICI model's feature importance set is consistent with this observation: governments that ground their legitimacy in personalist authority rather than institutional procedure may be less willing to delegate to the technocratic and multi-actor structures that effective IHR implementation requires.

**Abbott and Snidal (2000, 2009)** developed the concept of "hard" vs. "soft" law and argued that states choose the legalisation level of their international commitments strategically. Countries may ratify treaties (high D2 scores) while maintaining weak domestic legal frameworks (low D1 scores) — achieving international credibility without incurring the costs of genuine internalisation. The ICI's design reflects this risk: D2 (ratification) is explicitly separated from D1 (legal framework implementation), and the two dimensions are not always correlated across the sample.

**Keohane and Victor (2011)** argue that the regime complex for climate change — and by extension global health — is characterised by fragmentation, with multiple overlapping institutions producing inconsistent incentives. Domestic governments that face fragmented international demands may have difficulty prioritising which obligation to internalise. Administrative coordination capacity (a theorised mediating variable in the propagation model in Step 6) is the domestic institutional counterpart to regime fragmentation: only governments with inter-ministerial coordination mechanisms can synthesise competing international signals into coherent domestic action.

**Barnett and Finnemore (2004)** show that international organisations have their own bureaucratic logics, expand their mandates, and exercise power through knowledge production and norm setting. The WHO's IHR monitoring framework, e-SPAR scoring, and WHA structures are not neutral reporting systems — they are norm-setting mechanisms that shape how states understand and report on their own capacity. This has implications for the ICI: D1_legal (e-SPAR) and D4_wha are measures of engagement with these normative structures, not independent measures of underlying capacity. A country can improve its D1 score by improving its IHR reporting practices without making substantive legal changes.

---

## 4. Layer 3 — Global Health Law and Governance

**Gostin (2014; Gostin and Katz, 2016)** provide the most systematic treatment of global health law as a legal discipline. The IHR 2005 creates binding obligations on states parties, but the legal architecture is weak: WHO cannot compel compliance, reporting is self-assessed, and the dispute settlement mechanism is rarely invoked. Gostin argues that the gap between formal obligation and substantive implementation is the central problem of global health governance. This project's ICI is specifically designed to measure the domestic side of that gap.

**Fidler (2004, 2005)** documented the transition from the old IHR (focused on trade and travel restrictions) to the post-SARS IHR 2005 (focused on core capacity). His analysis of "microbiopolitics" points to how international health law increasingly penetrates domestic legal systems, requiring new institutional arrangements at the national level. The D1_legal dimension of the ICI operationalises the Fidler/Gostin claim: legal capacity is not simply ratification but the presence of enforceable domestic frameworks.

**Moon et al. (2015)** and **Hoffman et al. (2015)** published the post-Ebola critique of global health governance: despite the IHR 2005 having been in force for nearly a decade, the international community was unable to mount a timely coordinated response because most states lacked the core capacities the IHR required. Their analysis specifically fingered the absence of focal-point agencies, weak administrative coordination, and missing reporting routines as the proximate mechanisms of failure. These are precisely the institutional variables that the propagation model (Step 6) attempts to formalise.

**Hanrieder (2015)** examines the WHO's institutional transformation and argues that member-state politics and donor pressures have reshaped WHO's mandate in ways that may weaken the universality of global health governance. For Latin America, this matters through its effect on PAHO: the regional organisation that mediates between global health obligations and domestic implementation. A country's engagement with PAHO structures is partly captured by D4_wha (WHA participation) and partly by the broader governance environment.

**Frenk and Moon (2013)** argue for a "framework convention" approach to global health architecture — recognising that the problem of implementation cannot be solved at the international level alone. Their argument explicitly places the burden of internalisation on domestic institutional architecture. This is the theoretical grounding for the project's core claim: the international framework sets the obligation; the domestic architecture determines whether it becomes durable capacity.

---

## 5. Layer 4 — Compliance and Legal Internalisation

**Koh (1997, 1998)** developed transnational legal process theory: the mechanism through which international norms become domestically binding is not interstate bargaining alone but a repeated process of interaction, interpretation, and internalisation. Norms first enter domestic systems through interaction (diplomatic engagement, treaty ratification, WHA participation — all captured in D2 and D4). They are then interpreted through domestic legal discourse (captured in D1_legal — whether the norm receives a legal vehicle). They finally become internalised when they are incorporated into routine institutional practice (captured in D5 and by administrative coordination in the propagation model). This three-step sequence maps directly onto the ICI's dimensional structure.

**Simmons (2009)** provides the most rigorous empirical treatment of treaty compliance. Her central finding — that treaties are more likely to be implemented when domestic political systems provide traction points for mobilisation — is directly relevant. Legislative oversight (the ability of parliament to hold the executive accountable for international commitments) and judicial independence (providing an enforcement venue for treaty rights) are the domestic traction points she identifies. This project's empirical finding that `v2exrescon` (executive constraints) and `v2lgoppart` (legislative opposition participation) appear in the model's feature importance set is consistent with Simmons's framework.

**Dai (2005)** extends this argument to IHR-like contexts: international monitoring systems (like e-SPAR) create domestic mobilisation opportunities, but only if civil society and legislative actors can access and use the information. Countries with stronger deliberative infrastructure (`v2dlcountr`) are better positioned to translate monitoring scores into accountability pressure. This provides a causal mechanism connecting D4 (WHA engagement/reporting) to D1 (legal framework strengthening) — not directly, but through the deliberative loop that monitoring information feeds.

**Chayes and Chayes (1995)** proposed the managerial theory of compliance: most non-compliance is not wilful defection but a consequence of capacity limitations — inability, not unwillingness. States fail to implement international obligations because they lack the administrative, legal, and financial infrastructure to do so, not because they have calculated that defection benefits exceed compliance costs. This is the most direct theoretical foundation for the ICI: the index measures the capacity preconditions for compliance, not the political will for compliance. The ICI measures structural capacity; the political will to activate that capacity is a separate question that the configurational analysis (strategic configurations) begins to address.

**Abbott et al. (2000)** on delegation and legalisation: the degree to which a state delegates authority to independent domestic institutions (independent ministries, courts, focal-point agencies) predicts whether international obligations receive durable domestic purchase. Countries where health governance is concentrated in a single personalised authority have less institutional redundancy and lower capacity for adaptive compliance. The cluster analysis finding that the "constrained polarised" group has higher leader-centred legitimation scores and lower regulatory quality is consistent with Abbott et al.'s delegation argument.

---

## 6. Layer 5 — Domestic Institutions and Legislatures

**O'Donnell (1994, 1996)** introduced the concept of delegative democracy: formal democratic procedures coexist with a governing style in which the executive governs by decree and regards legislative oversight as an obstacle rather than a check. In delegative democracies, international obligations may be adopted through executive instrument without developing the legislative, administrative, or judicial infrastructure needed for durable implementation. The ICI's D5_norm_change (normative change) and the external predictors `v2exrescon` (executive constraints) and `gov_unified` (unified government) together triangulate this dimension.

**Tsebelis (2002)** developed the veto players framework: the more actors whose agreement is required to change the institutional status quo, the more stable (and harder to change) are existing institutions. This has a two-sided implication for internalisation: high veto players can make it difficult to pass the legislation needed to implement international obligations (negative effect on D1_legal), but they can also make it harder for executive actors to weaken existing health governance frameworks by decree (protective effect on institutional durability). The feature `n_veto_players` appears in the model with low importance — a finding that calls for theoretical explanation rather than dismissal.

**Martin (2000)** and **Saiegh (2011)** document the conditions under which legislatures in presidential systems exercise genuine oversight over executive conduct of international relations. When legislatures are passive or fragmented, international commitments may be ratified without legislative debate, undermining the domestic internalisation chain. Strong legislative involvement strengthens the D2–D1 linkage (ratification → legal framework) and the D4–D5 linkage (WHA engagement → normative follow-through).

**Morgenstern and Nacif (2002)** and **García Montero (2007)** provide Latin American-specific analysis of legislative behavior. Latin American legislatures vary substantially in their capacity to oversee executive health policy — from relatively strong oversight structures in CHL, URY, and CRI to highly executive-dominated contexts in NIC, VEN, and BOL. This regional variation maps onto the ICI's configurational findings: the "constrained polarised" group (BOL, NIC, VEN, HND, PRY, CUB) corresponds closely to contexts where legislative oversight of executive health governance is weak.

**Cheibub, Elkins, and Ginsburg (2011)** on constitutional design: the specific institutional provisions of constitutions — whether health is constitutionalised as a right, whether emergency powers are regulated, whether legislative health committees have formal authority — shape the legal landscape within which IHR implementation occurs. Countries with stronger constitutional health rights frameworks may find it easier to anchor international obligations in domestic law. D1_legal's focus on IHR Capacity 1 (legal framework) is partially capturing this constitutional-institutional dimension.

---

## 7. Synthesis — The Conversion Mechanism

Drawing on all five layers, the core theoretical claim can be decomposed into a conversion chain with five stages:

**Stage 1 — Signal arrival:** An international health obligation enters the domestic system. The obligation may come through treaty ratification (IHR 2005, FCTC), through WHO/PAHO normative processes (WHA resolutions, e-SPAR assessments), or through crisis-driven normative adaptation (COVID-19 pandemic response frameworks). *Measured by: D2, D4.*

**Stage 2 — Legal anchoring:** The obligation receives a domestic legal vehicle — whether a specific law, decree, or constitutional provision that gives the obligation formal binding force within the domestic legal order. Without legal anchoring, the obligation may be politically acknowledged but administratively inert. *Measured by: D1_legal.*

**Stage 3 — Administrative coordination:** A focal-point agency (typically the Ministry of Health, with multi-sectoral coordination mechanisms) takes operational responsibility for implementing the obligation. Coordination capacity determines whether the legal anchor translates into budgetary allocation, inter-ministerial protocols, and operational plans. *Not directly measured in current ICI; theorised as a mediating variable in the propagation model.*

**Stage 4 — Legislative oversight and feedback:** Parliamentary committees, auditing bodies, and civil society actors monitor implementation progress and trigger corrections when compliance diverges from obligation. Reporting routines (WHA reporting, e-SPAR submission) are the primary feedback mechanism at the international level; domestic accountability mechanisms are the internal feedback. *Measured partially by D4; theorised as a feedback loop in the propagation model.*

**Stage 5 — Implementation durability:** Over time, the routine practice of IHR implementation becomes embedded in organisational culture, budget allocation, personnel training, and inter-agency protocols. This is what distinguishes nominal internalisation (legal text exists) from durable internalisation (legal obligation shapes actual administrative behavior). *Measured by temporal trend in ICI; theorised as the outcome of successful feedback loops.*

**The break points:** At each stage, internalisation can stall. A state may ratify the IHR without anchoring it in domestic law (Stage 1→2 failure). A state may have a legal framework without a functional focal-point agency (Stage 2→3 failure). A state may have a focal-point agency without parliamentary oversight or civil society monitoring (Stage 3→4 failure). And a state may comply during a particular political period without developing the institutional routines that survive government transitions (Stage 4→5 failure). The propagation model in Step 6 formalises these break points as potential failure nodes in the directed graph.

---

## 8. Connecting Theory to Empirical Findings

| Theoretical claim | Empirical signal | Source |
|-------------------|------------------|--------|
| Path dependence drives institutional accumulation | year_trend ranks #2 in feature importance (0.348) | Arthur (1994); Sterman (2000) |
| State regulatory capacity is the proximate structural associate of internalisation | rq_est ranks #1 in feature importance (0.565) | Chayes & Chayes (1995); Gostin (2014) |
| Personalist/populist authority is associated with weaker internalisation | v2exl_legitlead #4, popul_x_lr #6 in importance | Zürn (2018); Tsebelis (2002); O'Donnell (1994) |
| Deliberative capacity mediates monitoring → accountability linkage | v2dlcountr #5 in importance | Dai (2005); Axelrod & Cohen (1999) |
| Configurational profiles capture institutional coherence | Three configurations: constrained polarised, high-capacity structured, moderate | Abbott et al. (2000); Cheibub et al. (2011) |
| Legal anchoring is distinct from ratification | D1 and D2 are correlated but diverge (e.g., BRA D2=65, NIC D2=100) | Koh (1997); Fidler (2004) |

---

## 9. What the Theory Does Not Claim

- **No causal identification.** The theoretical framework describes plausible mechanisms; it does not identify causal effects. The RF model establishes associative patterns, not causal ones.
- **No single-factor explanation.** Regulatory quality is the strongest empirical signal, but the theory requires all five conversion stages to be operative for durable internalisation.
- **No determinism.** CAS theory explicitly rules out deterministic prediction. Countries in the "constrained polarised" configuration are at risk of weaker internalisation — they are not condemned to it.
- **No prescription.** The theory identifies where the architecture may be fragile; it does not prescribe specific policy interventions without detailed country-level analysis.

---

*End of THEORY_BACKBONE.md. Proceed to STEP 4 (STORYTELLING_METAPHOR.md).*
