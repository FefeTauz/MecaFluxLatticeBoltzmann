import numpy as np
from simulation import *

W=[1/36, 1/9, 1/36, 1 / 9, 4 / 9, 1 / 9, 1 / 36, 1 / 9, 1 / 36]

cxs = np.array([0, 1, 0,-1, 0, 1,-1,-1, 1])
cys = np.array([0, 0, 1, 0,-1, 1, 1, -1, -1])

cxys = np.zeros((9,2))
for i in range(9):
    cxys[i] = np.array([cxs[i],cys[i]])

tau = 0.6

def sum(tab):
    x = 0
    for i in range(tab):
        x = x + i
    return x

def unifier_densite(f_tab,rho):
    f_tab[:,:] = f_tab[:,:] * rho/sum(f_tab[:,:])