# ML Model Evaluation Pipeline

A Python project for calculating and evaluating
classification model performance using confusion
matrix metrics.

## Features

- Accuracy calculation
- Precision and recall calculation
- F1-score calculation
- Division-by-zero handling
- Type hints and documentation
- Automated unit testing with pytest

## Technologies

- Python 3.12
- Pytest
- Git

## Installation

### Prerequisites

- Python 3.12
- Git
- pip

Run the following commands from the project's root directory.

### 1. Create a virtual environment

```powershell
python -m venv .venv
```

### 2. Activate the virtual environment

**Windows (PowerShell)**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

### 3. Install development dependencies

```bash
python -m pip install -r requirements-dev.txt
```

## Usage

Run the evaluation module with the included example data.

```bash
python src/evaluate.py
```

## Evaluation Metrics

The project calculates four classification metrics.

| Metric | Formula | Purpose |
|--------|---------|---------|
| Accuracy | (TP + TN) / (TP + TN + FP + FN) | Overall correctness |
| Precision | TP / (TP + FP) | Reliability of positive predictions |
| Recall | TP / (TP + FN) | Ability to identify positive cases |
| F1-score | 2TP / (2TP + FP + FN) | Balance between precision and recall |

### Confusion Matrix Components

- **TP:** True Positives
- **TN:** True Negatives
- **FP:** False Positives
- **FN:** False Negatives

## Example Results

The following example demonstrates the limitations of accuracy
when evaluating an imbalanced classification dataset.

### Input

| Parameter | Value |
|-----------|------:|
| True Positives | 0 |
| True Negatives | 990 |
| False Positives | 0 |
| False Negatives | 10 |

### Output

```text
============ Evaluation Metrics ============
Accuracy: 99.00%
Precision: N/A
Recall: 0.00%
F1 Score: 0.00%
```

Despite achieving 99% accuracy, the model fails to identify
any positive cases. This demonstrates why accuracy alone can
be misleading when evaluating imbalanced datasets.

Undefined metrics are represented by `None` internally and
displayed as `N/A`.

## Testing

The project uses pytest to verify metric calculations and
handle edge cases.

Run the automated test suite:

```bash
python -m pytest -v
```

### Test Coverage

- Standard accuracy calculations
- Perfect predictions
- Completely incorrect predictions
- Division-by-zero handling
- Precision calculations
- Recall calculations
- F1-score calculations
- Undefined metric handling

### Expected Test Results

```text
10 passed
```

## Project Structure

| Path | Description |
|------|-------------|
| `src/evaluate.py` | Classification metric calculations |
| `src/clean_data.py` | Reserved for data preprocessing |
| `tests/test_evaluation.py` | Automated unit tests |
| `data/models.csv` | Sample model prediction data |
| `requirements-dev.txt` | Development dependencies |
| `.gitignore` | Git exclusion rules |
| `README.md` | Project documentation |

## Engineering Practices

- Modular Python functions
- Type annotations
- Function documentation using docstrings
- Defensive programming
- Edge case handling
- Automated unit testing
- Git version control

## Future Improvements

- Integrate CSV data preprocessing
- Support confusion matrix generation from prediction arrays
- Add automatic model ranking
- Export evaluation reports to JSON
- Add data visualization
- Implement continuous integration with GitHub Actions
- Support multiclass classification
- Compare results against scikit-learn

## Author

**Adam Lebsir**

Master's graduate in Artificial Intelligence  
University of Béjaïa, Algeria

Interested in machine learning, deep learning, computer vision
and production-ready AI applications.

[![Python Tests](https://github.com/AdamLebs/ml-model-evaluation-pipeline/actions/workflows/tests.yml/badge.svg)](https://github.com/AdamLebs/ml-model-evaluation-pipeline/actions/workflows/tests.yml)

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Testing](https://img.shields.io/badge/Testing-pytest-orange)