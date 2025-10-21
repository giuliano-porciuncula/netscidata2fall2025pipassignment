import numpy as np
from .ktransform import ktransform

def generate_powerlaw_degree_list(gamma, kmed, n_nodes):
    n_nodes = int(n_nodes)
    random_numbers = np.random.rand(n_nodes)
    degree_list = [ktransform(u, gamma, kmed) for u in random_numbers]
    return degree_list