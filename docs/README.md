# Computational Science Foundations — Documentation

This documentation provides an interdisciplinary educational
framework connecting scientific theory, mathematical formulation,
computational implementation, and reproducible investigation.

The objective is to develop independent scientific competence,
rather than simply execute existing algorithms or libraries.

## 1. Authoritative project documents

| Document | Responsibility |
|---|---|
| [README.md](../README.md) | Project identity, purpose, and scope |
| [ROADMAP.md](../ROADMAP.md) | Curriculum, prerequisites, and progression |
| [LEARNING_PROTOCOL.md](../LEARNING_PROTOCOL.md) | Learning, assessment, and scientific evidence requirements |
| [Historical research assessment](research/HISTORICAL_RESEARCH_ASSESSMENT.md) | Historical evidence, research context, and architectural principles |

The roadmap defines the curriculum. The learning protocol defines
how knowledge is acquired, applied, verified, and assessed.

Historical research exposure does not automatically establish
independent competency.

## 2. Scientific disciplines

The curriculum comprises 418 modules across seven disciplines.

| Prefix | Discipline | Modules | Planned documentation path |
|---|---|---:|---|
| MAT | Mathematics | 66 | mathematics/ |
| CS | Computer science | 60 | computer_science/ |
| AI | Artificial intelligence | 64 | artificial_intelligence/ |
| NUM | Numerical methods | 48 | numerical_methods/ |
| PHY | Physics | 60 | physics/ |
| BIO | Biology | 72 | biology/ |
| SCI | Scientific methodology | 48 | scientific_methodology/ |
| | Total | 418 | |

Disciplinary directories are introduced progressively when
educational material becomes available.

Existing documentation remains at its original paths until a
dedicated migration is performed and validated.

## 3. Existing machine learning curriculum

The original Zone01 piscine-ia learning path is preserved as the
initial practical component of the broader curriculum.

### Learning objectives

- Distinguish artificial intelligence, machine learning, and
  deep learning.
- Understand the mathematical foundations of machine learning.
- Build and train models using Python and Scikit-learn.
- Evaluate predictions and model performance.
- Understand the influence of datasets, noise, and optimization.
- Verify computational results independently.

### Chapter navigation

| Chapter | Topic | Scope |
|---|---|---|
| 00 | [Foundations](00_foundations/) | AI terminology and mathematical foundations |
| 01 | Python environment | Virtual environments, dependencies, and reproducibility |
| 02 | [Linear regression](02_linear_regression/) | Supervised learning, coefficients, and predictions |
| 03 | [Model evaluation](03_model_evaluation/) | Error metrics, training/testing, and generalization |
| 04 | [Datasets](04_datasets/) | Features, targets, synthetic and real-world data |
| 05 | Optimization | Loss functions, grid search, and gradient descent |

Chapters 01 and 05 do not yet contain committed educational
documents. Their navigation links will be introduced when
material becomes available.

### Available lessons

#### Foundations

- [Artificial intelligence foundations](00_foundations/README.md)
- [Normal distribution and noise](00_foundations/normal_distribution_and_noise.md)
- [Vectorization and numerical validation](00_foundations/vectorization_and_numerical_validation.md)

#### Linear regression

- [Linear regression](02_linear_regression/README.md)
- [Exercise 1 summary](02_linear_regression/exercise_1_summary.md)

#### Model evaluation

- [Mean squared error](03_model_evaluation/mean_squared_error.md)

The noise scaling and controlled experiments lesson is currently
part of the unfinished Exercise 2 work. It will be added to this
index when that exercise is finalized and committed.

#### Datasets

- [Synthetic data](04_datasets/synthetic_data.md)

### Practical exercises

| Exercise | Subject | Status |
|---|---|---|
| 0 | Python scientific environment | Completed |
| 1 | [Simple linear regression](../ex01.py) | Completed |
| 2 | Synthetic regression and noise | In progress |
| 3 | Training and testing | Planned |
| 4 | Multivariate regression | Planned |
| 5 | Optimization | Planned, optional in the original exercise sheet |

Completion of a guided exercise is distinct from independent
competency assessment.

### Initial prerequisites

The original machine learning exercises require basic Python
programming, familiarity with variables, functions and lists,
and elementary algebra.

No prior machine learning experience is required.

Prerequisites for subsequent interdisciplinary modules are
defined in the roadmap.

## 4. How to study a concept

1. Identify the learning objective and relevant prerequisites.
2. Study the theoretical and mathematical foundations.
3. Examine or derive the computational formulation.
4. Implement the mechanism where appropriate.
5. Verify the implementation against independent references.
6. Conduct controlled experiments where applicable.
7. Interpret observations, assumptions, and limitations.
8. Preserve educational documentation and experimental evidence.
9. Demonstrate competency through an appropriate assessment.

The depth of this process depends on the concept and its
target competency level.

## 5. Educational documentation conventions

Each substantive educational explanation should address:

1. What is the concept?
2. Why does it matter?
3. How does it work?
4. How is it implemented or applied?
5. How can its correctness be established?
6. What are its assumptions and limitations?

Lessons should include mathematical derivations, examples,
verification procedures, references, and exercises where relevant.

Module identifiers connect educational material to the canonical
curriculum. They do not imply that a competency has already
been demonstrated.

Shared scientific concepts should have an authoritative
educational explanation rather than unnecessary duplication
across disciplinary directories.

## 6. Repository responsibilities

| Path | Responsibility |
|---|---|
| docs/ | Educational explanations |
| exercises/ | Guided and independent exercises |
| implementations/ | Reference algorithms and computational models |
| experiments/ | Controlled scientific investigations |
| notebooks/ | Interactive exploration and analysis |
| assessments/ | Independent competency evidence |
| references/ | Scientific literature and reading notes |
| requirements.txt | Pinned Python dependencies |
| ex00/ | Local Python virtual environment, excluded from Git |

Existing root-level exercise files remain in place during
the initial transition.

Planned directories are created only when needed.

## 7. Relationship to independent research

Computational Science Foundations is an independent educational
programme. Its scope is not restricted to the immediate needs
of any research platform.

BrainIAc is preserved as the historical predecessor of the
planned Computational Biology Engine (CBE).

CBE will progressively reconstruct, verify, and extend
computational models of living systems, including molecular,
cellular, neuronal, and multiscale mechanisms.

TesLab remains an independent research platform for coupled
resonant systems and related physical investigations.

Educational implementations are not automatically accepted
as research components. Integration requires appropriate
scientific, mathematical, numerical, and architectural review,
including ABI compatibility where applicable.

See the [historical research assessment](research/HISTORICAL_RESEARCH_ASSESSMENT.md)
for the research background and architectural principles.

## 8. Current continuation point

Complete Exercise 2 before proceeding to training/test
partitioning, multivariate regression, and optimization.

Subsequent progression follows the interdisciplinary roadmap
and independent competency assessments.
