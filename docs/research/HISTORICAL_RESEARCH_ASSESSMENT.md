# Historical Research Assessment

Computational Science Foundations — EDU-03 / HR-08

Status: HR-01–HR-08 approved, including HR-04; closure edition, 2026-12-01. This document consolidates the preceding disciplinary reviews; it is not a new source-code audit or a certification of competence.

## Purpose and evidence boundaries

Use historical research to identify prior exposure, design independent assessments and prioritize education. Preserve BrainIAc as historical evidence, develop Computational Biology Engine (CBE) incrementally, and retain TesLab as an independent physical research platform. Education is not subordinate to these projects.

The preceding review recorded 64 documents and 16 CSV artifacts. This inventory is historical, not independently recounted here. No experiments were rerun, no biological validity established, and no competencies awarded. Historical claims, source inspection, reproduced results and independent competence are distinct evidence categories.

## Disciplinary synthesis

| Review | Prior exposure | Priority gaps |
|---|---|---|
| HR-01 Mathematics | Regression, membrane equations, dynamical systems, learning geometry | Proof, probability, inference, ODEs, nonlinear dynamics, linear algebra |
| HR-02 Computer science | C/C++, modular kernels, deterministic execution, testing | Algorithms, complexity, memory architecture, HPC, formal methods |
| HR-03 AI | LIF/Izh/HH, EProp, BPTT, STDP, Hebbian/Oja, introductory regression | Classical ML, optimization, statistical learning, temporal credit assignment, RL |
| HR-04 Numerical methods | Time stepping, neuron and resonator simulations | Floating point, convergence, stability, stiffness, adaptive solvers, events |
| HR-05 Physics | Electrophysiology, RLC circuits, resonance | Thermodynamics, statistical mechanics, transport, electrochemistry |
| HR-06 Biology | Medical foundations, neural models, symbolic molecular regulation | Biochemistry, metabolism, signalling, systems biology, empirical validation |
| HR-07 Methodology | Protocols, CI gates, amendments, immutable artifacts | Experimental design, inference, causality, identifiability, uncertainty, replication |

All eight historical review stages are approved. HR-04 was explicitly confirmed at HR-08 closure. The later approved ROADMAP.md supersedes earlier provisional inventories and numbering where revised; this synthesis does not replace that roadmap.

## Scientific qualifications

Finite tests are not formal proofs. Bounded trajectories do not establish numerical accuracy or biological validity. Irregularity is not proof of chaos; threshold events are not automatically bifurcations. Identical learning embeddings do not establish identical rules. Loss reduction does not establish generalization. Symbolic molecular models do not establish biochemical fidelity. Exosome interfaces are not validated transport implementations. TesLab's unexecuted adaptive arm is not a negative paired comparison. Historical thresholds calibrated on one dataset require independent evaluation. Distinguish observed, interpreted and causal claims; local Jacobian analysis alone does not establish empirical causality. Preserve negative results and protocol amendments.

## Curriculum integration

Three parallel tracks: theoretical sciences (MAT, PHY, BIO), computational sciences (CS, AI, NUM), research practice (SCI). Six stages S0 foundations, S1 core, S2 computational modelling, S3 complex systems, S4 advanced specialization, S5 independent research. Stages are distinct from competency levels. Advanced specialization is not a universal prerequisite.

### Prerequisite rules

Each module records ID, objectives, prerequisite IDs and minimum levels, target level, deliverables, assessment and evidence. Introduce discrete mathematics/combinatorics before dependent probability and algorithms; distinguish introductory from rigorous analysis and measure theory. Use a directed acyclic prerequisite graph, checking missing IDs, cycles and level feasibility before roadmap freeze. The approved ROADMAP.md records 418 modules and 773 prerequisite relationships; structural validation was reported as 7/7 PASS. Pedagogical sufficiency remains subject to progressive review.

Canonical ownership: MAT owns mathematical derivations and inference foundations; NUM owns computational approximation and error; CS owns algorithms and execution architecture; PHY owns physical laws; BIO owns biological mechanisms; AI owns learning models; SCI owns experimental application and interpretation. Cross-reference rather than duplicate lessons. Independent reference implementations are legitimate.

## Competency assessment

L1 explain concepts and assumptions; L2 formulate and derive; L3 implement and verify; L4 design and interpret controlled investigations; L5 independently formulate, evaluate and communicate research. Assess only relevant levels and prerequisites. Record status separately: not assessed, in progress, demonstrated, reassessment required. Prior exposure is not a score. A diagnostic may justify skipping instruction but not prerequisite evidence. Use unfamiliar tasks, independent reasoning, explicit criteria and feedback; AI assistance must be disclosed and independent assessment distinguished from guided work. No universal numeric pass threshold is imposed. Critical conceptual or validity errors block the relevant competency even if code runs.

## Initial learning sequence

1. Resume Exercise 2: paired noise scaling assertions, comparative visualization, parameter distortion interpretation, summary and commit.
2. Exercises 3–4: held-out evaluation, data splitting, generalization, diabetes dataset; optional Exercise 5 optimization.
3. Parallel diagnostic consolidation: algebra, functions, units, vectors, probability, descriptive statistics, Python and C fundamentals.
4. Calculus, ODEs, numerical error and stability; physical RC circuit and analytical LIF investigation.
5. Chemical kinetics, enzyme dynamics, protein turnover, gene regulation and stochastic modelling.
6. Coupled oscillators, nonlinear dynamics, cellular communication, independent biological data validation.
7. Advanced branches: ML comparisons, multiscale systems, physiology, research methodology and independent investigations.

This is a proposed initial ordering, not a calendar or complete prerequisite graph. Existing INT and discipline-specific investigations remain available; shared investigations may satisfy multiple module assessments when criteria are separately met.

## CBE integration

Preserve original BrainIAc repository and evidence. Use educational reference implementations in computational-science-foundations; transfer only scientifically justified components into CBE after review. Per component decide preserve, reconstruct, refactor, replace, extend, retire or investigate. Keep mathematics/numerics/physics independent of biological models; use explicit coupling and evidence-driven abstractions. AP-001–046 and RP-001–016 remain design-level principles, not implemented contracts. One hierarchical public include root, module-owned CMake targets, explicit dependencies and verification. No repository creation or rename authorized here.

## ABI addendum

Preserve the historical versioned C ABI direction of BrainIAc while establishing a new, explicitly governed CBE binary contract. The ABI is not the scientific source of truth. The following design principles extend AP-034:

| ID | Principle |
|---|---|
| AP-035 | Explicit separation of API and ABI contracts |
| AP-036 | Versioned public C ABI |
| AP-037 | Opaque handles for internal engine objects |
| AP-038 | Explicit memory ownership and object lifecycles |
| AP-039 | Controlled binary data representation |
| AP-040 | Explicit symbol export and visibility policies |
| AP-041 | Documented ABI compatibility and deprecation policy |
| AP-042 | Language-independent error reporting |
| AP-043 | Automated ABI compatibility verification |
| AP-044 | Language bindings isolated from scientific implementation |
| AP-045 | Documented thread-safety and concurrency contracts |
| AP-046 | Separation of binary compatibility from scientific reproducibility |

The approved CS pathway includes CS-INV-013 compilation/linking/symbol inspection; CS-INV-014 structure layout and binary compatibility; CS-INV-015 versioned C shared library with opaque handles; CS-INV-016 Python and C++ bindings; CS-INV-017 compatibility across revisions. Specific platform guarantees and ABI implementation remain future CBE work.

## Closure and next steps

HR-01–08, EDU-03 and EDU-04 have been accepted. The canonical curriculum comprises 418 modules across MAT (66), CS (60), AI (64), NUM (48), PHY (60), BIO (72), SCI (48). See [ROADMAP.md](../../ROADMAP.md) for the approved inventory and [LEARNING_PROTOCOL.md](../../LEARNING_PROTOCOL.md) for operational assessment, assistance and evidence rules. Those documents supersede provisional educational details in this historical synthesis. EDU-05 environment setup was validated previously. Complete documentation navigation, repository validation, commit and synchronization, then prepare CONTINUATION_CONTEXT.md and resume EDU-06. No new experiments, competency awards, or CBE implementation are implied by closure.
