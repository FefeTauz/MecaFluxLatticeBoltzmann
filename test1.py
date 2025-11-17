from simulation import *
from affichage import *
from initialisation import *

def test1():
    f_tab = np.zeros((100,100,9))
    for i in range(100):
        next_stape(f_tab,0.5)

    tab_vitesse = np.zeros((100,100,2))
    for (x,y) in zip(range(100),range(100)):
        tab_vitesse[x,y] = np.array(u(f_tab[x,y],p(f_tab[x,y])))
    
    vitesse_vectorielle_a_couleur(tab_vitesse)

        
test1()