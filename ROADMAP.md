# Computational Science Foundations — Roadmap

Status: EDU-03.6 approved, 2026-12-01. Curriculum inventories and structurally validated prerequisite relationships accepted as the initial educational baseline. Pedagogical sufficiency and minimum competency requirements remain subject to evidence-driven reassessment. No competencies awarded.

## Purpose and progression

Independent interdisciplinary education in mathematics, computer science, AI, numerical methods, physics, biology and scientific methodology. Prepare for systems biology and independent research; CBE and TesLab are applications, not the sole purpose. Preserve BrainIAc historical evidence.

Stages: S0 foundational consolidation; S1 core foundations; S2 computational modelling; S3 complex systems; S4 advanced specialization; S5 independent research. Stages are descriptive, not strict chronological gates. L1 understanding; L2 formal reasoning; L3 implementation/verification; L4 controlled investigation; L5 scientific autonomy. For non-computational topics use appropriate independent application instead of artificial coding requirements.

Prerequisites below are proposed minimum competencies (L2 unless explicitly L3). They are not claims of mastery. A diagnostic may demonstrate a prerequisite without repeating instruction. Advanced modules are elective unless required by a selected pathway. S0–S1 form the default foundation, S2–S3 are selected by learning objectives; S4–S5 are specialization/research. A stage may contain prerequisites from a later stage: e.g. discrete mathematics MAT-041 is introduced early for probability. No global stage-completion requirement. MAT-001 includes proof techniques; introductory combinatorics precedes probability. PHY-028 introductory diffusion precedes advanced PDE modelling. Cross-disciplinary ownership: MAT theory, NUM approximation, CS execution, PHY physical laws, BIO biological mechanisms, AI learning, SCI research application. Do not duplicate canonical lessons.

Each module's objective is to demonstrate its named subject at its target level; detailed measurable objectives, assessment tasks and deliverables are defined before instruction/assessment. Default evidence: L3 independent application/verification, L4 controlled investigation, L5 independent research report. All statuses initially not assessed; historical exposure and completed guided exercises are separate. A0–A1 independent assessment; A2–A4 guided learning. See [LEARNING_PROTOCOL.md](LEARNING_PROTOCOL.md) for LP-001–016 and E1–E5 evidence requirements.

## Initial execution sequence

Finish Exercise 2 (paired noise assertions, comparative plot, parameter distortion, summary and commit); Exercises 3–4 held-out evaluation and diabetes regression; Exercise 5 optional optimization. These are guided entry activities, not exemptions from formal prerequisites. In parallel diagnose algebra, functions, units, vectors, probability, descriptive statistics and scientific programming. Then calculus/ODEs, numerical error and stability, RC/LIF, kinetics and molecular regulation, coupled systems and biological validation. Advanced paths selected by evidence and interests.

## Module inventory



### MAT

| ID | Stage | Module | Target | Minimum prerequisites |
|---|---|---|---|---|
| MAT-001 | S0 | Notation and logic | L3 | None |
| MAT-002 | S0 | Numbers, algebra and equations | L3 | MAT-001:L2 |
| MAT-003 | S0 | Functions and graphs | L4 | MAT-002:L2 |
| MAT-004 | S0 | Exponentials and logarithms | L4 | MAT-003:L2 |
| MAT-005 | S0 | Trigonometry and complex numbers | L3 | MAT-002:L2 |
| MAT-006 | S0 | Units and dimensional analysis | L4 | MAT-002:L2 |
| MAT-007 | S1 | Vectors | L4 | MAT-002:L2 |
| MAT-008 | S1 | Matrices and linear systems | L4 | MAT-007:L2 |
| MAT-009 | S1 | Vector spaces and linear transformations | L3 | MAT-008:L2 |
| MAT-010 | S1 | Eigenvalues and eigenvectors | L4 | MAT-009:L2 |
| MAT-011 | S1 | Sequences, limits and continuity | L3 | MAT-003:L2 |
| MAT-012 | S1 | Differential calculus | L4 | MAT-011:L2 |
| MAT-013 | S1 | Integral calculus | L4 | MAT-012:L2 |
| MAT-014 | S1 | Probability | L4 | MAT-002:L2, MAT-041:L2 |
| MAT-015 | S1 | Random variables and distributions | L4 | MAT-014:L2 |
| MAT-016 | S1 | Expectation, variance and covariance | L4 | MAT-015:L2 |
| MAT-017 | S1 | Descriptive statistics | L4 | MAT-002:L2 |
| MAT-018 | S1 | Sampling and sampling distributions | L4 | MAT-016:L2, MAT-017:L2 |
| MAT-019 | S2 | Inner products, norms and orthogonality | L4 | MAT-009:L2 |
| MAT-020 | S2 | LU, QR and SVD | L4 | MAT-008:L2, MAT-019:L2 |
| MAT-021 | S2 | Multivariable calculus | L4 | MAT-012:L2, MAT-007:L2 |
| MAT-022 | S2 | Gradients, Jacobians and Hessians | L4 | MAT-021:L2 |
| MAT-023 | S2 | Taylor and local approximations | L4 | MAT-012:L2 |
| MAT-024 | S2 | First-order ODEs | L4 | MAT-012:L2, MAT-013:L2 |
| MAT-025 | S2 | Higher-order ODEs | L4 | MAT-024:L2 |
| MAT-026 | S2 | Systems of ODEs | L4 | MAT-024:L2, MAT-008:L2 |
| MAT-027 | S2 | Optimization | L4 | MAT-022:L2 |
| MAT-028 | S2 | Parameter estimation | L4 | MAT-027:L2, MAT-016:L2 |
| MAT-029 | S2 | Confidence intervals and hypothesis tests | L4 | MAT-018:L2 |
| MAT-030 | S2 | Statistical regression and inference | L4 | MAT-028:L2, MAT-029:L2 |
| MAT-031 | S2 | Bayesian probability and inference | L4 | MAT-014:L2, MAT-015:L2 |
| MAT-032 | S2 | Monte Carlo | L4 | MAT-016:L2 |
| MAT-033 | S3 | Phase spaces and equilibria | L4 | MAT-026:L2 |
| MAT-034 | S3 | Linearization and stability | L4 | MAT-033:L2, MAT-022:L2, MAT-010:L2 |
| MAT-035 | S3 | Nonlinear dynamics | L4 | MAT-034:L2 |
| MAT-036 | S3 | Bifurcation | L4 | MAT-035:L2 |
| MAT-037 | S3 | Chaos and sensitivity to initial conditions | L4 | MAT-035:L2 |
| MAT-038 | S3 | Fourier analysis | L4 | MAT-013:L2, MAT-005:L2 |
| MAT-039 | S3 | Laplace transforms | L4 | MAT-013:L2, MAT-024:L2 |
| MAT-040 | S3 | PDEs | L3 | MAT-021:L2, MAT-025:L2 |
| MAT-041 | S3 | Discrete mathematics and combinatorics | L3 | MAT-001:L2 |
| MAT-042 | S3 | Graph and network mathematics | L4 | MAT-041:L2, MAT-008:L2 |
| MAT-043 | S3 | Stochastic processes | L4 | MAT-015:L2, MAT-016:L2 |
| MAT-044 | S3 | Markov chains and processes | L4 | MAT-043:L2 |
| MAT-045 | S3 | Time series | L4 | MAT-043:L2, MAT-017:L2 |
| MAT-046 | S3 | Multivariate statistics | L4 | MAT-019:L2, MAT-016:L2 |
| MAT-047 | S4 | Real analysis and convergence | L3 | MAT-011:L2, MAT-001:L2 |
| MAT-048 | S4 | Measure theory | L3 | MAT-047:L2, MAT-014:L2 |
| MAT-049 | S4 | Information theory | L4 | MAT-016:L2, MAT-004:L2 |
| MAT-050 | S4 | Stochastic differential equations | L4 | MAT-043:L2, MAT-024:L2, MAT-048:L2 |
| MAT-051 | S4 | Fokker–Planck and master equations | L3 | MAT-050:L2, MAT-040:L2 |
| MAT-052 | S4 | Perturbation methods | L4 | MAT-023:L2, MAT-026:L2 |
| MAT-053 | S4 | Timescale separation and singular perturbations | L4 | MAT-052:L2, MAT-034:L2 |
| MAT-054 | S4 | Multiscale analysis | L4 | MAT-053:L2, MAT-040:L2 |
| MAT-055 | S4 | Inverse problems | L4 | MAT-028:L2, MAT-026:L2 |
| MAT-056 | S4 | Structural and practical identifiability | L4 | MAT-055:L2 |
| MAT-057 | S4 | Local and global sensitivity | L4 | MAT-022:L2, MAT-028:L2 |
| MAT-058 | S4 | Uncertainty quantification | L4 | MAT-032:L2, MAT-057:L2 |
| MAT-059 | S4 | Calculus of variations | L3 | MAT-021:L2, MAT-013:L2 |
| MAT-060 | S4 | Optimal control | L3 | MAT-059:L2, MAT-026:L2 |
| MAT-061 | S5 | Model formulation | L5 | MAT-026:L2, MAT-034:L2 |
| MAT-062 | S5 | Analytical investigation | L5 | MAT-061:L2, MAT-047:L2 |
| MAT-063 | S5 | Model reduction and approximation | L5 | MAT-052:L2, MAT-061:L2 |
| MAT-064 | S5 | Model comparison and selection | L5 | MAT-030:L2, MAT-056:L2 |
| MAT-065 | S5 | Critical mathematical literature | L5 | MAT-047:L2, SCI-009:L2 |
| MAT-066 | S5 | Independent mathematical investigation | L5 | MAT-061:L3, MAT-062:L3, MAT-065:L3, SCI-045:L2 |

### CS

| ID | Stage | Module | Target | Minimum prerequisites |
|---|---|---|---|---|
| CS-001 | S0 | Computational thinking and problem decomposition | L3 | None |
| CS-002 | S0 | Programming fundamentals | L3 | CS-001:L2 |
| CS-003 | S0 | Data types and binary representation | L4 | CS-002:L2 |
| CS-004 | S0 | Control flow and functions | L3 | CS-002:L2 |
| CS-005 | S0 | Memory, pointers and references | L4 | CS-003:L2, CS-004:L2 |
| CS-006 | S0 | Linux and development environments | L3 | CS-001:L2 |
| CS-007 | S0 | Git and version control | L3 | CS-006:L2 |
| CS-008 | S0 | Debugging fundamentals | L4 | CS-004:L2, CS-006:L2 |
| CS-009 | S1 | Discrete mathematics for computing | L3 | MAT-041:L2 |
| CS-010 | S1 | Algorithmic complexity and asymptotic analysis | L4 | MAT-001:L2, MAT-002:L2, CS-002:L2 |
| CS-011 | S1 | Arrays and contiguous memory | L4 | CS-005:L2 |
| CS-012 | S1 | Linked structures, stacks and queues | L4 | CS-011:L2 |
| CS-013 | S1 | Hash tables | L4 | CS-011:L2, CS-009:L2 |
| CS-014 | S1 | Trees and hierarchical structures | L4 | CS-012:L2 |
| CS-015 | S1 | Graph representations and algorithms | L4 | CS-009:L2, CS-011:L2, CS-014:L2 |
| CS-016 | S1 | Searching and sorting algorithms | L4 | CS-010:L2, CS-011:L2 |
| CS-017 | S1 | Recursion and dynamic programming | L4 | CS-010:L2, CS-004:L2 |
| CS-018 | S1 | Computer architecture | L4 | CS-003:L2 |
| CS-019 | S1 | Memory hierarchy and caching | L4 | CS-018:L2, CS-005:L2 |
| CS-020 | S1 | Operating systems and process management | L3 | CS-018:L2, CS-006:L2 |
| CS-021 | S1 | Compilation, linking and object files | L4 | CS-004:L2, CS-006:L2, CS-018:L2 |
| CS-022 | S1 | Static and dynamic libraries | L4 | CS-021:L2 |
| CS-023 | S2 | Scientific programming in Python | L4 | CS-004:L2, CS-006:L2 |
| CS-024 | S2 | Scientific programming in C | L4 | CS-005:L2, CS-021:L2 |
| CS-025 | S2 | Modern C++ and resource management | L4 | CS-024:L2 |
| CS-026 | S2 | Modular software architecture | L4 | CS-004:L2, CS-007:L2 |
| CS-027 | S2 | Build systems and target dependencies | L4 | CS-021:L2, CS-022:L2 |
| CS-028 | S2 | Software contracts and invariants | L4 | CS-026:L2 |
| CS-029 | S2 | Unit, integration and property-based testing | L4 | CS-008:L2, CS-028:L2 |
| CS-030 | S2 | Memory ownership and object lifecycles | L4 | CS-005:L2, CS-024:L2 |
| CS-031 | S2 | Data alignment, padding and binary layouts | L4 | CS-003:L2, CS-018:L2, CS-030:L2 |
| CS-032 | S2 | APIs, ABIs and calling conventions | L4 | CS-021:L2, CS-022:L2, CS-030:L2, CS-031:L2 |
| CS-033 | S2 | Symbol visibility and shared-library exports | L4 | CS-032:L2 |
| CS-034 | S2 | Foreign Function Interfaces | L4 | CS-032:L3, CS-033:L3, CS-023:L2 |
| CS-035 | S2 | Library versioning and binary compatibility | L4 | CS-032:L3, CS-033:L2, CS-029:L3 |
| CS-036 | S2 | Scientific data formats and serialization | L4 | CS-003:L2, CS-023:L2 |
| CS-037 | S3 | Deterministic simulation architectures | L4 | CS-026:L2, CS-029:L2, CS-036:L2 |
| CS-038 | S3 | Event-driven and discrete-event simulation | L4 | CS-037:L2 |
| CS-039 | S3 | Parallel programming fundamentals | L4 | CS-018:L2, CS-019:L2 |
| CS-040 | S3 | Multithreading and synchronization | L4 | CS-039:L2, CS-020:L2 |
| CS-041 | S3 | Concurrent memory models | L4 | CS-040:L2 |
| CS-042 | S3 | SIMD and vectorized computation | L4 | CS-019:L2, CS-024:L2 |
| CS-043 | S3 | Data-oriented design | L4 | CS-019:L2, CS-030:L2 |
| CS-044 | S3 | Profiling and performance analysis | L4 | CS-019:L2, CS-029:L2 |
| CS-045 | S3 | Sparse and dense computational structures | L4 | CS-011:L2, MAT-008:L2 |
| CS-046 | S3 | GPU computing fundamentals | L4 | CS-039:L2, CS-042:L2 |
| CS-047 | S3 | Scientific visualization | L4 | CS-023:L2, CS-036:L2 |
| CS-048 | S3 | Distributed computing | L3 | CS-039:L2, CS-020:L2 |
| CS-049 | S4 | High-performance scientific computing | L4 | CS-040:L2, CS-042:L2, CS-044:L2 |
| CS-050 | S4 | Heterogeneous CPU/GPU architectures | L4 | CS-046:L2, CS-049:L2 |
| CS-051 | S4 | Parallel numerical algorithms | L4 | CS-049:L2, CS-045:L2, NUM-015:L2 |
| CS-052 | S4 | Multiscale simulation scheduling | L4 | CS-037:L2, CS-038:L2, NUM-038:L2 |
| CS-053 | S4 | Formal methods and program verification | L3 | CS-028:L2, CS-009:L2 |
| CS-054 | S4 | Computability and computational complexity theory | L3 | CS-010:L2, CS-009:L2 |
| CS-055 | S4 | Reproducible cross-platform scientific execution | L4 | CS-035:L2, CS-037:L2, CS-029:L2 |
| CS-056 | S4 | Long-term scientific software architecture | L4 | CS-026:L2, CS-035:L2, CS-055:L2 |
| CS-057 | S5 | Independent algorithm design | L5 | CS-010:L2, CS-029:L2 |
| CS-058 | S5 | Scientific software architecture evaluation | L5 | CS-056:L2 |
| CS-059 | S5 | Computational performance research | L5 | CS-044:L2, CS-049:L2 |
| CS-060 | S5 | Independent scientific computing project | L5 | CS-057:L3, CS-058:L3, SCI-045:L2 |

### AI

| ID | Stage | Module | Target | Minimum prerequisites |
|---|---|---|---|---|
| AI-001 | S0 | Foundations and taxonomy of artificial intelligence | L3 | None |
| AI-002 | S0 | Learning problems and task formulation | L4 | AI-001:L2 |
| AI-003 | S0 | Features, targets and representations | L4 | AI-002:L2 |
| AI-004 | S0 | Datasets and data preprocessing | L4 | AI-003:L2, CS-023:L2 |
| AI-005 | S0 | Loss functions and evaluation metrics | L4 | AI-003:L2, MAT-017:L2 |
| AI-006 | S0 | Baselines and experimental comparisons | L4 | AI-005:L2 |
| AI-007 | S1 | Simple linear regression | L4 | MAT-003:L2, MAT-017:L2, AI-003:L2, AI-005:L2 |
| AI-008 | S1 | Multiple linear regression | L4 | AI-007:L2, MAT-008:L2 |
| AI-009 | S1 | Polynomial regression | L4 | AI-007:L2 |
| AI-010 | S1 | Logistic regression | L4 | AI-007:L2, MAT-004:L2 |
| AI-011 | S1 | Training, validation and testing | L4 | AI-004:L2, AI-006:L2 |
| AI-012 | S1 | Generalization and overfitting | L4 | AI-011:L2 |
| AI-013 | S1 | Bias–variance trade-off | L4 | AI-012:L2, MAT-016:L2 |
| AI-014 | S1 | Regularization | L4 | AI-008:L2, AI-012:L2 |
| AI-015 | S1 | Cross-validation and model selection | L4 | AI-011:L2, AI-012:L2 |
| AI-016 | S1 | Gradient descent and optimization | L4 | MAT-012:L2, MAT-027:L2 |
| AI-017 | S1 | Nearest-neighbour methods | L4 | AI-003:L2, MAT-007:L2 |
| AI-018 | S1 | Decision trees | L4 | AI-003:L2, CS-014:L2 |
| AI-019 | S1 | Ensemble methods | L4 | AI-018:L2, AI-012:L2 |
| AI-020 | S1 | Support vector machines | L4 | AI-010:L2, MAT-019:L2 |
| AI-021 | S1 | Clustering | L4 | AI-017:L2 |
| AI-022 | S1 | Principal component analysis | L4 | MAT-010:L2, MAT-019:L2, MAT-020:L2 |
| AI-023 | S2 | Statistical learning theory | L4 | AI-013:L2, MAT-029:L2 |
| AI-024 | S2 | Perceptrons and artificial neurons | L4 | AI-003:L2, MAT-007:L2 |
| AI-025 | S2 | Activation functions | L4 | AI-024:L2 |
| AI-026 | S2 | Multilayer perceptrons | L4 | AI-024:L2, AI-025:L2 |
| AI-027 | S2 | Backpropagation | L4 | MAT-021:L2, MAT-022:L2, AI-026:L3 |
| AI-028 | S2 | Automatic differentiation | L4 | AI-027:L2 |
| AI-029 | S2 | Stochastic and adaptive optimization | L4 | AI-016:L2, AI-027:L2 |
| AI-030 | S2 | Weight initialization and normalization | L4 | AI-026:L2, AI-029:L2 |
| AI-031 | S2 | Convolutional neural networks | L4 | AI-027:L2 |
| AI-032 | S2 | Recurrent neural networks | L4 | AI-026:L2 |
| AI-033 | S2 | Backpropagation through time | L4 | AI-027:L2, AI-032:L2 |
| AI-034 | S2 | Representation learning | L4 | AI-026:L2, AI-022:L2 |
| AI-035 | S2 | Autoencoders | L4 | AI-034:L2, AI-027:L2 |
| AI-036 | S2 | Attention mechanisms and transformers | L4 | AI-034:L2, AI-027:L2 |
| AI-037 | S3 | Probabilistic machine learning | L4 | MAT-031:L2, AI-023:L2 |
| AI-038 | S3 | Generative modelling | L4 | AI-037:L2, AI-035:L2 |
| AI-039 | S3 | Reinforcement learning foundations | L4 | MAT-016:L2, MAT-044:L2, AI-002:L2 |
| AI-040 | S3 | Value-based learning | L4 | AI-039:L2 |
| AI-041 | S3 | Policy-gradient methods | L4 | AI-039:L2, AI-016:L2 |
| AI-042 | S3 | Online and continual learning | L4 | AI-012:L2, AI-029:L2 |
| AI-043 | S3 | Hebbian learning | L4 | AI-024:L2 |
| AI-044 | S3 | Oja's learning rule | L4 | AI-043:L2, AI-022:L2 |
| AI-045 | S3 | Spiking neural computation | L4 | BIO-034:L2, NUM-027:L2 |
| AI-046 | S3 | Spike-based information encoding | L4 | AI-045:L2 |
| AI-047 | S3 | Spike-timing-dependent plasticity | L4 | AI-045:L2, BIO-036:L2 |
| AI-048 | S3 | Eligibility traces and EProp | L4 | AI-033:L2, AI-045:L2, AI-050:L2 |
| AI-049 | S3 | Surrogate-gradient learning | L4 | AI-045:L2, AI-027:L2 |
| AI-050 | S3 | Temporal credit assignment | L4 | AI-033:L2, AI-039:L2 |
| AI-051 | S4 | Learning-rule geometry | L4 | AI-043:L2, AI-044:L2, AI-048:L2, MAT-019:L2 |
| AI-052 | S4 | Computational expressiveness | L4 | AI-023:L2, AI-026:L2 |
| AI-053 | S4 | Robustness and distribution shift | L4 | AI-012:L2, AI-015:L2 |
| AI-054 | S4 | Catastrophic forgetting and adaptation | L4 | AI-042:L2, AI-053:L2 |
| AI-055 | S4 | Heterogeneous neural architectures | L4 | AI-045:L2, AI-026:L2 |
| AI-056 | S4 | Hybrid biological and artificial computation | L4 | AI-055:L2, AI-048:L2 |
| AI-057 | S4 | Computational efficiency of learning systems | L4 | CS-044:L2, AI-029:L2 |
| AI-058 | S4 | Interpretability and explainability | L4 | AI-034:L2, AI-053:L2 |
| AI-059 | S4 | AI safety and responsible development | L4 | AI-053:L2, SCI-016:L2 |
| AI-060 | S4 | Information processing beyond neural architectures | L4 | BIO-067:L2, AI-052:L2 |
| AI-061 | S5 | Comparative learning-mechanism research | L5 | AI-051:L2, AI-056:L2, SCI-018:L2 |
| AI-062 | S5 | Independent learning algorithm design | L5 | AI-029:L2, AI-051:L2 |
| AI-063 | S5 | Computational unit and architecture design | L5 | AI-052:L2, AI-055:L2 |
| AI-064 | S5 | Independent artificial intelligence investigation | L5 | AI-061:L3, SCI-045:L2 |

### NUM

| ID | Stage | Module | Target | Minimum prerequisites |
|---|---|---|---|---|
| NUM-001 | S0 | Exact and approximate computation | L3 | None |
| NUM-002 | S0 | Floating-point representation | L4 | NUM-001:L2, CS-003:L2 |
| NUM-003 | S0 | Rounding and truncation errors | L4 | NUM-002:L2 |
| NUM-004 | S0 | Absolute and relative error | L4 | NUM-003:L2 |
| NUM-005 | S0 | Numerical conditioning | L4 | NUM-004:L2, MAT-003:L2 |
| NUM-006 | S0 | Numerical stability and convergence concepts | L4 | NUM-004:L2, NUM-005:L2 |
| NUM-007 | S1 | Numerical differentiation | L4 | MAT-012:L2, NUM-003:L2 |
| NUM-008 | S1 | Finite-difference approximations | L4 | NUM-007:L2 |
| NUM-009 | S1 | Numerical quadrature | L4 | MAT-013:L2, NUM-004:L2 |
| NUM-010 | S1 | Interpolation | L4 | MAT-003:L2, NUM-004:L2 |
| NUM-011 | S1 | Scalar root-finding algorithms | L4 | MAT-003:L2, NUM-006:L2 |
| NUM-012 | S1 | Nonlinear equation systems | L4 | NUM-011:L2, MAT-022:L2 |
| NUM-013 | S1 | Numerical linear systems | L4 | MAT-008:L2, NUM-005:L2 |
| NUM-014 | S1 | Matrix factorization algorithms | L4 | NUM-013:L2, MAT-020:L2 |
| NUM-015 | S1 | Iterative linear solvers | L4 | NUM-013:L2, NUM-006:L2 |
| NUM-016 | S1 | Numerical eigenvalue problems | L4 | NUM-014:L2, MAT-010:L2 |
| NUM-017 | S2 | Initial-value problems | L4 | MAT-024:L2, NUM-006:L2 |
| NUM-018 | S2 | Explicit Euler integration | L4 | MAT-024:L2, NUM-008:L2, NUM-017:L2 |
| NUM-019 | S2 | Implicit Euler integration | L4 | NUM-018:L2, NUM-011:L2 |
| NUM-020 | S2 | Runge–Kutta methods | L4 | NUM-018:L3, MAT-023:L2 |
| NUM-021 | S2 | Multistep methods | L4 | NUM-020:L2 |
| NUM-022 | S2 | Local and global discretization errors | L4 | NUM-018:L2, NUM-020:L2 |
| NUM-023 | S2 | Convergence-order analysis | L4 | NUM-022:L2 |
| NUM-024 | S2 | Absolute stability regions | L4 | NUM-018:L2, NUM-019:L2 |
| NUM-025 | S2 | Adaptive timestep integration | L4 | NUM-020:L2, NUM-023:L2 |
| NUM-026 | S2 | Stiff differential equations | L4 | NUM-019:L2, NUM-024:L2, MAT-034:L2 |
| NUM-027 | S2 | Event detection and discontinuities | L4 | NUM-020:L2, NUM-011:L2 |
| NUM-028 | S2 | Numerical integration of coupled systems | L4 | NUM-020:L2, MAT-026:L2 |
| NUM-029 | S3 | Geometric and symplectic integration | L4 | NUM-028:L2, PHY-005:L2 |
| NUM-030 | S3 | Numerical optimization | L4 | MAT-027:L2, NUM-012:L2 |
| NUM-031 | S3 | Constrained optimization algorithms | L4 | NUM-030:L2 |
| NUM-032 | S3 | Monte Carlo numerical methods | L4 | MAT-032:L2, NUM-004:L2 |
| NUM-033 | S3 | Stochastic differential equation solvers | L4 | MAT-050:L2, NUM-020:L2, NUM-032:L2 |
| NUM-034 | S3 | Numerical partial differential equations | L4 | MAT-040:L2, NUM-008:L2, NUM-024:L2 |
| NUM-035 | S3 | Finite-volume methods | L3 | NUM-034:L2 |
| NUM-036 | S3 | Finite-element methods | L3 | NUM-034:L2 |
| NUM-037 | S3 | Reaction-diffusion solvers | L4 | NUM-034:L2, PHY-034:L2 |
| NUM-038 | S3 | Multirate and multiscale integration | L4 | MAT-053:L2, NUM-025:L2, NUM-028:L2 |
| NUM-039 | S4 | Numerical sensitivity analysis | L4 | MAT-057:L2, NUM-028:L2 |
| NUM-040 | S4 | Computational uncertainty propagation | L4 | MAT-058:L2, NUM-032:L2 |
| NUM-041 | S4 | Numerical inverse problems | L4 | MAT-055:L2, NUM-030:L2 |
| NUM-042 | S4 | Reduced-order modelling | L4 | MAT-054:L2, NUM-014:L2 |
| NUM-043 | S4 | Solver benchmarking and selection | L4 | NUM-023:L2, NUM-024:L2, NUM-025:L2 |
| NUM-044 | S4 | Parallel and high-performance numerical methods | L4 | NUM-015:L2, CS-049:L2 |
| NUM-045 | S5 | Independent numerical method formulation | L5 | NUM-023:L2, NUM-024:L2 |
| NUM-046 | S5 | Numerical verification and error characterization | L5 | NUM-043:L2 |
| NUM-047 | S5 | Comparative solver investigation | L5 | NUM-043:L2, SCI-018:L2 |
| NUM-048 | S5 | Independent numerical research project | L5 | NUM-045:L3, NUM-046:L3, NUM-047:L3, SCI-045:L2 |

### PHY

| ID | Stage | Module | Target | Minimum prerequisites |
|---|---|---|---|---|
| PHY-001 | S0 | Physical quantities and measurement | L4 | None |
| PHY-002 | S0 | SI units and dimensional consistency | L4 | PHY-001:L2, MAT-006:L2 |
| PHY-003 | S0 | Reference frames and physical coordinates | L3 | PHY-002:L2, MAT-007:L2 |
| PHY-004 | S0 | Physical fields and interactions | L3 | PHY-003:L2 |
| PHY-005 | S0 | Conservation principles | L4 | PHY-002:L2 |
| PHY-006 | S0 | Physical modelling and idealization | L4 | PHY-001:L2, PHY-005:L2 |
| PHY-007 | S1 | Kinematics | L4 | PHY-003:L2, MAT-012:L2 |
| PHY-008 | S1 | Newtonian mechanics | L4 | PHY-007:L2 |
| PHY-009 | S1 | Work, energy and power | L4 | PHY-008:L2, MAT-013:L2 |
| PHY-010 | S1 | Momentum and collisions | L4 | PHY-008:L2, PHY-005:L2 |
| PHY-011 | S1 | Rotational dynamics | L4 | PHY-010:L2 |
| PHY-012 | S1 | Gravitation | L3 | PHY-008:L2 |
| PHY-013 | S1 | Harmonic oscillations | L4 | MAT-005:L2, MAT-025:L2, PHY-008:L2 |
| PHY-014 | S1 | Damped and driven oscillations | L4 | PHY-013:L2 |
| PHY-015 | S1 | Mechanical waves | L4 | PHY-013:L2 |
| PHY-016 | S1 | Electrostatics | L4 | PHY-004:L2 |
| PHY-017 | S1 | Electric potential and capacitance | L4 | PHY-016:L2 |
| PHY-018 | S1 | Electric current and resistance | L4 | PHY-017:L2 |
| PHY-019 | S1 | Electrical circuit theory | L4 | PHY-018:L2 |
| PHY-020 | S1 | Magnetic fields and induction | L4 | PHY-016:L2, PHY-018:L2 |
| PHY-021 | S2 | Coupled oscillators and normal modes | L4 | MAT-010:L2, MAT-026:L2, PHY-013:L2 |
| PHY-022 | S2 | Resonance and frequency response | L4 | PHY-014:L2, PHY-021:L2 |
| PHY-023 | S2 | RLC circuits and transient dynamics | L4 | PHY-019:L2, PHY-020:L2, MAT-025:L2 |
| PHY-024 | S2 | Coupled electromagnetic circuits | L4 | PHY-023:L2, PHY-021:L2 |
| PHY-025 | S2 | Maxwell's equations | L4 | PHY-020:L2, MAT-021:L2 |
| PHY-026 | S2 | Electromagnetic waves | L4 | PHY-025:L2, PHY-015:L2 |
| PHY-027 | S2 | Fluid mechanics | L4 | PHY-008:L2, PHY-005:L2 |
| PHY-028 | S2 | Diffusion and Brownian motion | L4 | MAT-012:L2, MAT-016:L2 |
| PHY-029 | S2 | Heat transfer | L4 | PHY-028:L2, PHY-009:L2 |
| PHY-030 | S2 | Thermodynamic state variables | L4 | PHY-002:L2, PHY-009:L2 |
| PHY-031 | S2 | Laws of thermodynamics | L4 | PHY-030:L2, PHY-005:L2 |
| PHY-032 | S2 | Entropy and free energy | L4 | PHY-030:L2, PHY-031:L2 |
| PHY-033 | S2 | Chemical potential | L4 | PHY-032:L2 |
| PHY-034 | S2 | Chemical reaction kinetics | L4 | MAT-024:L2, PHY-033:L2 |
| PHY-035 | S3 | Statistical mechanics foundations | L4 | MAT-014:L2, MAT-015:L2, MAT-016:L2, PHY-031:L2 |
| PHY-036 | S3 | Statistical ensembles and partition functions | L4 | PHY-035:L2 |
| PHY-037 | S3 | Equilibrium and nonequilibrium thermodynamics | L4 | PHY-032:L2, PHY-036:L2 |
| PHY-038 | S3 | Transport phenomena | L4 | PHY-027:L2, PHY-028:L2, PHY-037:L2 |
| PHY-039 | S3 | Electrochemical equilibrium | L4 | PHY-017:L2, PHY-032:L2, PHY-033:L2 |
| PHY-040 | S3 | Electrodiffusion and ionic transport | L4 | PHY-039:L2, PHY-038:L2 |
| PHY-041 | S3 | Nonlinear physical dynamics | L4 | MAT-035:L2, PHY-014:L2 |
| PHY-042 | S3 | Physical bifurcations and instabilities | L4 | PHY-041:L2, MAT-036:L2 |
| PHY-043 | S3 | Synchronization and collective oscillations | L4 | PHY-041:L2, PHY-021:L2 |
| PHY-044 | S3 | Feedback and physical control systems | L4 | PHY-041:L2, MAT-034:L2 |
| PHY-045 | S3 | Continuum mechanics | L3 | PHY-027:L2, MAT-040:L2 |
| PHY-046 | S3 | Soft matter physics | L4 | PHY-038:L2, PHY-036:L2 |
| PHY-047 | S4 | Quantum mechanics foundations | L3 | MAT-005:L2, MAT-009:L2 |
| PHY-048 | S4 | Atomic and molecular physics | L3 | PHY-047:L2 |
| PHY-049 | S4 | Molecular interactions and energy landscapes | L4 | PHY-048:L2, PHY-032:L2 |
| PHY-050 | S4 | Molecular dynamics | L4 | PHY-049:L2, NUM-029:L2 |
| PHY-051 | S4 | Stochastic thermodynamics | L4 | PHY-037:L2, MAT-043:L2 |
| PHY-052 | S4 | Active matter and living systems | L4 | PHY-046:L2, PHY-037:L2 |
| PHY-053 | S4 | Multiscale physical modelling | L4 | MAT-054:L2, PHY-038:L2, NUM-038:L2 |
| PHY-054 | S4 | Physical information processing | L4 | MAT-049:L2, PHY-037:L2 |
| PHY-055 | S4 | Relativity foundations | L3 | PHY-008:L2, MAT-005:L2 |
| PHY-056 | S4 | Computational biophysics | L4 | PHY-039:L2, PHY-049:L2, NUM-028:L2 |
| PHY-057 | S5 | Independent physical model formulation | L5 | PHY-006:L2, PHY-034:L2 |
| PHY-058 | S5 | Physical model calibration and validation | L5 | PHY-057:L2, SCI-022:L2 |
| PHY-059 | S5 | Critical investigation of physical mechanisms | L5 | PHY-058:L2, SCI-009:L2 |
| PHY-060 | S5 | Independent computational physics research | L5 | PHY-057:L3, PHY-058:L3, PHY-059:L3, SCI-045:L2 |

### BIO

| ID | Stage | Module | Target | Minimum prerequisites |
|---|---|---|---|---|
| BIO-001 | S0 | Biological organization | L3 | None |
| BIO-002 | S0 | Chemistry and chemical bonds | L4 | BIO-001:L2 |
| BIO-003 | S0 | Water, pH and buffers | L4 | BIO-002:L2 |
| BIO-004 | S0 | Carbohydrates, lipids and amino acids | L4 | BIO-002:L2 |
| BIO-005 | S0 | Nucleic acids and proteins | L4 | BIO-004:L2 |
| BIO-006 | S0 | Prokaryotic and eukaryotic cells | L3 | BIO-001:L2 |
| BIO-007 | S0 | Organelles | L3 | BIO-006:L2 |
| BIO-008 | S0 | Membranes | L4 | BIO-004:L2, BIO-006:L2 |
| BIO-009 | S1 | Genome organization | L4 | BIO-005:L2 |
| BIO-010 | S1 | DNA replication | L4 | BIO-009:L2 |
| BIO-011 | S1 | Transcription | L4 | BIO-009:L2 |
| BIO-012 | S1 | RNA processing | L4 | BIO-011:L2 |
| BIO-013 | S1 | Alternative splicing | L4 | BIO-012:L2 |
| BIO-014 | S1 | Translation | L4 | BIO-012:L2, BIO-005:L2 |
| BIO-015 | S1 | Protein structure and function | L4 | BIO-014:L2 |
| BIO-016 | S1 | Enzymes | L4 | BIO-015:L2 |
| BIO-017 | S1 | Metabolism | L4 | BIO-016:L2 |
| BIO-018 | S1 | Glycolysis and TCA cycle | L4 | BIO-017:L2 |
| BIO-019 | S1 | Oxidative phosphorylation and ATP | L4 | BIO-018:L2, BIO-008:L2 |
| BIO-020 | S1 | Membrane transport | L4 | BIO-008:L2, BIO-003:L2 |
| BIO-021 | S1 | Receptors and signalling | L4 | BIO-020:L2, BIO-015:L2 |
| BIO-022 | S1 | Gene regulation | L4 | BIO-011:L2, BIO-021:L2 |
| BIO-023 | S1 | Cell cycle | L3 | BIO-010:L2, BIO-022:L2 |
| BIO-024 | S1 | Genetics | L4 | BIO-009:L2, BIO-010:L2 |
| BIO-025 | S2 | Reaction networks | L4 | BIO-016:L2, PHY-034:L2 |
| BIO-026 | S2 | Enzyme kinetics | L4 | BIO-016:L2, PHY-034:L2, MAT-024:L2 |
| BIO-027 | S2 | Gene regulatory networks | L4 | BIO-022:L2, BIO-025:L2, MAT-026:L2 |
| BIO-028 | S2 | Stochastic gene expression | L4 | BIO-027:L2, MAT-043:L2, MAT-044:L2 |
| BIO-029 | S2 | Protein turnover | L4 | BIO-015:L2, BIO-025:L2 |
| BIO-030 | S2 | Metabolic networks | L4 | BIO-018:L2, BIO-019:L2, BIO-025:L2 |
| BIO-031 | S2 | Homeostasis | L4 | BIO-021:L2, BIO-030:L2 |
| BIO-032 | S2 | Electrochemical membrane dynamics | L4 | BIO-020:L2, PHY-039:L2, PHY-040:L2 |
| BIO-033 | S2 | Electrophysiology | L4 | BIO-032:L2 |
| BIO-034 | S2 | Action potentials and ion channels | L4 | BIO-033:L2, NUM-020:L3, NUM-027:L3 |
| BIO-035 | S2 | Synaptic transmission | L4 | BIO-034:L2, BIO-021:L2 |
| BIO-036 | S2 | Synaptic plasticity | L4 | BIO-035:L2 |
| BIO-037 | S2 | Neural circuits | L4 | BIO-035:L2 |
| BIO-038 | S2 | Intercellular signalling | L4 | BIO-021:L2 |
| BIO-039 | S2 | Extracellular vesicles | L4 | BIO-038:L2, PHY-028:L2, BIO-008:L2 |
| BIO-040 | S2 | Spatial cellular environments | L4 | BIO-038:L2, PHY-028:L2 |
| BIO-041 | S3 | Differentiation and development | L4 | BIO-022:L2, BIO-023:L2 |
| BIO-042 | S3 | Epigenetics | L4 | BIO-022:L2, BIO-024:L2 |
| BIO-043 | S3 | Adhesion and tissue organization | L4 | BIO-041:L2, BIO-008:L2 |
| BIO-044 | S3 | Glial biology | L4 | BIO-033:L2, BIO-038:L2 |
| BIO-045 | S3 | Sensory and motor systems | L3 | BIO-037:L2 |
| BIO-046 | S3 | Neuroanatomy | L3 | BIO-037:L2 |
| BIO-047 | S3 | Neuroendocrine regulation | L4 | BIO-038:L2, BIO-045:L2 |
| BIO-048 | S3 | Cardiovascular and respiratory physiology | L4 | BIO-043:L2, BIO-031:L2 |
| BIO-049 | S3 | Renal physiology | L4 | BIO-048:L2, BIO-020:L2 |
| BIO-050 | S3 | Digestive physiology and metabolism | L4 | BIO-017:L2, BIO-043:L2 |
| BIO-051 | S3 | Immune systems | L4 | BIO-038:L2, BIO-043:L2 |
| BIO-052 | S3 | Musculoskeletal systems | L3 | BIO-043:L2 |
| BIO-053 | S3 | Multiorgan homeostasis | L4 | BIO-047:L2, BIO-048:L2, BIO-049:L2, BIO-050:L2, BIO-051:L2 |
| BIO-054 | S3 | Evolution | L4 | BIO-024:L2 |
| BIO-055 | S4 | Bioinformatics and sequence analysis | L4 | BIO-009:L2, CS-023:L2 |
| BIO-056 | S4 | Genomics and transcriptomics | L4 | BIO-055:L2, BIO-011:L2 |
| BIO-057 | S4 | Proteomics and metabolomics | L4 | BIO-055:L2, BIO-015:L2, BIO-030:L2 |
| BIO-058 | S4 | Biological network analysis | L4 | BIO-027:L2, MAT-042:L2 |
| BIO-059 | S4 | Systems biology | L4 | BIO-027:L2, BIO-030:L2, BIO-058:L2 |
| BIO-060 | S4 | Computational biophysics | L4 | BIO-032:L2, PHY-056:L2 |
| BIO-061 | S4 | Aging | L4 | BIO-031:L2, BIO-029:L2, BIO-054:L2 |
| BIO-062 | S4 | Cancer | L4 | BIO-023:L2, BIO-027:L2 |
| BIO-063 | S4 | Developmental systems biology | L4 | BIO-041:L2, BIO-059:L2 |
| BIO-064 | S4 | Evolutionary systems biology | L4 | BIO-054:L2, BIO-059:L2 |
| BIO-065 | S4 | Multiscale physiology | L4 | BIO-053:L2, BIO-059:L2, MAT-054:L2, NUM-038:L2 |
| BIO-066 | S4 | Cognitive neuroscience | L4 | BIO-045:L2, BIO-046:L2 |
| BIO-067 | S4 | Biological information processing | L4 | BIO-038:L2, BIO-059:L2, MAT-049:L2 |
| BIO-068 | S4 | Consciousness research | L3 | BIO-066:L2, BIO-067:L2, SCI-016:L2 |
| BIO-069 | S5 | Biological model formulation | L5 | BIO-059:L2, SCI-007:L2 |
| BIO-070 | S5 | Calibration and validation | L5 | BIO-069:L2, SCI-022:L2 |
| BIO-071 | S5 | Critical biological literature | L5 | BIO-069:L2, SCI-009:L2 |
| BIO-072 | S5 | Independent biological investigation | L5 | BIO-069:L3, BIO-070:L3, BIO-071:L3, SCI-045:L2 |

### SCI

| ID | Stage | Module | Target | Minimum prerequisites |
|---|---|---|---|---|
| SCI-001 | S0 | Scientific knowledge and epistemology | L3 | None |
| SCI-002 | S0 | Deductive, inductive and abductive reasoning | L4 | SCI-001:L2 |
| SCI-003 | S0 | Scientific hypotheses and theories | L4 | SCI-002:L2 |
| SCI-004 | S0 | Falsifiability and empirical evidence | L4 | SCI-003:L2 |
| SCI-005 | S0 | Observation, interpretation and explanation | L4 | SCI-002:L2 |
| SCI-006 | S0 | Measurement and operational definitions | L4 | SCI-005:L2 |
| SCI-007 | S1 | Research question formulation | L4 | SCI-003:L2, SCI-006:L2 |
| SCI-008 | S1 | Scientific literature search | L4 | SCI-007:L2 |
| SCI-009 | S1 | Critical reading of scientific publications | L4 | SCI-008:L2 |
| SCI-010 | S1 | Experimental variables and controls | L4 | SCI-006:L2, SCI-007:L2 |
| SCI-011 | S1 | Confounding variables and bias | L4 | SCI-010:L2 |
| SCI-012 | S1 | Randomization and experimental independence | L4 | SCI-011:L2, MAT-014:L2 |
| SCI-013 | S1 | Exploratory and confirmatory research | L4 | SCI-007:L2, SCI-011:L2 |
| SCI-014 | S1 | Preregistration and evidence plans | L4 | SCI-013:L2 |
| SCI-015 | S1 | Measurement reliability and validity | L4 | SCI-006:L2, SCI-010:L2 |
| SCI-016 | S1 | Research ethics and scientific integrity | L4 | SCI-001:L2 |
| SCI-017 | S2 | Computational experimental design | L4 | SCI-010:L2, SCI-012:L2, CS-023:L2 |
| SCI-018 | S2 | Controlled comparisons and baselines | L4 | SCI-017:L2 |
| SCI-019 | S2 | Ablation and intervention studies | L4 | SCI-018:L2 |
| SCI-020 | S2 | Parameter sweeps and factorial designs | L4 | SCI-017:L2, MAT-041:L2 |
| SCI-021 | S2 | Software and mathematical verification | L4 | CS-029:L2, NUM-004:L2 |
| SCI-022 | S2 | Scientific model validation | L4 | SCI-021:L2, SCI-015:L2 |
| SCI-023 | S2 | Reproducible computational environments | L4 | CS-007:L2, CS-006:L2 |
| SCI-024 | S2 | Data provenance and artifact management | L4 | SCI-023:L2, CS-036:L2 |
| SCI-025 | S2 | Statistical inference in experiments | L4 | MAT-029:L2, SCI-017:L2 |
| SCI-026 | S2 | Effect sizes and confidence intervals | L4 | SCI-025:L2 |
| SCI-027 | S2 | Statistical power and sample-size planning | L4 | SCI-026:L2 |
| SCI-028 | S2 | Scientific visualization and data interpretation | L4 | SCI-025:L2, CS-047:L2 |
| SCI-029 | S3 | Multiple comparisons and false discoveries | L4 | SCI-025:L2 |
| SCI-030 | S3 | Sensitivity analysis | L4 | MAT-057:L2, SCI-020:L2 |
| SCI-031 | S3 | Uncertainty quantification | L4 | MAT-058:L2, SCI-030:L2 |
| SCI-032 | S3 | Structural and practical identifiability | L4 | MAT-056:L2, SCI-022:L2 |
| SCI-033 | S3 | Model calibration and parameter estimation | L4 | MAT-028:L2, SCI-032:L2 |
| SCI-034 | S3 | Model comparison and selection | L4 | SCI-033:L2, SCI-025:L2 |
| SCI-035 | S3 | Causal inference | L4 | SCI-019:L2, SCI-011:L2, SCI-025:L2 |
| SCI-036 | S3 | Robustness and external validity | L4 | SCI-018:L2, SCI-025:L2 |
| SCI-037 | S3 | Reproduction and independent replication | L4 | SCI-024:L2, SCI-022:L2 |
| SCI-038 | S3 | Negative results and protocol amendments | L4 | SCI-014:L2, SCI-024:L2 |
| SCI-039 | S4 | Bayesian experimental reasoning | L4 | MAT-031:L2, SCI-025:L2 |
| SCI-040 | S4 | Hierarchical and multilevel experimental designs | L4 | SCI-027:L2, SCI-039:L2 |
| SCI-041 | S4 | Biological experimental data and validation | L4 | BIO-059:L2, SCI-022:L2 |
| SCI-042 | S4 | Multiscale experimental design | L4 | MAT-054:L2, SCI-017:L2, SCI-031:L2 |
| SCI-043 | S4 | Systematic literature reviews and meta-analysis | L3 | SCI-009:L2, SCI-029:L2 |
| SCI-044 | S4 | Ethics of biological and artificial intelligence research | L4 | SCI-016:L2, AI-059:L2 |
| SCI-045 | S5 | Independent research protocol development | L5 | SCI-014:L3, SCI-025:L3, SCI-024:L3, SCI-016:L2 |
| SCI-046 | S5 | Scientific writing and publication | L5 | SCI-045:L2, SCI-009:L2 |
| SCI-047 | S5 | Peer review and critical scientific evaluation | L5 | SCI-046:L2 |
| SCI-048 | S5 | Independent interdisciplinary research project | L5 | SCI-045:L3, SCI-046:L3, SCI-047:L3 |

## ABI pathway

CS-003/005/018 → CS-021/022/027 → CS-030/031/032/033 → CS-034/035/036 → CS-040/041/055/056. CS-INV-013 symbol inspection; 014 binary layouts; 015 versioned C shared library; 016 Python/C++ bindings; 017 old compiled consumer compatibility. Distinguish source, binary and behavioural compatibility. CBE public C ABI versioned, opaque handles, explicit ownership, fixed documented data layouts, error reporting, visibility, concurrency, compatibility tests. AP-035–046 extend AP-034; exact platform guarantees and ABI implementation remain future design decisions. Binary compatibility does not guarantee scientific reproducibility.

## Interdisciplinary investigations

| ID | Subject | Principal modules (not exhaustive prerequisites) |
|---|---|---|
| INT-001 | Membrane potential | PHY-039, BIO-032, MAT-004 |
| INT-002 | Action potential | BIO-034, NUM-020, NUM-027 |
| INT-003 | Synaptic transmission | BIO-035, NUM-028 |
| INT-004 | Gene expression | BIO-011, BIO-014, BIO-025, NUM-020 |
| INT-005 | Neural learning | AI-043–050, SCI-018 |
| INT-006 | Coupled oscillators | PHY-021–024, NUM-028 |
| INT-007 | Cellular regulation | BIO-027–031, MAT-034 |
| INT-008 | Multiscale biological systems | BIO-065, NUM-038, CS-052, SCI-042 |

Discipline investigation register follows. IDs are local to the discipline; the later approved PHY inventory supersedes the earlier PHY-INV numbering (do not relabel historical artifacts).


### MAT investigations

- MAT-INV-001: Electrochemical equilibrium
- MAT-INV-002: Analytical LIF
- MAT-INV-003: Izhikevich phase plane
- MAT-INV-004: HH kinetics
- MAT-INV-005: Learning geometry
- MAT-INV-006: Gradient descent stability
- MAT-INV-007: Synaptic filtering
- MAT-INV-008: Adaptive molecular gain
- MAT-INV-009: Coupled multicell systems
- MAT-INV-010: Multiscale reduction

### CS investigations

- CS-INV-001: AoS/SoA benchmark
- CS-INV-002: Dense versus sparse
- CS-INV-003: Polymorphic numerical engine
- CS-INV-004: Deterministic kernel
- CS-INV-005: Compiler reproducibility
- CS-INV-006: Property-based testing
- CS-INV-007: SIMD integration
- CS-INV-008: Multithreaded simulation
- CS-INV-009: CPU/GPU comparison
- CS-INV-010: Trajectory visualization
- CS-INV-011: Multiscale scheduler
- CS-INV-012: Resource profiling
- CS-INV-013: Compilation linking and symbols
- CS-INV-014: Binary layout
- CS-INV-015: Versioned shared library
- CS-INV-016: Python and C++ bindings
- CS-INV-017: ABI compatibility

### AI investigations

- AI-INV-001: Analytical versus numerical regression
- AI-INV-002: Classification boundaries
- AI-INV-003: PCA and Oja
- AI-INV-004: MLP from scratch
- AI-INV-005: Recurrent sequence prediction
- AI-INV-006: Exact versus surrogate gradients
- AI-INV-007: BPTT versus EProp
- AI-INV-008: Controlled STDP correlations
- AI-INV-009: Learning geometry
- AI-INV-010: Controlled reinforcement learning
- AI-INV-011: Distribution shift
- AI-INV-012: Catastrophic forgetting
- AI-INV-013: Attention versus recurrence
- AI-INV-014: Probabilistic generative modelling
- AI-INV-015: ANN/SNN comparison
- AI-INV-016: Heterogeneous populations

### NUM investigations

- NUM-INV-001: Cancellation
- NUM-INV-002: Differentiation
- NUM-INV-003: Euler Heun RK4
- NUM-INV-004: Stability regions
- NUM-INV-005: Analytical LIF
- NUM-INV-006: HH gating
- NUM-INV-007: Synaptic reference
- NUM-INV-008: Spike localization
- NUM-INV-009: Adaptive timestep
- NUM-INV-010: Conditioning
- NUM-INV-011: Oscillator energy
- NUM-INV-012: Coupled resonator modes
- NUM-INV-013: Stochastic timestep scaling
- NUM-INV-014: Multirate coupling
- NUM-INV-015: Reaction diffusion
- NUM-INV-016: Parameter sensitivity under refinement

### PHY investigations

- PHY-INV-001: Mechanical energy
- PHY-INV-002: Damped oscillations
- PHY-INV-003: Driven resonance
- PHY-INV-004: Coupled normal modes
- PHY-INV-005: RC transient
- PHY-INV-006: RLC response
- PHY-INV-007: Coupled resonant energy transfer
- PHY-INV-008: Random walks and diffusion
- PHY-INV-009: Heat transport
- PHY-INV-010: Statistical distributions
- PHY-INV-011: Reaction kinetics
- PHY-INV-012: Electrochemical equilibrium
- PHY-INV-013: Ionic transport
- PHY-INV-014: Nonlinear oscillations
- PHY-INV-015: Synchronization
- PHY-INV-016: Molecular energy landscapes
- PHY-INV-017: Nonequilibrium transport
- PHY-INV-018: Separated timescales

### BIO investigations

- BIO-INV-001: Sequence transcription and translation
- BIO-INV-002: Splicing
- BIO-INV-003: Michaelis–Menten
- BIO-INV-004: Turnover equilibrium
- BIO-INV-005: Gene feedback
- BIO-INV-006: Stochastic expression
- BIO-INV-007: Metabolic flux
- BIO-INV-008: Membrane transport
- BIO-INV-009: Action potential
- BIO-INV-010: Receptor kinetics
- BIO-INV-011: Neuron–astrocyte potassium
- BIO-INV-012: EV transport and uptake
- BIO-INV-013: Communication comparison
- BIO-INV-014: Differentiation
- BIO-INV-015: Multicellular homeostasis
- BIO-INV-016: Sequence analysis
- BIO-INV-017: Expression dataset
- BIO-INV-018: Cardiovascular model
- BIO-INV-019: Damage and repair
- BIO-INV-020: Coupled multiscale model

### SCI investigations

- SCI-INV-001: Published computational reproduction
- SCI-INV-002: Confounding
- SCI-INV-003: Exploratory versus confirmatory
- SCI-INV-004: Statistical power
- SCI-INV-005: Multiple comparisons
- SCI-INV-006: Paired versus independent designs
- SCI-INV-007: Data leakage
- SCI-INV-008: Numerical versus biological validation
- SCI-INV-009: Non-identifiability
- SCI-INV-010: Sensitivity versus uncertainty
- SCI-INV-011: Causal intervention
- SCI-INV-012: Artifact reconstruction
- SCI-INV-013: Defective measurement pipeline
- SCI-INV-014: Historical BrainIAc review
- SCI-INV-015: Preregistered interdisciplinary experiment
- SCI-INV-016: Reproducible manuscript

## Research integration

Education → independent reference implementation → verification → historical comparison → disposition (preserve/reconstruct/refactor/replace/extend/retire/investigate) → justified CBE integration. CBE-00 architecture and ABI; 01 mathematical/numerical foundations; 02 physical mechanisms; 03 molecular biology; 04 cellular regulation; 05 excitability; 06 communication; 07 heterogeneous learning; 08 multicellular organization; 09 multiscale integration. Provisional milestones, not implementation authorization. TesLab remains independent. Conventional ML is an independent comparison family, not ground truth. Compare compatible unit/rule/task/condition combinations with fair baselines and uncertainty.

Research principles RP-001–016: explicit questions, literature, assumptions, exploratory/confirmatory separation, preregistered criteria, independent verification/validation, statistical uncertainty, reproducibility, immutable evidence, amendments, negative results, claim tiers, validity domains, independent review, ethics, revisability. Software verification, numerical verification, empirical validation and inference are distinct. No claim of consciousness from complexity. Review ethics before potentially morally relevant experiments.

## Reference starting points

MAT: Strang, Stewart, Wasserman, Strogatz, Cover and Thomas. CS: CLRS, Bryant and O'Hallaron, Hager and Wellein; platform ABI specifications. AI: James et al., Prince, Sutton and Barto, Gerstner et al. NUM: Burden and Faires, Trefethen and Bau, Higham, Hairer et al. PHY: Halliday/Resnick/Walker, Taylor, Griffiths, Schroeder, Nelson. BIO: Alberts, Lehninger, Bear et al., Alon, Phillips et al., Keener and Sneyd. SCI: Montgomery, Oberkampf and Roy, Wasserman, Hernán and Robins, Godfrey-Smith. Specific editions and readings selected per lesson; no mandatory purchases.

## Structural validation and limitations

- Modules: 418; unique IDs: 418; prerequisite edges: 773.
- Missing IDs, self-dependencies, infeasible minimum levels: 0.
- Topological sort: 418 nodes; cycles: 0.
- This validates graph structure only, not pedagogical sufficiency. Minimum levels are proposed defaults, and detailed lesson-level criteria remain to be developed. MAT/BIO titles reconstructed from approved review inventory; exact historical wording not independently compared. Earlier physics numbering superseded by EDU-03.4; no historical identifier migration performed.
- No competency awarded, experiment rerun or local Git state verified.
