import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from simulation import *
from affichage import *
from initialisation import *
from animation import *
from functools import partial

def UpdateFonction(f_tab,obstacle,dim,values):
    next_stape(f_tab,obstacle,values["tau"])
    SetLimitConditionPoiseuille(f_tab,0,dim,values["L"])
    SetLimitConditionPoiseuille(f_tab,dim*2-1,dim,values["L"])
    

def sqrdistance(x1,y1,x2,y2):
    return (x1-x2)**2 + (y1 - y2)**2

def test(N, dim, Re):
    rayon = 20
    obstacle = np.zeros((dim,dim*2), dtype = bool)
    for x in range(dim):
       for y in range(dim):
           if sqrdistance(x,y,dim/3,dim/2) < rayon*rayon:
               obstacle[y,x] = True

    obstacle[0,:] = True
    obstacle[dim-1,:] = True

    L = Re*15.6E-6/(U0*rayon*2/dim)

    values = InitialiserValues(dim,L,1)

    print("Re =",U0*(rayon*2*values["L"]/dim)/values["nu"])
    print("tau =",values["tau"])
    print("L =",values["L"])

    f_tab = np.zeros((dim,dim*2,9))
    f_tab = f_tab +  0.001* np.random.randn(dim,dim*2,9)
    f_tab[:,:,0] = 2
    unify_density(f_tab,1.3)



    for i in range(50):
        UpdateFonction(f_tab,obstacle,dim,values)
    AnimateWithFonctions(f_tab,partial(GenerateCurlTab,obstacle = obstacle),partial(UpdateFonction,obstacle = obstacle,dim = dim,values = values),N,0.01)

    
test(300,200,260)