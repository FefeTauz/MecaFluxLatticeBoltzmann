import numpy as np

W=[4/9, 1/9, 1/9, 1/9, 1/9, 1/36, 1/36, 1/36, 1/36]

cxs = np.array([0, 1, 0,-1, 0, 1,-1,-1, 1])
cys = np.array([0, 0, 1, 0,-1, 1, 1, -1, -1])

cxys = np.array([[0,0],[1,0],[0,1],[-1,0],[0,-1],[1,1],[-1,1],[-1,-1],[1,1]])

i_oppose = np.array([0, 3, 4, 1, 2, 7, 8, 5, 6])

def InitialiserValues(dim, width, c = 1, nu = 15.6E-6):
    dict = {}
    dict["nu"] = nu
    dict["c"] = c
    dict["Delta_x"] = width / dim
    dict["L"] = width
    dict["Delta_t"] = dict["Delta_x"]/c
    dict["tau"] = (3*dict["Delta_t"]*dict["nu"])/(dict["Delta_x"]**2) + 1/2
    dict["cs"] = 1/(3**0.5)
    return dict


def sum(tab):
    x = 0
    for i in tab:
        x = x + i
    return x

def unify_density(f_tab,rho):
    for i in range(9):
        f_tab[:,:,i] = f_tab[:,:,i] * rho / np.sum(f_tab,2)

