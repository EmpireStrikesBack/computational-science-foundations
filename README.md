# Computational Science Foundations

An interdisciplinary educational and computational laboratory dedicated to developing a rigorous understanding of scientific models, mathematical methods, algorithms, and reproducible computational experiments.

## Purpose

Computational Science Foundations is a structured, independent learning programme connecting theoretical knowledge, mathematical formulation, computational implementation, and scientific investigation.

Its objective is to develop scientific autonomy: the ability to understand existing models, derive their governing equations, implement them, evaluate their assumptions and limitations, and formulate independent research questions.

The repository is not intended to replace formal academic education or to claim original scientific discoveries solely on the basis of educational experiments.

## Scientific disciplines

| Discipline | Scope |
|---|---|
| Mathematics | Algebra, linear algebra, calculus, differential equations, probability, statistics, and information theory |
| Computer science | Algorithms, data structures, complexity, scientific programming, and high-performance computing |
| Artificial intelligence | Classical machine learning, deep learning, optimization, reinforcement learning, and neural computation |
| Numerical methods | Approximation, numerical errors, integration, ODE/PDE solvers, stability, and convergence |
| Physics | Mechanics, electromagnetism, thermodynamics, statistical physics, and nonlinear dynamical systems |
| Biology | Molecular and cellular biology, biophysics, computational neuroscience, and systems biology |
| Scientific methodology | Experimental design, statistical inference, uncertainty quantification, reproducibility, and scientific literature |

These disciplines are studied through interconnected learning paths rather than isolated sequential courses. Mathematical and computational prerequisites are introduced as needed and revisited at increasing levels of depth.

## Educational methodology

Each substantive concept is studied through the following cycle:

1. Theoretical foundations: definitions, purpose, assumptions, and limitations.
2. Mathematical formulation: governing equations, derivations, and interpretation.
3. Computational implementation: translation of theory into executable code.
4. Controlled experimentation: explicit questions, hypotheses, and parameter variation.
5. Numerical validation: correctness, error analysis, stability, and reproducibility where applicable.
6. Scientific interpretation: observations, uncertainty, limitations, and justified conclusions.
7. Documentation: standalone lessons, exercise summaries, and preserved experimental evidence.

Learning proceeds iteratively, with validation and review before advancing. Established knowledge, hypotheses, observations, interpretations, and causal claims are distinguished explicitly.

## Competency framework

| Level | Competency | Expected ability |
|---|---|---|
| L1 | Understanding | Explain a concept, its purpose, and assumptions. |
| L2 | Mathematical formulation | Understand and derive its governing equations. |
| L3 | Implementation | Translate the formulation into executable code. |
| L4 | Experimental investigation | Design controlled experiments and interpret their results. |
| L5 | Scientific autonomy | Critically evaluate literature, identify limitations, and formulate independent research questions. |

Competency levels describe demonstrated abilities, not academic qualifications or automatic outcomes of completing lessons.

## Repository organization

The repository is transitioning from an initial machine learning curriculum to an interdisciplinary architecture. Existing educational material and exercise paths are preserved during this transition.

### Available now

- [`ROADMAP.md`](ROADMAP.md): approved interdisciplinary curriculum and prerequisite relationships.
- [`LEARNING_PROTOCOL.md`](LEARNING_PROTOCOL.md): learning, assessment, and scientific evidence requirements.
- [`docs/`](docs/README.md): interdisciplinary documentation index and existing machine learning chapters.
- [Historical research assessment](docs/research/HISTORICAL_RESEARCH_ASSESSMENT.md): historical evidence and architectural principles.
- [`ex01.py`](ex01.py): introductory linear regression exercise.
- `ex02.py`: synthetic regression and noise experiment, currently in development.
- [`requirements.txt`](requirements.txt): pinned Python package versions.
- `ex00/`: local Python virtual environment, excluded from Git.

### Approved target architecture

| Path | Responsibility |
|---|---|
| `ROADMAP.md` | Curriculum, prerequisites, and learning progression |
| `LEARNING_PROTOCOL.md` | Educational, experimental, and validation conventions |
| `docs/` | Scientific knowledge organized by discipline |
| `exercises/` | Guided practical applications |
| `implementations/` | Independent algorithm and model implementations |
| `experiments/` | Hypothesis-driven computational investigations |
| `notebooks/` | Interactive exploration and analysis |
| `assessments/` | Knowledge and competency evaluation |
| `references/` | Bibliographies and scientific reading notes |

Planned paths are introduced progressively when needed. Existing Zone01 exercise paths remain unchanged during the initial transition.

## Reproducing the current Python environment

The current environment has been reconstructed and functionally validated using Python 3.12.7 and pip 26.2.1, with the package versions in `requirements.txt`.

On Linux, using an available Python 3.12.7 interpreter:

```bash
python3.12 --version
python3.12 -m venv ex00
source ex00/bin/activate
python -m pip install pip==26.2.1
python -m pip install -r requirements.txt
python -m pip check
python ex01.py
```

Run the environment creation command in a fresh checkout without an existing `ex00/` environment. Exact package versions do not guarantee identical results across all operating systems, hardware, or numerical library builds.

## Relationship to independent research

The curriculum supports long-term interests in computational neuroscience, multiscale biological modelling, computational biophysics, and coupled dynamical systems.

BrainIAc is preserved as the historical predecessor of the planned Computational Biology Engine (CBE), its scientific and architectural successor. CBE will progressively reconstruct, verify, and extend computational models of living systems, from molecular interactions to organism-level dynamics.

TesLab remains an independent research platform for coupled resonant systems and related physical investigations.

The educational programme remains independent of these research platforms and is not restricted to their immediate requirements. Conventional machine learning methods are studied on their own merits as well as for comparative research.

Research integration requires scientific, mathematical, numerical, and architectural review, including explicit API and ABI contracts where applicable.

## Current status

The initial interdisciplinary curriculum comprises 418 modules across seven scientific disciplines, six educational stages, and five competency levels. The curriculum and learning protocol have been accepted as the initial educational baseline.

The initial machine learning curriculum is underway. Introductory linear regression is complete; synthetic data, Gaussian noise, and model evaluation are being investigated in Exercise 2.

Historical research exposure and guided exercise completion remain distinct from independently demonstrated competencies. Disciplinary documentation and research investigations will be developed progressively.
