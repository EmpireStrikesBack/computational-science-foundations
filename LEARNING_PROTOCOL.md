# Computational Science Foundations — Learning Protocol

Status: EDU-04 accepted, 2026-12-01. Implements the approved EDU-03.5 framework and accompanies the approved EDU-03.6 roadmap. No competency awards are implied.

## 1. Purpose and authority

The educational repository develops independent scientific competence across MAT, CS, AI, NUM, PHY, BIO and SCI. README.md defines identity; ROADMAP.md defines the curriculum and prerequisites; this document defines learning and assessment procedures. CBE and TesLab are independent research applications, not the sole purpose of education. BrainIAc remains preserved historical evidence.

## 2. Learning principles

| ID | Principle |
|---|---|
| LP-001 | Understanding before implementation |
| LP-002 | Mathematical justification before computational approximation |
| LP-003 | Correctness before optimization |
| LP-004 | Evidence before scientific conclusions |
| LP-005 | Competency-based progression |
| LP-006 | Independent assessment of acquired knowledge |
| LP-007 | Progressive interdisciplinary integration |
| LP-008 | Traceability of scientific knowledge |
| LP-009 | Preservation of historical research |
| LP-010 | Explicit identification of assumptions and limitations |
| LP-011 | Reproducible computational investigations |
| LP-012 | Progressive development of scientific autonomy |
| LP-013 | Proportional documentation requirements |
| LP-014 | Separation of assisted work from independent competency |
| LP-015 | Continuous reassessment and knowledge consolidation |
| LP-016 | Evidence-driven integration into research projects |

LP governs education; RP governs research; AP governs CBE architecture. These contracts are complementary, not interchangeable.

## 3. Learning lifecycle

1. Diagnostic: identify demonstrated knowledge and gaps.
2. Theory: definitions, mechanisms, purpose, assumptions and limitations.
3. Formalization: derive equations or appropriate formal reasoning, define symbols and units.
4. Implementation: translate the specification into an algorithm when applicable.
5. Verification: compare with analytical solutions, independent references or justified invariants.
6. Investigation: define controls, measurements and experimental conditions.
7. Interpretation: distinguish observations, interpretations and causal claims.
8. Documentation: preserve the lesson, code, results and limitations.
9. Independent assessment: establish the attained competency using declared criteria.
10. Research integration: consider whether independently verified knowledge warrants a research component.

Use only applicable steps; do not require code for a purely conceptual subject or a confirmatory protocol for a simple exercise. Define module-specific objectives, deliverables and criteria before assessment. Guided entry exercises may introduce concepts before formal prerequisites are demonstrated; this does not waive prerequisites for independent progression.

## 4. Competency levels

| Level | Required demonstration | Typical assessment |
|---|---|---|
| L1 | Definitions, mechanisms, purpose, assumptions, limitations | Explain and identify incorrect claims |
| L2 | Formalization, derivation or appropriate formal reasoning, interpretation, constraints | Solve an unfamiliar related problem |
| L3 | Independent implementation or appropriate application, verification, quality and debugging | Implement or apply a mechanism under a new specification |
| L4 | Experimental design, controls, metrics, quantitative interpretation, uncertainty and reproducibility | Design and conduct a controlled investigation |
| L5 | Research question, literature, methodology, independent execution, competing explanations and communication | Defensible independent research report |

Levels are cumulative in relevant capabilities, not necessarily separate examinations. Non-computational topics use appropriate independent application instead of artificial coding requirements. L5 does not require novelty. Historical exposure, completed exercises and target levels are not attained levels.

## 5. Assistance and assessment

| Mode | Assistance |
|---|---|
| A0 | Independent work |
| A1 | Clarification of requirements without solutions |
| A2 | Conceptual guidance and hints |
| A3 | Partial implementation or derivation assistance |
| A4 | Complete worked solution |

Declare the mode before an activity and record actual assistance. A0–A1 normally qualify for independent assessment. A2–A4 provide learning evidence and require independent confirmation before awarding competency. Permitted textbooks, documentation, libraries and tools must be specified. Independence concerns ownership of reasoning and decisions, not abstention from legitimate research tools. If assistance changes during an assessment, record it and arrange an independent follow-up rather than silently awarding the level.

Use criterion-based assessment: pending, insufficient, partial, met. All required criteria must be met; strong performance elsewhere cannot compensate for a critical deficiency. No universal percentage threshold. Define quantitative tolerances where appropriate before execution, justified by the model and measurement. An unsuccessful assessment identifies a learning requirement. Retain the evidence and reassess the deficient criteria using an appropriately independent task.

## 6. Progression and records

Statuses: not assessed; diagnostic completed; in progress; assessment pending; demonstrated; reassessment required. Record attained level separately from target and status. A module is eligible for independent progression when its minimum prerequisite competencies are demonstrated; full target levels are not universally required. Stages S0–S5 describe educational organization, not global gates. Advanced specializations are elective unless required by the chosen pathway. Revisit earlier concepts in progressively more complex contexts.

Assessment record template (Markdown; no database required):

```text
Module ID / title:
Date / assessment identifier:
Target level / previously demonstrated level:
Prerequisites and supporting evidence:
Task and measurable criteria:
Permitted resources / declared and actual assistance:
Evidence paths, commit and execution environment where applicable:
Criterion-by-criterion result and rationale:
Attained level / module status:
Limitations, unresolved gaps and reassessment plan:
Reviewer / self-assessment provenance:
```

A diagnostic may establish competency if it satisfies the same independent criteria. Do not assign historical competency retrospectively without sufficient evidence. If later work exposes a gap, retain prior evidence and mark reassessment required for the affected capability.

## 7. Documentation contract

Provide a standalone downloadable Markdown explanation for every newly introduced substantive concept, not only an end-of-exercise summary. Use relevant sections: definition, motivation, prerequisites, theory, mathematical formulation, computational implementation, examples, verification, limitations, references and exercises. Omit inapplicable sections. Distinguish established knowledge, hypotheses, observations, interpretations and causal claims. Cite sources actually consulted; distinguish historical notes from validated lessons. Provide an exercise summary at closure including objective, implementation, results, verification, interpretation and remaining limitations.

Canonical repository organization: docs/ (disciplinary lessons), exercises/ (guided and independent tasks), implementations/ (reference implementations), experiments/ (investigations), notebooks/ (exploration), assessments/ (competency evidence), references/ (literature records). Create directories only when needed. Preserve existing Zone01 paths until a separately reviewed migration. Cross-reference canonical lessons rather than duplicating theory across disciplines.

## 8. Scientific evidence and research governance

| Evidence level | Activity | Minimum record |
|---|---|---|
| E1 | Conceptual exercise | Question, reasoning, answer |
| E2 | Computational exercise | Specification, code, verification |
| E3 | Exploratory investigation | Question, parameters, observations, limitations |
| E4 | Confirmatory experiment | Protocol, acceptance criteria, provenance, analysis |
| E5 | Independent research | Complete research record and critical evaluation |

E levels describe documentation requirements, not learner competence. Apply RP-001–016 proportionally: question, literature, assumptions, exploratory/confirmatory distinction, preregistered confirmatory criteria, independent verification and validation, statistics and uncertainty, reproducible environment, immutable evidence, amendments, negative results, claim tiers, validity domain, independent review where feasible, ethics and revisable conclusions.

For computational experiments record resolved parameters and units, code revision, environment, solver and timestep, random seeds where relevant, metrics, outputs and analysis procedure. Distinguish experiment, run and artifact identities when needed. Preserve negative results and amendments; do not silently rewrite evidence. Verification concerns whether the model is implemented correctly; validation concerns adequacy for the intended real-world use. Determinism is not convergence; numerical agreement is not biological validity. Preregistration applies to confirmatory claims, not every exploratory exercise. Report uncertainty and alternative explanations as appropriate. Do not infer consciousness from complexity or information processing alone; consider ethical implications where credible morally relevant capacities arise.

## 9. Research integration

Education -> independent reference -> verification -> historical comparison -> architectural decision -> integration and validation. Evaluate whether to preserve, reconstruct, refactor, replace, extend, retire or investigate historical components. No automatic transfer of educational code into CBE or TesLab.

Candidate review: documented mechanism and validity domain; justified mathematical formulation; verified reference implementation; characterized numerical accuracy where applicable; independent comparison; relevant demonstrated competency; justified architectural integration; ABI implications where applicable; documented scientific limitations. Define applicable criteria and evidence before acceptance. A shared investigation may satisfy multiple modules only through distinct demonstrated criteria.

CBE must distinguish scientific specifications, internal implementation, versioned public C ABI, bindings and applications. ABI compatibility is distinct from scientific reproducibility. The ABI pathway in ROADMAP.md supports AP-034–046; specific platform guarantees and versioning policy remain future CBE design decisions. Preserve BrainIAc and TesLab histories.

## 10. Iterative working protocol

1. State the objective, mode and prerequisites.
2. Explain the concept and mathematics before implementation.
3. Deliver the corresponding downloadable Markdown explanation.
4. Propose one coherent modification or task, with commands and expected checks.
5. Learner executes locally and returns actual output.
6. Review evidence, resolve defects and wait before advancing to the next modification.
7. Conduct independent assessment where appropriate.
8. Produce summary and close a coherent Git milestone.

Do not claim execution or success without evidence. Distinguish proposals from implemented changes. Inspect branch, HEAD and working tree before modifying files; preserve unrelated changes; avoid destructive commands; validate before committing; verify remote synchronization. Review root documents individually before committing. Keep research repositories independent. No automatic push to the historical Zone01 remote during migration.

## 11. Initial continuation

After setup closure, resume Exercise 2: paired noise scaling assertions (MSE ratio 25, RMSE ratio 5), comparative visualization, parameter distortion, summary and commit. Then Exercises 3–4 and optional Exercise 5. In parallel diagnose foundational knowledge and progress through eligible modules. The roadmap is a living educational contract: amend explicitly when evidence reveals missing prerequisites or unsuitable criteria, and preserve the rationale. No further planning phase is required unless a substantive deficiency is found.
