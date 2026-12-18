import numpy as np

class Normal:
    def __init__(self, mean: float, std: float) -> None:
        # store mean and std as attributes
        self.mean = mean 
        self.std = std

    def sample(self, rng: np.random.Generator) -> float:
        # draw random numbers using the provided mean and std by calling the `sample` method
        return rng.normal(self.mean, self.std)


class Uniform:
    def __init__(self, low: float, high: float) -> None:
        # store mean and std as attributes
        self.low = low
        self.high = high

    def sample(self, rng: np.random.Generator) -> float:
        # draw random numbers using the provided mean and std by calling the `sample` method
        return rng.uniform(self.low, self.high)

class Poisson:
    def __init__(self, Lambda: float) -> None:
        # store mean and std as attributes
        self.Lambda = Lambda

    def sample(self, rng: np.random.Generator) -> float:
        # draw random numbers using the provided mean and std by calling the `sample` method
        return rng.poisson(self.Lambda)
