from initialisation import *

import numpy as np

def diffusion(f_tab):
    for (i,cx,cy) in zip(range(9),cxs,cys):
        f_tab[:,:,i] = np.roll(f_tab[:, :, i], cx, axis = 1)
        f_tab[:,:,i] = np.roll(f_tab[:, :, i], cy, axis = 0)


def liquid_collision(f_tab, tau):
    f_eq = np.zeros(f_tab.shape)
    for (x,y) in f_tab.shape:
        rho = p(f_tab[x,y])
        v = u(f_tab[x,y],rho)
        for i in range(9):
            f_eq[x,y,i] = feq(i,v,rho)
    for (i,cx,cy) in zip(range(9),cxs,cys):
        f_tab[:,:,i] = f_tab[:,:,i] - 1/tau*(f_tab[:,:,i] - f_eq[:,:,i])