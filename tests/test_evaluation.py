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