import numpy as np
from simulation import *

W=[4/9, 1/9, 1/9, 1/9, 1/9, 1/36, 1/36, 1/36, 1/36]

cxs = np.array([0, 1, 0,-1, 0, 1,-1,-1, 1])
cys = np.array([0, 0, 1, 0,-1, 1, 1, -1, -1])

cxys = np.array([[0,0],[1,0],[0,1],[-1,0],[0,-1],[1,1],[-1,1],[-1,-1],[1,1]])

i_oppose = np.array([0, 3, 4, 1, 2, 7, 8, 5, 6])

tau = 0.6

def sum(tab):
    x = 0
    for i in tab:
        x = x + i
    return x

def unifier_densite(f_tab,rho):
    for i in range(9):
        f_tab[:,:,i] = f_tab[:,:,i] * rho / np.sum(f_tab,2)