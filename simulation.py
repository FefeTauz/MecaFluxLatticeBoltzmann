import numpy as np
from initialisation import *

def p(f): 
    return np.sum(f)

def u(f,p, c=1):
    vx = 0
    vy = 0
    for i in range(9):
        vx = vx + c*f[i]*cxs[i]
        vy = vy + c*f[i]*cys[i]
    vx = vx/p
    vy = vy/p
    return np.array([vx,vy])
    
def feq(i,u,p, c=1):
    return W[i]*p*(1+3*np.dot(u,cxys[i])/c +(9/2)*(np.dot(u,cxys[i])**2)-(3/2)*np.dot(u,u)/(c**2))

def diffusion(f_tab):
    for (i,cx,cy) in zip(range(9),cxs,cys):
        f_tab[:,:,i] = np.roll(f_tab[:, :, i], cx, axis = 1)
        f_tab[:,:,i] = np.roll(f_tab[:, :, i], cy, axis = 0)


def liquid_collision(f_tab, tau):
    f_eq = np.zeros(f_tab.shape)
    for x in range(f_tab.shape[0]):
        for y in range(f_tab.shape[1]):
            rho = p(f_tab[x,y])
            v = u(f_tab[x,y],rho)
            for i in range(9):
                f_eq[x,y,i] = feq(i,v,rho)
    for (i,cx,cy) in zip(range(9),cxs,cys):
        f_tab[:,:,i] = f_tab[:,:,i] - 1/tau*(f_tab[:,:,i] - f_eq[:,:,i])

def next_stape(f_tab,tau):
    diffusion(f_tab)
    liquid_collision(f_tab,tau)