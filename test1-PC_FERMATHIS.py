from simulation import *
from affichage import *
from initialisation import *
from animation import *
from functools import partial

def GenerateVitesseTab(f_tab):
    return np.sqrt(np.sum(f_tab*cxs,2) ** 2 + np.sum(f_tab*cys,2) ** 2)/np.sum(f_tab,2)

def test1(N,dim):
    f_tab = np.ones((dim,dim,9)) + 0.1* np.random.randn(dim,dim,9)
    tab_vitesse = np.zeros((N,dim,dim))
    for x in range(dim):
        for y in range(dim):
            if y > dim/2:
                f_tab[x,y,2] = 2.3
            else:
                f_tab[x,y,4] = 2.3

    unifier_densite(f_tab,1.3)
    
    # for i in range(N):
    #     tab_vitesse[i] = np.sqrt(np.sum(f_tab*cxs,2) ** 2 + np.sum(f_tab*cys,2) ** 2)/np.sum(f_tab,2)
    #     next_stape(f_tab,0.55)
    AnimateWithFonctions(f_tab,GenerateVitesseTab,partial(next_stape,tau = 0.53),N,0.05)

    
        
test1(300,120)