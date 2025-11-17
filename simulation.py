import numpy as np
from initialisation import *

def feq(i,u,p, c=1):
    return W[i]*p*(1+3*(np.dot(u,Vect_unit[i]))/c +(9/2)*(np.dot(u,Vect_unit[i]))**2-(3/2)*np.dot(u,u))

def u(f,p, c=1):
    Vx= np.sum((1/p)*np.array([f[i]*c*cxs[i] for i in range(9)]))
    Vy=np.sum((1/p)*np.array([f[i]*c*cys[i] for i in range(9)]))
    return np.array([Vx,Vy])

    
def p(f): 
    return np.sum(f)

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

