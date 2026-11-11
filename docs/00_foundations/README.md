# Chapter 00 — Foundations of Artificial Intelligence

## 1. What is Artificial Intelligence?

Artificial Intelligence (AI) is a field of computer science concerned with developing systems capable of performing tasks commonly associated with human intelligence.

These tasks include:

- Recognizing patterns in data.
- Understanding and generating language.
- Making decisions.
- Solving problems.
- Learning from experience.
- Interpreting images and sounds.

AI is a broad field. Not every AI system learns from data: some systems use explicitly programmed rules, search algorithms, or symbolic reasoning.

## 2. Artificial Intelligence, Machine Learning, and Deep Learning

These three concepts are related, but they are not interchangeable.

### Artificial Intelligence (AI)

The broad discipline of building systems that perform tasks requiring intelligent behavior.

**Example:** A chess engine that searches possible moves and evaluates positions.

### Machine Learning (ML)

A subfield of AI in which algorithms learn patterns from data rather than relying exclusively on explicitly programmed rules.

**Example:** A model that predicts house prices using historical sales data.

### Deep Learning (DL)

A subfield of machine learning based on neural networks with multiple computational layers.

**Example:** A neural network trained to recognize objects in photographs.

### Relationship

```text
Artificial Intelligence
└── Machine Learning
    └── Deep Learning
```

All deep learning is machine learning, and machine learning is a part of artificial intelligence. However, not all AI uses machine learning, and not all machine learning uses deep neural networks.

## 3. What is a Machine Learning Model?

A machine learning model is a mathematical or computational system that maps inputs to outputs using parameters learned from data.

A simplified representation is:

\[
\hat{y} = f(X; \theta)
\]

Where:

- \(X\) represents input data.
- \(f\) represents the model.
- \(\theta\) represents the model's parameters.
- \(\hat{y}\) represents the predicted output.

For example, a linear regression model uses:

\[
\hat{y} = ax + b
\]

Here, \(a\) and \(b\) are learned parameters.

## 4. Main Types of Machine Learning

### Supervised Learning

The model learns from examples containing both inputs and known target outputs.

Examples:

- Predicting house prices (regression).
- Detecting spam emails (classification).
- Predicting disease progression from clinical measurements.

### Unsupervised Learning

The model analyzes data without predefined target labels.

Examples:

- Grouping customers by purchasing behavior.
- Identifying clusters in scientific measurements.
- Reducing the dimensionality of complex datasets.

### Reinforcement Learning

An agent interacts with an environment, takes actions, and learns a policy to maximize expected cumulative rewards.

Examples:

- Training an agent to play a game.
- Learning control policies for robotics.
- Optimizing sequential decisions.

## 5. The Machine Learning Workflow

A typical supervised learning workflow follows these stages:

```text
Define the problem
        |
        v
Collect and inspect data
        |
        v
Prepare the dataset
        |
        v
Split training and test data
        |
        v
Choose a model
        |
        v
Train the model
        |
        v
Evaluate its performance
        |
        v
Use the model for predictions
```

Training and evaluation are different operations.

During training, the model learns its parameters from data. During evaluation, we measure how well the trained model performs, ideally on data it has not seen during training.

## 6. Essential Terminology

| Term | Meaning |
|---|---|
| Dataset | A collection of examples used for learning or evaluation |
| Sample | One observation in a dataset |
| Feature | An input variable used by a model |
| Target | The value the model is expected to predict |
| Parameter | A value learned during model training |
| Hyperparameter | A configuration value chosen outside the parameter-fitting process |
| Training | The process of learning model parameters |
| Inference | Using a trained model to generate predictions |
| Loss function | A mathematical measure of prediction error |
| Generalization | The ability to perform well on previously unseen data |
| Overfitting | Learning training-specific patterns that do not generalize well |
| Underfitting | Failing to capture important patterns in the data |

## 7. From Theory to Practice

In Exercise 1, we use Scikit-learn to train a linear regression model.

The model receives three training observations:

| Input (X) | Target (y) |
|---|---|
| 1.0 | 1 |
| 2.1 | 2 |
| 3.0 | 3 |

It learns a linear relationship and predicts an output for a new input, \(x=4\).

This introduces the fundamental supervised learning cycle:

**Training data → Model fitting → Learned parameters → Prediction**

The next chapter on linear regression will examine the mathematical details and the implementation.

## 8. Review Questions

Before moving forward, try answering:

1. What distinguishes AI from machine learning?
2. Why is deep learning considered a subset of machine learning?
3. What is the difference between a feature and a target?
4. What is the difference between training and inference?
5. Why should a model be evaluated on previously unseen data?
6. What is the difference between a model parameter and a hyperparameter?

## Further Reading

- [Scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html)
- [Google Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course)
- [PyTorch Tutorials](https://docs.pytorch.org/tutorials/)
