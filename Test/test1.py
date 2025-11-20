import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from simulation import *
from affichage import *
from initialisation import *
from animation import *
from functools import partial

def GenerateVitesseTab(f_tab,obstacle):
    #Génère la norme (l'intensité) de la vitesse macroscopique en tout point.
    vitesse = np.sqrt(np.sum(f_tab*cxs,2) ** 2 + np.sum(f_tab*cys,2) ** 2)/np.sum(f_tab,2)
    vitesse[obstacle] = 0
    return vitesse

def sqrdistance(x1,y1,x2,y2):
    #Retourne la distance au carré entre deux points (x1, y1) et (x2, y2).
    return (x1-x2)**2 + (y1 - y2)**2

def test1(N,dim):
    """
    Configure et lance une simulation de test : "Écoulement autour d'un cylindre".
    
    Args:
        N (int): Nombre d'itérations (ou frames) pour l'animation.
        dim (int): Taille de la grille (dim x dim).
    """
    rayon = 10
    obstacle = np.zeros((dim,dim), dtype = bool)
    for x in range(dim):
        for y in range(dim):
            if sqrdistance(x,y,dim/2,dim/2) < rayon*rayon:
                obstacle[x,y] = True

    f_tab = np.ones((dim,dim,9)) + 0.01* np.random.randn(dim,dim,9)
    f_tab[:,:,4] = 2.3

    unify_density(f_tab,1.3) 

    AnimateWithFonctions(f_tab,partial(GenerateVitesseTab,obstacle = obstacle),partial(next_stape,obstacle = obstacle,tau = 0.53),N,0.05)

    
        
test1(300,100)