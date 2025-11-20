import numpy as np
from initialisation import cxs,cys,cxys,W,i_oppose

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


def CalculerTableauDensite(f_tab): 
    return np.sum(f_tab,2)

def CalculerTableauVitesse(f_tab,rho_tab,obstacle, c=1):
    vx = np.sum(f_tab*cxs,2)/rho_tab
    vy = np.sum(f_tab*cys,2)/rho_tab
    v_tab = np.stack((vx,vy),2)
    v_tab[obstacle,:] = 0
    return v_tab
    
def CalculerComposanteiTableauEquilibre(i,f_tab,obstacle, c=1):
    
    rho_tab = CalculerTableauDensite(f_tab)
    v_tab = CalculerTableauVitesse(f_tab,rho_tab,obstacle)

    return W[i]*rho_tab*(1+3*(v_tab[:,:,0]*cxs[i] + v_tab[:,:,1]*cys[i])/c +(9/2)*((v_tab[:,:,0]*cxs[i] + v_tab[:,:,1]*cys[i])**2)/c**2-(3/2)*(v_tab[:,:,0]**2 + v_tab[:,:,1]**2)/(c**2))

def Calculerfeq(f_tab,obstacle):
    f_eq = np.zeros(f_tab.shape)
    for i in range(9):
        f_eq[:,:,i] = CalculerComposanteiTableauEquilibre(i,f_tab,obstacle)
    return f_eq

def diffusion(f_tab,obstacle):
    for (i,cx,cy) in zip(range(9),cxs,cys):
        f_tab[:,:,i] = np.roll(f_tab[:, :, i], cx, axis = 1)
        f_tab[:,:,i] = np.roll(f_tab[:, :, i], cy, axis = 0)

    tmp = np.copy(f_tab)
    for i in range(9):
        tmp[obstacle][i] = f_tab[obstacle][i_oppose[i]]
    f_tab[:] = tmp


def liquid_collision(f_tab, tau, obstacle):
    f_eq = Calculerfeq(f_tab,obstacle)
    f_tab[:] = f_tab - 1/tau*(f_tab - f_eq)


def next_stape(f_tab,obstacle,tau):
    diffusion(f_tab,obstacle)
    liquid_collision(f_tab,tau,obstacle)
    np.clip(f_tab,0,1000,out = f_tab)