# Gini Impurity and Split Evaluation

## Project Overview

This project explores **Gini impurity**, a measure of class mixture used in classification tasks and decision-tree learning. The notebook contains two exercises: calculating the impurity of bags of colored balls and comparing candidate threshold splits in a small animal dataset.

## Objectives

- Calculate Gini impurity from class counts.
- Compare the purity of three bags containing red and blue balls.
- Calculate weighted Gini impurity for binary threshold splits.
- Identify the best split among the candidate rules provided in the exercise.

## Concepts

Gini impurity is calculated as:

\[
Gini = 1 - \sum_{i=1}^{k} p_i^2
\]

For a split into two groups, weighted Gini impurity is the sum of each group's impurity weighted by its proportion of the complete dataset. Lower weighted Gini impurity indicates a better split among the alternatives being compared.

## Exercises

### 1. Three Bags of Colored Balls

The notebook calculates Gini impurity for three bags, each containing 10 balls:

| Bag | Red | Blue | Gini impurity |
|---|---:|---:|---:|
| Bag 1 | 10 | 0 | 0.000 |
| Bag 2 | 5 | 5 | 0.500 |
| Bag 3 | 1 | 9 | 0.180 |

### 2. Animal Classification Split Evaluation

The animal dataset contains seven records (four cats and three dogs). The notebook compares these candidate rules:

- `Ear < 4.25`
- `Ear < 7`
- `Weight < 3.75`

| Candidate split | Weighted Gini impurity |
|---|---:|
| `Ear < 4.25` | 0.429 |
| `Ear < 7` | 0.214 |
| `Weight < 3.75` | 0.486 |

**Best candidate: `Ear < 7`**, with a weighted Gini impurity of `0.214`. This conclusion applies only to the three candidate thresholds specified in the exercise.

## Technologies

- Python 3
- Jupyter Notebook

The notebook uses Python's built-in functionality and does not require third-party packages.

## Repository Structure

```text
gini-impurity-and-split-evaluation/
├── gini-impurity-and-split-evaluation.ipynb
└── README.md
```

## Getting Started

1. Clone or download this repository.
2. Open the notebook in Jupyter Notebook, JupyterLab, or a compatible environment.
3. Run the cells from top to bottom.

## Author

Add your name or GitHub profile here.
