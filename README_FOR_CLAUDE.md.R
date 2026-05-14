# Global Health Internalisation Project — Working Architecture

This folder contains three related but analytically distinct components of a broader research project on global health governance, domestic legal internalisation, machine learning, and systems thinking.

## 1. GHEI_old/

This is older exploratory work on a Global Health Engagement/Internalisation Index.

Status: archival / exploratory.

This folder may contain useful conceptual material, variable ideas, definitions, or earlier outputs. However, it should not be treated as the current empirical source of truth because it has not yet been fully audited for circularity, leakage, reproducibility, or consistency with the current research design.

Do not merge this folder into the main empirical workflow unless specific files are first reviewed and explicitly marked as reusable.

## 2. pandemic-latam-ml-clean/

This is the primary empirical and methodological source of truth.

It contains the audited machine-learning and index-construction workflow for Latin America, including checks related to circularity, leakage, predictor-outcome separation, SHAP interpretation, validation, and reproducibility.

This folder should be treated as the main empirical core of the project.

Priority: highest.

## 3. normtrace-ihr-mx/

This is the legal-institutional interpretation layer focused on Mexico, the International Health Regulations, and the Pandemic Agreement.

It should be used to interpret how international health obligations are translated into domestic law, institutional mandates, coordination arrangements, accountability structures, and implementation capacity.

This folder should not modify, recalculate, or contaminate the empirical model.

## Current research objective

The goal is to build a coherent, modular research architecture that connects:
  
  1. an audited comparative empirical model;
2. a legal-institutional country illustration;
3. a future systems-thinking layer that explains institutional propagation pathways.

The intended analytical logic is:
  
  - The ML model identifies empirical patterns.
- SHAP and variable-importance tools help interpret which institutional features matter.
- NormTrace provides legal-institutional grounding in a concrete case.
- A future systems-mapping layer will translate the findings into causal pathways, feedback structures, and possible leverage points.

## Immediate priority

The immediate goal is not to build a new model or rewrite the project.

The immediate goal is to:
  
  1. inspect the folder structure;
2. identify what each folder contains;
3. confirm which files are source-of-truth outputs;
4. flag risks of circularity, leakage, duplication, or inconsistent definitions;
5. propose a clean top-level architecture;
6. create documentation that reduces cognitive overload and preserves analytical separation.

## Do not do yet

Do not:
  
  - rewrite scripts;
- merge folders;
- delete files;
- rerun computationally expensive models;
- overwrite outputs;
- introduce new algorithms;
- implement BPE-ICR/QSEM;
- create a new index;
- change variable definitions;
- invent empirical claims.

## Desired outputs from Claude Co-work

Please produce the following files at the top level:
  
  1. `README_master.md`
2. `MIGRATION_PLAN.md`
3. `REPRODUCIBILITY_CHECKLIST.md`
4. `TWO_WEEK_DELIVERABLE_PLAN.md`
5. `SYSTEMS_MAPPING_PRE_DESIGN.md`

## Source-of-truth hierarchy

Use the following hierarchy:
  
  1. `pandemic-latam-ml-clean/` = empirical source of truth.
2. `normtrace-ihr-mx/` = legal-institutional interpretation layer.
3. `GHEI_old/` = archival material only.
4. `systems_mapping/` = future layer, to be created only after the empirical core is understood.

## Two-week target

The target is to prepare a minimum viable research package for conversations with senior researchers in global health governance and systems thinking.

The package should include:
  
  1. a concise description of the empirical model;
2. the main audited findings;
3. one systems-oriented conceptual diagram;
4. one Mexico-based legal-institutional illustration;
5. a clear statement of what feedback is needed.

## ADHD constraint

Please keep the workflow sequential and modular.

Separate all recommendations into:
  
  - must do now;
- useful but later;
- do not touch yet.

Avoid expanding the project into multiple new subprojects.

## Important note on continental-only model

Inside `pandemic-latam-ml-clean/` there is a folder called:
  
  `pan_governance_continental_2024/`

This may be the most relevant current empirical version because the broader Latin America + Caribbean index produced substantial errors or instability when Caribbean cases were included.

However, it is unclear whether this folder:
  
  1. depends on files from the broader `pandemic-latam-ml-clean/` workflow;
2. created new continental-only datasets;
3. simply applies a filter to the broader panel;
4. recalculates the index;
5. or modifies variable definitions.

Claude must inspect this folder carefully before confirming the empirical source of truth.

Key question:
  
  Is `pan_governance_continental_2024/` a self-contained continental model, or a filtered derivative of the broader audited workflow?
  
  Do not assume it is independent.
Do not assume it is the final model until dependencies, inputs, and outputs are checked.