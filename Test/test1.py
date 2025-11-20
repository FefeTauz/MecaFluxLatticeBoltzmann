import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from simulation import *
from affichage import *
from initialisation import *
from animation import *
from functools import partial

def GenerateVitesseTab(f_tab,obstacle):
    vitesse = np.sqrt(np.sum(f_tab*cxs,2) ** 2 + np.sum(f_tab*cys,2) ** 2)/np.sum(f_tab,2)
    vitesse[obstacle] = 0
    return vitesse

def sqrdistance(x1,y1,x2,y2):
    return (x1-x2)**2 + (y1 - y2)**2

def test1(N,dim):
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