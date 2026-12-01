import numpy as np
from collections.abc import Callable

def Montecarlo(inputs:list, f: Callable, n_samples:int) -> np.ndarray:
    rng = np.random.default_rng(42)
    '''Creates n_samples random values and inserts them into a given function, with a given distribution:
    Must give input list with inputs:
    normal: ("normal",mean/mu, sigma)
    constant:("constant",constant)
    poission: ("poisson",lamda)
    empirical ("empirical",min, max)'''

    samples = []

    for i in inputs:
        distribution = i[0]

        if distribution == "normal":
            values = rng.normal(input[1],input[2],size = n_samples)

        elif distribution == "constant":
            values = np.ones(n_samples)*input[1]

        elif distribution == "poisson":
            values = rng.poisson(input[1],n_samples)

        elif distribution == "empirical":
            values = rng.choice([min,max], size = n_samples)

        else:
            print("error")

        samples.append(values)

        output = f(*samples)

    return np.array(output)