
import numpy as np
from collections.abc import Callable

def Montecarlo(inputs: list, f: Callable, n_samples: int, rng:np.random.Generator) -> np.ndarray:
    '''
    Creates n_samples random values and inserts them into a given function,
    with a given distribution

    Args:
        inputs: list of the inputs given to use in the function:
                normal: ("normal", mean/mu, sigma)
                constant: ("constant", constant)
                poisson: ("poisson", lambda)
                empirical: ("empirical", data)
                uniform: ("uniform", min, max)
        f: the function wished to compute the inputs
        n_samples: int of how large a data size
        rng: random generator of number 

    Returns:
        returns an array with the output after running all inputs through the given function
    '''

    samples = []

    for i in inputs:
        distribution = i[0]

        if distribution == "normal":
            values = rng.normal(i[1], i[2], size=n_samples)

        elif distribution == "constant":
            values = np.ones(n_samples) * i[1]

        elif distribution == "poisson":
            values = rng.poisson(i[1], n_samples)

        elif distribution == "empirical":
            values = rng.choice(i[1], size=n_samples)

        elif distribution == "uniform":
            values = rng.uniform(i[1],i[2], size = n_samples)

        else:
            raise ValueError(f"Unknown distribution: {distribution}")

        samples.append(values)

    output = f(*samples)

    return np.array(output)
