from simulation import *
from affichage import *
from initialisation import *
from animation import *
from functools import partial

def GenerateVitesseTab(f_tab,obstacle):
    vitesse = np.sqrt(np.sum(f_tab*cxs,2) ** 2 + np.sum(f_tab*cys,2) ** 2)/np.sum(f_tab,2)
    vitesse[obstacle] = 0
    return vitesse

def UpdateFonction(f_tab,obstacle,dim,values):
    next_stape(f_tab,obstacle,0.56)
    SetLimitConditionPoiseuille(f_tab,0,dim,values["L"])
    SetLimitConditionPoiseuille(f_tab,dim-1,dim,values["L"])
    

def sqrdistance(x1,y1,x2,y2):
    return (x1-x2)**2 + (y1 - y2)**2

def test(N,dim):
    rayon = 20
    obstacle = np.zeros((dim,dim), dtype = bool)
    for x in range(dim):
       for y in range(dim):
           if sqrdistance(x,y,dim/2,dim/2) < rayon*rayon:
               obstacle[x,y] = True

    obstacle[0,:] = True
    obstacle[dim-1,:] = True

    values = InitialiserValues(dim*2,0.1,1)

    f_tab = np.zeros((dim,dim,9))
    f_tab[:,:,0] = 2
    for i in range(dim):
        SetLimitConditionPoiseuille(f_tab,i,dim,values["L"]/2)
    unify_density(f_tab,1.3)
    f_tab = f_tab +  0.001* np.random.randn(dim,dim,9)



    for i in range(10):
        UpdateFonction(f_tab,obstacle,dim,values)
    AnimateWithFonctions(f_tab,partial(GenerateVitesseTab,obstacle = obstacle),partial(UpdateFonction,obstacle = obstacle,dim = dim,values = values),N,0.01)

    
test(300,200)