
from collections.abc import Callable
from typing import Any
import numpy as np 


class RandomInput:
    """Basic class for representing random variables""" 
    def sample(self, rng: np.random.Generator,n_samples: int) -> Any:
        ...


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

