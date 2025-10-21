import numpy as np

def ktransform(u, gamma, kmed):
    return np.floor( (gamma-2)/(gamma-1) * kmed * (1 - u)**(-1/(gamma-1)) )
