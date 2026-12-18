
from collections.abc import Callable
from typing import Any
import numpy as np 

from typing import Any # import a type hint that allows any kind of variable type

class RandomInput:
    """Basic class for representing random variables""" 
    def sample(self, rng: np.random.Generator, n_samples: int) -> Any:
        ...

class Constant:
    def __init__(self, constant: float) -> None:
        # store mean and std as attributes
        self.constant = constant


    def sample(self, rng: np.random.Generator, n_samples: int) -> float:
        # draw random numbers using the provided mean and std by calling the `sample` method
        return np.ones(n_samples)*self.constant


class Empirical:
    def __init__(self, data: Any) -> None:
        # store mean and std as attributes
        self.data = data

    def sample(self, rng: np.random.Generator, n_samples: int) -> float:
        # draw random numbers using the provided mean and std by calling the `sample` method
        return rng.choice(self.data, size = n_samples)


class Model(RandomInput): # By putting `RandomInput` in () we indicate to python that `Model` must follow its blueprint
                          # This is called "inheritance"; `Model` is now a daugther class of `RandomInput`
                          #   and we can use `RandomInput` when we type hint it. 
    def __init__(self, model: Callable[[np.random.Generator], Any]) -> None:
        self.model = model # store the function as an attribute

    def sample(self, rng: np.random.Generator, n_samples: int) -> Any:
        return self.model(rng, size = n_samples) 