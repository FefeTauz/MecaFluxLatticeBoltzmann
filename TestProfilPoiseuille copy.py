from simulation import *
from affichage import *
from initialisation import *
from animation import *
from functools import partial

def GenerateVitesseLine(f_tab,obstacle,y):
    line = f_tab[:,y]
    rho_line = np.sum(line,1)
    vitesse_line = np.sqrt(np.sum(line*cxs,1) ** 2 + np.sum(line*cys,1) ** 2)/rho_line
    return vitesse_line

def GenerateVitesseTab(f_tab,obstacle):
    vitesse = np.sqrt(np.sum(f_tab*cxs,2) ** 2 + np.sum(f_tab*cys,2) ** 2)/np.sum(f_tab,2)
    vitesse[obstacle] = 0
    vitesse[:,100] = 0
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

    U0 = 0.01

    # 1) Calcul de rho sur le bord
    rho = (f0 + f2 + f4 + 2*(f3 + f6 + f7)) / (1 - U0)

    # 2) Reconstruction des populations inconnues
    f_tab[:, y, 1] = f_tab[:, y, 3] + (2/3) * rho * U0
    f_tab[:, y, 5] = f_tab[:, y, 7] + (1/6) * rho * U0
    f_tab[:, y, 8] = f_tab[:, y, 6] + (1/6) * rho * U0

def UpdateFonction(f_tab,obstacle,dim,tau):
    next_stape(f_tab,obstacle,0.56)
    LimitCondition(f_tab,0)
    LimitCondition(f_tab,dim-1)
    
    

def sqrdistance(x1,y1,x2,y2):
    return (x1-x2)**2 + (y1 - y2)**2

def test(N,dim):

    rayon = 20
    obstacle = np.zeros((dim,dim*2), dtype = bool)
    obstacle[0,:] = True
    obstacle[dim-1,:] = True

    f_tab = 0.01* np.random.randn(dim,dim*2,9)
    f_tab[:,:,0] = 2
    unify_density(f_tab,1.3) 
    for i in range(dim*2):
        LimitCondition(f_tab,i)

    values = InitialiserValues(dim*2,0.05,1)
    print(values["Delta_t"])
    print(values["tau"])

    for i in range(0):
        UpdateFonction(f_tab,obstacle,dim*2,values["tau"])
    
    fig, ax = plt.subplots()
    y = np.linspace(0,values["L"]/2,dim)

    AnimateWithFonctions(f_tab,partial(GenerateVitesseTab,obstacle = obstacle),partial(UpdateFonction,obstacle = obstacle,dim = dim*2,tau = values["tau"]),N,0.01)

    for t in range(4000):
        ax.cla()             # clear l'axe
        ax.plot(y, GenerateVitesseLine(f_tab,obstacle,int(dim)))
        ax.plot(y,0.01*(4*y/(values["L"]/2) - 4*y**2/(values["L"]/2)**2))
        ax.set_title(f"t = {t}")

        UpdateFonction(f_tab,obstacle,dim*2,values["tau"])
        UpdateFonction(f_tab,obstacle,dim*2,values["tau"])
        plt.pause(0.01)    

test(300,100)