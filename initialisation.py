import numpy as np
from simulation import *

W=[1/36, 1/9, 1/36, 1 / 9, 4 / 9, 1 / 9, 1 / 36, 1 / 9, 1 / 36]

cxs = np.array([0, 1, 0,-1, 0, 1,-1,-1, 1])
cys = np.array([0, 0, 1, 0,-1, 1, 1, -1, -1])

cxys = np.array([[0,0],[1,0],[0,1],[-1,0],[0,-1],[1,1],[-1,1],[-1,-1],[1,1]])

tau = 0.6

def sum(tab):
    x = 0
    for i in tab:
        x = x + i
    return x

def unifier_densite(f_tab,rho):
    for x in range(f_tab.shape[0]):
        for y in range(f_tab.shape[1]):
            f_tab[x,y] = f_tab[x,y] * rho/sum(f_tab[x,y])