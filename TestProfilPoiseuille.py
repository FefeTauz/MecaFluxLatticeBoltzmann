from simulation import *
from affichage import *
from initialisation import *
from animation import *
from functools import partial

def GenerateVitesseTab(f_tab,obstacle):
    vitesse = np.sqrt(np.sum(f_tab*cxs,2) ** 2 + np.sum(f_tab*cys,2) ** 2)/np.sum(f_tab,2)
    vitesse[obstacle] = 0
    return vitesse

def LimitCondition(f_tab, y):
    f0 = f_tab[:, y, 0]
    f1 = f_tab[:, y, 1]
    f2 = f_tab[:, y, 2]
    f3 = f_tab[:, y, 3]
    f4 = f_tab[:, y, 4]
    f5 = f_tab[:, y, 5]
    f6 = f_tab[:, y, 6]
    f7 = f_tab[:, y, 7]
    f8 = f_tab[:, y, 8]

    U0 = 0.05

    # 1) Calcul de rho sur le bord
    rho = (f0 + f2 + f4 + 2*(f3 + f6 + f7)) / (1 - U0)

    # 2) Reconstruction des populations inconnues
    f_tab[:, y, 1] = f_tab[:, y, 3] + (2/3) * rho * U0
    f_tab[:, y, 5] = f_tab[:, y, 7] + (1/6) * rho * U0
    f_tab[:, y, 8] = f_tab[:, y, 6] + (1/6) * rho * U0

def UpdateFonction(f_tab,obstacle,dim):
    next_stape(f_tab,obstacle,0.56)
    LimitCondition(f_tab,0)
    LimitCondition(f_tab,dim-1)
    
    

def sqrdistance(x1,y1,x2,y2):
    return (x1-x2)**2 + (y1 - y2)**2

def test(N,dim):
    rayon = 20
    obstacle = np.zeros((dim,dim), dtype = bool)
    for x in range(dim):
       for y in range(dim):
           if sqrdistance(x,y,3*dim/4,dim/2) < rayon*rayon or sqrdistance(x,y,dim/4,dim/2) < rayon*rayon:
               obstacle[x,y] = True

    obstacle[0,:] = True
    obstacle[dim-1,:] = True

    f_tab = 0.01* np.random.randn(dim,dim,9)
    f_tab[:,:,0] = 2
    unify_density(f_tab,1.3) 
    for i in range(100):
        UpdateFonction(f_tab,obstacle,dim)
    AnimateWithFonctions(f_tab,partial(GenerateVitesseTab,obstacle = obstacle),partial(UpdateFonction,obstacle = obstacle,dim = dim),N,0.01)

    
test(300,200)