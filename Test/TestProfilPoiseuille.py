import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from simulation import *
from affichage import *
from initialisation import *
from animation import *
from functools import partial

def GenerateVitesseLine(f_tab,obstacle,x):
    line = f_tab[:,x]
    rho_line = np.sum(line,1)
    vitesse_line = np.sqrt(np.sum(line*cxs,1) ** 2 + np.sum(line*cys,1) ** 2)/rho_line
    return vitesse_line

def UpdateFonction(f_tab,obstacle,dim,values):
    next_stape(f_tab,obstacle,values["tau"])
    ConditionLimitePoiseuille(f_tab,0,int(dim/2),values["L"]/2)
    ConditionLimitePoiseuille(f_tab,dim-1,int(dim/2),values["L"]/2)
    
def sqrdistance(x1,y1,x2,y2):
    return (x1-x2)**2 + (y1 - y2)**2

def test(N,dim):
    values = InitialiserValeurs(dim*2,0.05,1)

    obstacle = np.zeros((dim,dim*2), dtype = bool)
    obstacle[0,:] = True
    obstacle[dim-1,:] = True

    f_tab = 0.01* np.random.randn(dim,dim*2,9)
    f_tab[:,:,0] = 2
    unifier_densite(f_tab,1.3) 
    for i in range(dim*2):
        ConditionLimitePoiseuille(f_tab,i,dim,values["L"]/2)

    values = InitialiserValeurs(dim*2,0.2,1)

    
    fig, ax = plt.subplots()
    y = np.linspace(0,values["L"]/2,dim)

    for t in range(4000):
        ax.cla()             # clear l'axe
        ax.plot(y, GenerateVitesseLine(f_tab,obstacle,int(dim)))
        ax.plot(y,U0*(4*y/(values["L"]/2) - 4*y**2/(values["L"]/2)**2))
        ax.set_title(f"t = {t}")

        UpdateFonction(f_tab,obstacle,dim*2,values)
        UpdateFonction(f_tab,obstacle,dim*2,values)
        plt.pause(0.01)    

test(300,100)