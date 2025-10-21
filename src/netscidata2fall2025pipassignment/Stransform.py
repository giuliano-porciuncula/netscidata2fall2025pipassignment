import numpy as np

def Stransform(u, beta, Smin):
    return np.floor( Smin * (1 - u)**(-1/(beta-1)) )