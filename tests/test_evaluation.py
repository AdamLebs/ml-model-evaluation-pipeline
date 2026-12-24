from src.evaluate import (
    calculate_accuracy,
    calculate_precision,
    calculate_recall,
    calculate_f1_score,
)


def test_accuracy():
    result = calculate_accuracy(80, 900, 10, 10)
    assert result == 0.98

def test_accuracy_zero_total():
    result = calculate_accuracy(0, 0, 0, 0)
    assert result is None

def test_accuracy_perfect():
    result = calculate_accuracy(100, 900, 0, 0)
    assert result == 1.0

def test_accuracy_all_wrong():
    result = calculate_accuracy(0, 0, 50, 50)
    assert result == 0.0

# Precision tests

def test_precision():
    result = calculate_precision(80, 20)
    assert result == 0.8


def test_precision_zero_total():
    result = calculate_precision(0, 0)
    assert result is None


# Recall tests

def test_recall():
    result = calculate_recall(90, 10)
    assert result == 0.9


def test_recall_zero_total():
    result = calculate_recall(0, 0)
    assert result is None


# F1-score tests

def test_f1_score():
    result = calculate_f1_score(80, 10, 30)
    assert result == 0.8


def test_f1_score_zero_total():
    result = calculate_f1_score(0, 0, 0)
    assert result is None