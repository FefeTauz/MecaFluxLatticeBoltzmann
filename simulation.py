import numpy as np
from initialisation import cxs,cys,cxys,W,i_oppose

def p(f):
    #Calcule la densité macroscopique locale (rho) à partir de la fonction de distribution.
    #En LBM, la densité est le moment d'ordre 0 de f.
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
    #Calcule la carte de densité (rho) sur toute la grille.
    return np.sum(f_tab,2)

def CalculerTableauVitesse(f_tab,rho_tab,obstacle, c=1):
    """
    Calcule le vecteur vitesse macroscopique (u) sur toute la grille.
    En LBM, la quantité de mouvement est le moment d'ordre 1 de f.
    
    Args:
        rho_tab: Tableau 2D des densités (pour normaliser).
        obstacle: Masque booléen indiquant les murs (True si obstacle).
    """

    vx = np.sum(f_tab*cxs,2)/rho_tab
    vy = np.sum(f_tab*cys,2)/rho_tab
    v_tab = np.stack((vx,vy),2)
    v_tab[obstacle,:] = 0
    return v_tab
    
def CalculerComposanteiTableauEquilibre(i,f_tab,obstacle, c=1):

    """
    Calcule la composante i de la fonction de distribution à l'équilibre (f_eq).
    C'est une approximation discrète de la distribution de Maxwell-Boltzmann.
    """
    
    rho_tab = CalculerTableauDensite(f_tab)
    v_tab = CalculerTableauVitesse(f_tab,rho_tab,obstacle)

    return W[i]*rho_tab*(1+3*(v_tab[:,:,0]*cxs[i] + v_tab[:,:,1]*cys[i])/c +(9/2)*((v_tab[:,:,0]*cxs[i] + v_tab[:,:,1]*cys[i])**2)/c**2-(3/2)*(v_tab[:,:,0]**2 + v_tab[:,:,1]**2)/(c**2))

def Calculerfeq(f_tab,obstacle):
    """
    Génère le tableau complet des distributions à l'équilibre (f_eq) pour les 9 directions.
    Utilisé lors de l'étape de collision.
    """
    f_eq = np.zeros(f_tab.shape)
    for i in range(9):
        f_eq[:,:,i] = CalculerComposanteiTableauEquilibre(i,f_tab,obstacle)
    return f_eq

def diffusion(f_tab,obstacle):
    """
    Étape de Propagation.
    Les particules se déplacent vers les nœuds voisins selon leur vitesse discrète.
    Gère aussi le rebond sur les obstacles.
    """
    for (i,cx,cy) in zip(range(9),cxs,cys):
        f_tab[:,:,i] = np.roll(f_tab[:, :, i], cx, axis = 1)
        f_tab[:,:,i] = np.roll(f_tab[:, :, i], cy, axis = 0)

    tmp = np.copy(f_tab)
    for i in range(9):
        tmp[obstacle][i] = f_tab[obstacle][i_oppose[i]]
    f_tab[:] = tmp


def liquid_collision(f_tab, tau, obstacle):
    """
    Étape de Collision (Relaxation BGK).
    Les particules entrent en collision et la distribution tend vers l'équilibre.
    
    Args:
        tau: Temps de relaxation (lié à la viscosité cinématique du fluide).
    """
    f_eq = Calculerfeq(f_tab,obstacle)
    f_tab[:] = f_tab - 1/tau*(f_tab - f_eq)


def next_stape(f_tab,obstacle,tau):
    """
    Exécute un pas de temps complet de la simulation LBM.
    L'ordre standard est souvent : Collision -> Propagation, mais ici Propagation -> Collision fonctionne aussi.
    """
    diffusion(f_tab,obstacle)
    liquid_collision(f_tab,tau,obstacle)
    np.clip(f_tab,0,1000,out = f_tab)