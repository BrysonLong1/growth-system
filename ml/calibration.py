# ml/calibration.py
# Placeholder for probability calibration metrics.
def brier(y_true: list[int], y_prob: list[float]) -> float:
    if not y_true:
        return 0.0
    return sum((yt - yp) ** 2 for yt, yp in zip(y_true, y_prob)) / len(y_true)
