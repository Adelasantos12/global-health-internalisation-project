# MEXICO LEGAL ILLUSTRATION
## IHR Domestic Internalisation Architecture — A Legal-Institutional Case

**Source:** NormTrace-IHR Mexico Pilot (`normtrace-ihr-mx/`)
**Corpus:** 18 federal-level Mexican legal instruments, analysed against IHR 2005 (45 obligations) and IHR 2024 amendments
**Empirical anchor:** ICI 2024 (MEX) = 66.2; LOOCV-MAE = 3.3 (best fit in 18-country sample)
**Status:** Preliminary — all NormTrace outputs are AI-assisted and require expert legal validation
**Author:** Adela Beatriz Santos Domínguez, Global Health Centre, Geneva Graduate Institute
**Compiled:** 2026-05-14

> **Scope note:** Mexico is used here as a legal-institutional grounding case, not as a site of index
> recalculation. The purpose of this illustration is to show what the structural variables in the ICI
> (legal anchoring, focal point, coordination, oversight, reporting) look like in concrete domestic legal
> terms. No definitive compliance assessment is made. All NormTrace findings are preliminary.

---

## 1. Why Mexico?

Mexico occupies a theoretically instructive position in the ICI dataset. It sits in the "Moderate-capacity developing" strategic configuration (alongside ARG, BRA, COL, ECU, GTM, PER, SLV), with ICI 2024 = 66.2. Its LOOCV-MAE of 3.3 is the best in the 18-country sample — meaning the model predicts Mexico's ICI trajectory more accurately than any other country — suggesting a degree of institutional consistency over time. At the same time, Mexico presents structural tensions that are theoretically significant:

- D2 (ratification) = 100 — full treaty engagement
- D1_legal (legal framework) = 60 — below the "strong" threshold despite full ratification
- D5_norm_change = 58 — below the sample mean

The gap between D2 and D1 is the Koh / Chayes & Chayes problem in concrete form: a country can be fully engaged internationally (ratification, WHA participation, diplomatic commitments) while retaining a domestic legal infrastructure that is only partially adequate to operationalise those commitments. Mexico is a case where this gap is visible and analytically tractable.

Mexico's federal structure, large bureaucratic system, and active IHR engagement also make it a representative "medium-capacity" case for the broader theoretical argument.

---

## 2. Legal Anchoring

**Overall anchoring profile (NormTrace IHR 2005 mapping):**

| Metric | Value |
|--------|-------|
| IHR 2005 obligations assessed | 45 |
| Average anchoring level | 1.76 / 5 |
| Obligations at level 0–1 (no or indirect anchoring) | 14 (31%) |
| Obligations at level 2 (partial/administrative anchoring) | 26 (58%) |
| Obligations at level 3–5 (strong anchoring) | 5 (11%) |
| Obligations with no domestic match identified | 2 |
| Dominant gap types | procedural gap (34%), regulatory gap (30%), partial regulatory gap (12%), rights safeguard gap (12%) |

**What this means:** The modal anchoring level in Mexico is 2 — meaning most IHR obligations have a relevant statutory or regulatory provision in the corpus, but that provision does not fully operationalise the obligation. Procedures are absent or implicit; time-bound requirements are not codified; rights safeguards are constitutionally framed but not health-sector implementing. This is the "nominal internalisation" pattern: legal text exists, operational conversion is incomplete.

**Principal legal instruments carrying IHR anchoring (top 5 by network degree):**

| Instrument | Degree | Notes |
|-----------|--------|-------|
| Ley General de Salud (LGS) | 23 | Primary statutory basis for health governance; 2026-01-15 reform |
| Constitución Política de los Estados Unidos Mexicanos (CPEUM) | 22 | Constitutional anchoring; 2026-04-23 reform |
| Reglamento LGS en Materia de Sanidad Internacional (1985) | 20 | Principal regulatory anchor for IHR obligations; **never updated for IHR 2005** |
| Reglamento Interior de la Secretaría de Salud (2025) | 14 | Institutional mandates; NFP designation |
| Reglamento LGS en Materia de Investigación para la Salud | 10 | Research and laboratory; partial indirect anchoring |

**Critical currency risk:** The Reglamento LGS en Materia de Sanidad Internacional (1985) is the single most important regulatory anchor for IHR obligations (25/78 mapping rows) and it has never been formally updated for IHR 2005 alignment. This means that Mexico's primary operational legal vehicle for international sanitary law is more than 40 years old and predates the IHR by over two decades. This is the most significant structural legal vulnerability in the corpus.

**Areas of relatively stronger anchoring:**
- NFP/RSI designation (Art. 35 frac. XIX Reglamento Interior SS 2025 → DGE): anchoring level 3
- Notification obligation (LGS Art. 136 + Reglamento Sanidad Internacional Art. 14): level 3
- Points-of-entry designation (Reglamento Sanidad Internacional Art. 10 + LGS Art. 352): level 3
- Personal data protection in emergencies (LGPDPPSO Art. 16 + CPEUM Art. 16): level 3

**Full gaps (anchoring level 0 — no provision identified):**
- IHR Art. 5(2): obligation for Mexico to formally self-assess and report IHR core capacities to WHO
- IHR Art. 40: prohibition on charging travellers for health measures

---

## 3. Focal Point Mandate

Mexico has a **legally designated IHR National Focal Point (NFP)**:

- **Designated actor:** Dirección General de Epidemiología (DGE), Subsecretaría de Prevención y Promoción de la Salud, Secretaría de Salud (SS)
- **Legal basis:** Reglamento Interior SS 2025, Art. 35 frac. XIX — explicitly names DGE as the "Punto de Contacto de RSI" (IHR Contact Point)
- **Reinforced by:** NOM-017-SSA2-2012, numerales 6.6.1–6.6.2 (SINAVE governance and DGE operational authority)

**The DGE also operates SINAVE** (Sistema Nacional de Vigilancia Epidemiológica), providing the institutional link between the IHR focal point function and the national epidemiological surveillance infrastructure.

**What the corpus does not show:**
- Documented operational procedures for 24-hour DGE availability (the IHR requires NFP to be accessible 24/7)
- Codified internal authorization chains for WHO notifications
- Backup coverage procedures for the NFP function
- Procedures for WHO-format reporting and communication

**IHR 2024 complication:** The 2024 amendments introduce a new "National IHR Authority" concept (IHR24-CHG-001, 006–009) — a broader multi-sector coordination body distinct from the NFP. It is not yet clear whether Mexico's DGE-as-NFP architecture can be adapted to fulfil the National IHR Authority function, or whether a new institutional mechanism is required. This is an unresolved legal-institutional question.

---

## 4. Administrative Coordination

Mexico's IHR governance involves a **multi-actor federal system** with institutional fragmentation as both a structural feature and a coordination challenge.

**Primary coordination actors identified in the NormTrace mapping:**

| Actor | Primary IHR function |
|-------|---------------------|
| Secretaría de Salud (SS) | Overall IHR implementation framework; highest network degree (59) |
| Dirección General de Epidemiología (DGE) | NFP; SINAVE operations; surveillance |
| Consejo de Salubridad General (CSG) | Constitutional sanitary emergency authority |
| COFEPRIS | Sanitary control at PoE (non-persons); regulatory authority |
| CENAPRECE | Emergency response; disease prevention programs |
| DGRI (SS) | International health coordination; WHO engagement |
| Secretaría de Relaciones Exteriores (SRE) | Treaty management; diplomatic representation |
| Entidades federativas (32) | State-level surveillance nodes; SINAVE feed |
| Instituto Nacional de Migración (INM) | Traveller processing at PoE |
| Autoridades portuarias y aeroportuarias | PoE infrastructure; operational health services |

**Key coordination mechanisms:**
- **LGS Art. 13:** Establishes the constitutional distribution of health competences between federal and state levels. Primary surveillance, IHR reporting, and emergency response are federal. Implementation at state and local level is dependent on convenios de coordinación.
- **Art. 9o Bis LGS (SFSS):** Sistema Federal de Salud framework — the principal federal-state coordination architecture for health governance.
- **NOM-017-SSA2-2012:** Operational framework for SINAVE, linking DGE to state SINAVE nodes.

**Federal implementation gap:** The corpus does not identify specific instruments that operationalise IHR obligations at the 32-state level. Whether IHR notification time windows, core capacity benchmarks, and point-of-entry requirements are effectively translated downward to state health secretariats is not documented in federal instruments. This is a structural gap in the domestic internalisation chain — obligations that are anchored at the federal level may not be operationally implemented at the subnational level where many IHR functions actually occur (ports, airports, ground crossings, local surveillance networks).

**Coordination gap for inter-ministerial functions:** IHR implementation requires coordination across at least SS, SRE, SHCP (budget), COFEPRIS, INM, and Secretaría de Gobernación. No formal inter-ministerial coordination mechanism specifically designated for IHR implementation was identified in the corpus. DGRI-SS provides the WHO-facing coordination function, but horizontal inter-ministerial integration is not codified.

---

## 5. Legislative Oversight

Mexico's Congress has **constitutionally defined roles** in the IHR internalisation chain but no dedicated IHR-specific oversight function:

- **Senado de la República:** Treaty ratification authority (CPEUM Art. 76 frac. I). The IHR 2005 and FCTC were ratified by the Senate. The Pandemic Agreement will require Senate ratification. High D2 (100%) reflects effective Senate ratification.
- **Cámara de Diputados:** Budget approval for the health sector, including IHR core capacity implementation. No identified mechanism for IHR-specific budget allocation or reporting.
- **Auditoría Superior de la Federación (ASF):** Audit of health sector expenditure. No IHR-specific audit category was identified.
- **Congressional health committees:** Not specifically analysed in the NormTrace corpus. No provision designating a parliamentary committee for IHR oversight was identified.

**Network finding:** Congreso de la Unión has the second-highest actor degree (7) in the legal network, primarily through treaty ratification and budget approval functions. However, betweenness centrality is 0.000 — Congress is not on the path between IHR obligations and their operational implementation. Legislative oversight is structurally peripheral to the implementation chain, not central to it.

**Implication for theory:** This is consistent with O'Donnell's delegative democracy pattern and with Martin's legislative oversight analysis: the legislature is the ratification gateway but not the compliance monitor. Day-to-day IHR implementation flows through the executive bureaucracy (SS → DGE → SINAVE), with parliamentary oversight operating only indirectly through budget approval and audit functions.

**IHR 2024 complication:** IHR24-CHG-046 establishes a new States Parties Committee for Implementation. Engagement with this committee will require a domestic reporting chain that links DGE/DGRI to some form of congressional or inter-ministerial accountability. No such chain currently exists in codified form.

---

## 6. Executive Discretion

Mexico has a **constitutionally grounded emergency health governance structure** that enables significant executive discretion:

- **Consejo de Salubridad General (CSG):** Established in CPEUM Art. 73 frac. XVI, base 2. The CSG is a constitutional health authority that reports directly to the President and can declare sanitary emergencies, issue regulations for epidemic control, and take "general measures" against epidemic diseases. It has higher constitutional authority than the Ministry of Health in emergency contexts.
- **LGS Arts. 181 and 184:** Grant the SS and CSG authority to implement emergency health response measures. These are the statutory basis for executive health emergency action.
- **CPEUM Art. 29:** General constitutional emergency powers clause (suspensión de garantías), which can be invoked in health emergencies — subject to Congressional approval and proportionality constraints.

**The COVID-19 experience (2020):** The Mexican executive managed the COVID-19 response primarily through CSG sanitary emergency declarations and executive health policy instruments, with significant concentration of decision-making at the level of the SSA/CSG/SESPAS structure. The "Semáforo" system, vaccine rollout, and non-pharmaceutical interventions were implemented through executive instruments without significant legislative codification. This is the empirical reference point for the "executive bypass" mechanism in the storytelling metaphor.

**Ambivalence of executive discretion:** As theorised in the THEORY_BACKBONE.md, executive bypass can stabilise or weaken institutional circuits:
- *Stabilising:* Rapid CSG emergency declarations enabled a faster response than legislative-dependent processes would have allowed. The D5_norm_change value for MEX reflects this adaptive normative capacity.
- *Potentially weakening:* The concentration of COVID-19 governance in the Subsecretaría de Prevención (Hugo López-Gatell structure) may have bypassed standard SINAVE and DGE protocols, creating a parallel operational channel that may not have strengthened the underlying institutional infrastructure for the next emergency.

This ambivalence maps directly onto the ICI's D5 dimension (normative change) and onto the external predictor `v2exl_legitlead` (leader-centred legitimation), which appears in the model's top-4 feature importance and is associated with lower ICI trajectories in the configurationally comparable group.

---

## 7. Accountability and Rights Safeguards

**Accountability mechanisms identified:**
- ASF: post-hoc budget audit (indirect, sector-level)
- CNDH: human rights oversight (advisory/investigatory; no direct IHR jurisdiction)
- INAI: data protection oversight (particularly relevant for IHR Art. 45 personal data in emergencies)
- Amparo proceedings: constitutional rights enforcement mechanism (available but not health-emergency specific)
- Senado: treaty ratification oversight (one-time, not ongoing)

**Accountability gaps:**
- No identified mechanism for ongoing parliamentary monitoring of IHR implementation progress
- No identified mechanism for public reporting of Mexico's e-SPAR scores or IHR capacity development status to Congress
- No domestic complaint or review procedure for persons subjected to health measures at PoE (IHR Arts. 23–32)
- No identified enforcement mechanism for the federal-state coordination obligations in SINAVE

**Rights safeguards:**
- Constitutional protections (CPEUM Arts. 1, 14, 16, 29) provide the rights-safeguard framework for emergency health measures. They are broad and constitutionally authoritative.
- **Gap:** Health-sector implementing provisions (LGS, Reglamento Sanidad Internacional) do not operationalise the IHR-specific rights standards (informed consent, dignity, non-discrimination, minimum necessary intervention) in the context of specific IHR health measures. The constitutional protection exists; the implementing bridge between constitutional rights and IHR operational procedures does not.

---

## 8. Reporting Routines

**Current reporting infrastructure:**
- **e-SPAR / IHR self-assessment:** Mexico submits annual IHR State Party Self-Assessment Annual Report (SPAR). DGE/DGRI-SS are the primary responsible actors. The 2024 e-SPAR score (D1_legal = 60, Capacity C.1) is the empirical input to the ICI's D1 dimension.
- **WHA participation (D4_wha):** Mexico participates in WHA sessions through SS/DGRI/SRE. WHA77 participation data was used for D4_wha 2024 (carry-forward 2023 value, since MEX was not in the 8 countries with real WHA77 data in this round).
- **PAHO coordination:** Active engagement through DGRI and SRE with PAHO governance processes.

**Reporting gaps identified:**
- IHR Art. 5(2) — obligation to formally report to WHO on IHR core capacity development plans — has **no domestic anchoring** (full gap). Self-assessment submissions may cover this in practice but no domestic procedure codifies it.
- No domestic codification of the 24-hour WHO notification window (IHR Art. 6) — the DGE NFP may operate this in practice through administrative channels not visible in the legal corpus.
- No domestic IHR implementation review mechanism identified — no domestic counterpart to the IHR review functions being strengthened under IHR 2024 (Art. 54, States Parties Committee).
- No PABS pathogen-sharing framework exists in domestic law — relevant once the Pandemic Agreement and final PABS Annex are ratified.

---

## 9. Implementation Durability

**What the ICI data suggests:**
Mexico's LOOCV-MAE of 3.3 — the best in the sample — indicates that its ICI trajectory over 2011–2024 is the most predictable in the dataset. This is consistent with moderate-but-stable institutional capacity: Mexico has not undergone dramatic ICI jumps (like SLV) or collapses (like VEN). The temporal consistency of its institutional performance is the empirical signature of relative implementation durability.

**What the legal analysis shows:**
The NormTrace corpus reveals the sources of this durability:
- A long-standing statutory health framework (LGS, CPEUM) that predates the IHR and provides broad institutional anchoring
- An institutionally designated NFP (DGE) with explicit regulatory basis
- An operational epidemiological surveillance system (SINAVE) embedded in federal-state governance
- Active WHA participation and full treaty ratification

**What threatens durability:**
- **Regulatory obsolescence:** The Reglamento Sanidad Internacional (1985) is the primary operational anchor and has never been updated. As IHR 2024 amendments enter into force, this obsolescence will become a systemic vulnerability.
- **Executive transition risk:** COVID-19 governance was heavily personalised. If IHR implementation depends on the continuity of informal administrative channels (not codified procedures), it is vulnerable to government transitions and personnel changes.
- **Federal-state gap:** State-level implementation capacity is not codified in federal instruments. Whether 32 state health secretariats consistently implement SINAVE and PoE obligations depends on administrative practice and convenios de coordinación that may not be uniformly maintained.
- **D1 stagnation:** Mexico's IHR legal capacity score (D1_legal = 60 in 2024) has not reached the "strong" threshold despite decades of IHR engagement. The gap between treaty commitment (D2 = 100) and legal framework operationalisation (D1 = 60) has persisted.

---

## 10. Propagation Risks

The following are theorised propagation risks in Mexico's internalisation architecture — points where weakness in one component could cascade to weaken others. These are hypotheses grounded in the NormTrace corpus, not verified findings.

**Risk 1 — Procedural gap cascade:** Mexico's 34% procedural gap rate means that obligations with statutory anchors lack implementation procedures. If the DGE/DGRI personnel who hold the informal procedural knowledge leave office (government transition), the procedural gaps become operational failures. The signal-loss propagation in the metaphor — where weak anchoring at one node prevents downstream activation — is directly applicable here.

**Risk 2 — Regulatory obsolescence amplification:** The 1985 Reglamento Sanidad Internacional underpins 25/78 mapping rows. IHR 2024 amendments create obligations in PoE, traveller health measures, digital documentation, and equitable access that this 1985 instrument cannot anchor. As the international obligation layer becomes more demanding, the gap between what Mexico's domestic law specifies and what IHR requires will widen unless the Reglamento is updated.

**Risk 3 — Federal-state decoupling:** If federal-state coordination for SINAVE and PoE operations weakens (e.g., due to budget cuts, political tension between federal and state governments, or administrative reorganisation), the national surveillance infrastructure could become inconsistently operationalised across states. This would degrade Mexico's actual IHR core capacity below what D1_legal (an aggregate national score) reflects.

**Risk 4 — Executive bypass erosion:** If future health crises are again managed through executive decree rather than through SINAVE/DGE/legislative channels, the institutional infrastructure of the internalisation chain may be systematically bypassed. In the medium term this could weaken the administrative capacity, trained personnel, and inter-agency protocols that make the formal legal architecture functional.

**Risk 5 — IHR 2024 and Pandemic Agreement implementation readiness:** Mexico has significant gaps in domestic legal anchoring for: National IHR Authority designation; sustainable financing for IHR implementation; equitable access to relevant health products; PABS framework; digital health documentation; and States Parties Committee engagement. If the Pandemic Agreement is ratified without corresponding domestic legal adaptation, this could add new layers of nominal international commitment without operational anchoring — reproducing the D1/D2 gap at a higher level.

---

## 11. Summary Table — Mexico's IHR Internalisation Architecture

| Component | Status | Key instrument | Key gap |
|-----------|--------|---------------|---------|
| Legal anchoring (D1_legal) | Moderate (60/100) | LGS, Reglamento Sanidad Internacional (1985), CPEUM | Regulatory obsolescence; procedural gaps; no formal self-assessment |
| Focal point mandate | Legally designated | Reglamento Interior SS 2025, Art. 35 frac. XIX | No codified 24h procedures; IHR 2024 National IHR Authority unresolved |
| Administrative coordination | Multi-actor, fragmented | LGS Art. 13; SINAVE/NOM-017; LOAPF | Federal-state gap; no inter-ministerial IHR mechanism |
| Legislative oversight | Ratification only | CPEUM Art. 76 frac. I (Senado); LFPRH (budget) | No ongoing IHR monitoring mechanism; Senado peripheral to implementation |
| Executive discretion | High; constitutionally grounded | CPEUM Art. 73 frac. XVI (CSG); LGS Arts. 181, 184 | COVID-19 personalisation; bypass of institutional circuits |
| Accountability | Limited and indirect | ASF (budget audit); CNDH; INAI | No IHR-specific oversight; no traveller rights complaint mechanism |
| Reporting routines | Active but procedurally uncodified | DGE NFP; DGRI; SRE | No domestic procedure for Art. 5(2) self-assessment; Art. 40 full gap |
| Implementation durability | Moderate-stable | SINAVE; LGS framework; full ratification | Regulatory obsolescence; executive transition risk; federal-state decoupling risk |

---

*End of MEXICO_LEGAL_ILLUSTRATION.md. Proceed to STEP 6 (DYNAMIC_INSTITUTIONAL_PROPAGATION_MODEL.md).*
