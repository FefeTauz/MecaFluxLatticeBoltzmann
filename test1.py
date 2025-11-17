from simulation import *
from affichage import *
from initialisation import *

def test1():
    f_tab = np.zeros((100,100,9))
    tab_vitesse = np.zeros((100,100,2))

    for x in range(100):
        for y in range(100):
            if y > 50:
                f_tab[x,y,1] = 2
            else:
                f_tab[x,y,3] = 2

    for x in range(100):
        for y in range(100):
            tab_vitesse[x,y] = np.array(u(f_tab[x,y],p(f_tab[x,y])))
    unifier_densite(f_tab,1.225)
    
    vitesse_vectorielle_a_couleur(tab_vitesse)

    for i in range(2):
        next_stape(f_tab,0.6)

    for x in range(100):
        for y in range(100):
            tab_vitesse[x,y] = np.array(u(f_tab[x,y],p(f_tab[x,y])))
    
    vitesse_vectorielle_a_couleur(tab_vitesse)

        
test1()