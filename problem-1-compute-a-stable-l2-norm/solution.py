import numpy as np
import math

def solve(x):
    if not isinstance(x, (list, tuple, np.ndarray)) or len(x) == 0:
        raise ValueError("x must be a non-empty vector")
    if any(not isinstance(v, (int, float, np.number)) or not math.isfinite(float(v)) for v in x):
        raise ValueError("x must contain finite real numbers")
    return float(math.hypot(*x))
