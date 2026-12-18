
import numpy as np
from collections.abc import Callable

def Montecarlo(
    inputs: list[RandomInput],
    f: Callable,
    n_samples: int,
    rng: np.random.Generator
) -> np.ndarray:

    samples = []

    for i in inputs:
        values = i.sample(rng, n_samples)
        samples.append(values)

    output = f(*samples)
    return np.array(output)
