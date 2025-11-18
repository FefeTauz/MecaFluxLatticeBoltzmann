import numpy as np
from initialisation import cxs,cys,cxys,W

def CalculerTableauDensite(f_tab): 
    return np.sum(f_tab,2)

def CalculerTableauVitesse(f_tab,rho_tab, c=1):
    vx = np.sum(f_tab*cxs,2)/rho_tab
    vy = np.sum(f_tab*cys,2)/rho_tab
    return np.stack((vx,vy),2)
    
def CalculerComposanteiTableauEquilibre(i,f_tab, c=1):
    
    rho_tab = CalculerTableauDensite(f_tab)
    v_tab = CalculerTableauVitesse(f_tab,rho_tab)

    return W[i]*rho_tab*(1+3*(v_tab[:,:,0]*cxs[i] + v_tab[:,:,1]*cys[i])/c +(9/2)*((v_tab[:,:,0]*cxs[i] + v_tab[:,:,1]*cys[i])**2)/c**2-(3/2)*(v_tab[:,:,0]**2 + v_tab[:,:,1]**2)/(c**2))

def Calculerfeq(f_tab):
    f_eq = np.zeros(f_tab.shape)
    for i in range(9):
        f_eq[:,:,i] = CalculerComposanteiTableauEquilibre(i,f_tab)
    return f_eq

def diffusion(f_tab):
    for (i,cx,cy) in zip(range(9),cxs,cys):
        f_tab[:,:,i] = np.roll(f_tab[:, :, i], cx, axis = 1)
        f_tab[:,:,i] = np.roll(f_tab[:, :, i], cy, axis = 0)


def liquid_collision2(f_tab, tau):
    f_eq = Calculerfeq(f_tab)
    f_tab[:] = f_tab - 1/tau*(f_tab - f_eq)


def next_stape(f_tab,tau):
    diffusion(f_tab)
    liquid_collision2(f_tab,tau)