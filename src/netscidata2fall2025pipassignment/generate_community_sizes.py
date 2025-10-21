import numpy as np

def generate_community_sizes(degree_list, beta):

    kmin = min(degree_list)
    kmax = max(degree_list)

    Smin = kmin+1

    S_list = []
    N_gens = len(degree_list)

    running_S_creation = True

    while running_S_creation:
        if sum(S_list) < N_gens:
            S_list.append(Stransform(np.random.rand(), beta, Smin))
        elif sum(S_list) > N_gens:
            S_list.pop(np.random.randint(0, len(S_list)))
        else:
            if max(S_list) > kmax:
                running_S_creation = False
            else:
                S_list.pop(np.random.randint(0, len(S_list)))

    return S_list