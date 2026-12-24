def calculate_accuracy (TP:int,TN:int,FP:int,FN:int)->float | None:

    """""
    Calculate the accuracy of a classification model.

    Args:
        TP(int): True Positives
        TN(int): True Negatives
        FP(int): False Positives
        FN(int): False Negatives

    Returns:
        float: Accuracy of the model, or None if the denominator is zero.

    """""

    total=TP + TN + FP + FN
    if total == 0:
        return None
    accuracy = (TP + TN) / total
    return accuracy

def calculate_precision (TP:int,FP:int)->float | None:

    """""
    Calculate the precision of a classification model.

    Args:
        TP(int): True Positives
        FP(int): False Positives

    Returns:
        float: Precision of the model, or None if the denominator is zero.

    """""

    total=TP + FP
    if total == 0:
        return None
    precision = TP / total
    return precision

def calculate_recall (TP:int,FN:int)->float | None:

    """""
    Calculate the recall of a classification model.

    Args:
        TP(int): True Positives
        FN(int): False Negatives

    Returns:
        float: Recall of the model, or None if the denominator is zero.

    """""

    total=TP + FN
    if total == 0:
        return None
    recall = TP / total
    return recall

def calculate_f1_score (TP:int,FP:int,FN:int)->float | None:
    
    """""
    Calculate the F1 score of a classification model.

    Args:
        TP(int): True Positives
        FP(int): False Positives
        FN(int): False Negatives

    Returns:
        float: F1 score of the model, or None if the denominator is zero.

    """""


    total = 2 * TP + FP + FN
    if total == 0:
        return None
    return (2 * TP) / total

tp = 0
tn = 990
fp = 0
fn = 10
def format_metric(value: float | None) -> str:
    """Format a metric as a percentage or N/A."""

    if value is None:
        return "N/A"

    return f"{value:.2%}"


def main() -> None:
    """Main function to run the evaluation metrics calculation."""
    tp = 0
    tn = 990
    fp = 0
    fn = 10

    accuracy = calculate_accuracy(tp, tn, fp, fn)
    precision = calculate_precision(tp, fp)
    recall = calculate_recall(tp, fn)
    f1 = calculate_f1_score(tp, fp, fn)

    print("============ Evaluation Metrics ============")
    print(f"Accuracy: {format_metric(accuracy)}")
    print(f"Precision: {format_metric(precision)}")
    print(f"Recall: {format_metric(recall)}")
    print(f"F1 Score: {format_metric(f1)}")


if __name__ == "__main__":
    main()
