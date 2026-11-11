# Artificial Intelligence — Learning Guide

Welcome to the educational documentation for **piscine-ia**.

This repository is designed to help beginners understand artificial intelligence (AI) through theory, mathematics, Python implementations, and reproducible experiments.

## Learning objectives

By following this guide, you will learn to:

- Distinguish artificial intelligence, machine learning, and deep learning.
- Understand the mathematical foundations of basic machine learning algorithms.
- Build and train models using Python and Scikit-learn.
- Evaluate model performance and interpret predictions.
- Understand how datasets and optimization influence learning.

## Learning roadmap

| Chapter | Topic | What you will learn |
|---|---|---|
| 00 | [Foundations](00_foundations/) | AI, machine learning, deep learning, and core terminology |
| 01 | [Python Environment](01_environment/) | Virtual environments, dependencies, and reproducibility |
| 02 | [Linear Regression](02_linear_regression/) | Supervised learning, regression, coefficients, and predictions |
| 03 | [Model Evaluation](03_model_evaluation/) | Training/test splits, MSE, R², and generalization |
| 04 | [Datasets](04_datasets/) | Data preparation, features, targets, and real-world datasets |
| 05 | [Optimization](05_optimization/) | Loss functions, grid search, and gradient descent |

Chapters will be completed progressively as the corresponding exercises are implemented and validated.

## How to use this guide

1. Read the relevant chapter before starting an exercise.
2. Examine the mathematical explanations and Python examples.
3. Run the exercise locally.
4. Compare your results with the explanations.
5. Experiment with different inputs and parameters.

## Prerequisites

- Basic Python programming knowledge
- Familiarity with variables, functions, and lists
- Basic algebra

No prior machine learning experience is required.

## Repository organization

- `docs/` — Educational chapters and explanations
- `ex01.py`, `ex02.py`, etc. — Practical exercises
- `requirements.txt` — Python dependencies
- `ex00/` — Local virtual environment, excluded from Git

## Educational principles

Every chapter should answer five questions:

1. **What is it?** — Define the concept.
2. **Why does it matter?** — Explain its purpose.
3. **How does it work?** — Introduce the underlying mathematics.
4. **How is it implemented?** — Connect the theory to Python.
5. **How can we verify it?** — Provide reproducible experiments and expected observations.

The objective is not simply to execute machine learning libraries, but to understand what they compute and why.
