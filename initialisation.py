import numpy as np

#Tableau des poids d'équilibre
#Ils représentent la probabilité qu'une particule ait une vitesse donnée à l'équilibre. 
# La somme totale des poids est égale à 1.
W=[4/9, 1/9, 1/9, 1/9, 1/9, 1/36, 1/36, 1/36, 1/36]

#Ce sont les coordonnes selon x et y  des vecteurs unitaires  du modèle

cxs = np.array([0, 1, 0,-1, 0, 1,-1,-1, 1])
cys = np.array([0, 0, 1, 0,-1, 1, 1, -1, -1])

#C'est la représentation complète des 9 directions de mouvement possibles sur la grille.
cxys = np.array([[0,0],[1,0],[0,1],[-1,0],[0,-1],[1,1],[-1,1],[-1,-1],[1,1]])

i_oppose = np.array([0, 3, 4, 1, 2, 7, 8, 5, 6])

#temps de relaxation
tau = 0.6

def sum(tab):
    #Calcul de la somme des éléments d'une liste
    x = 0
    for i in tab:
        x = x + i
    return x

def unifier_densite(f_tab,rho):
    # Une fonction pour normaliser la densité de la distribution des fonctions de densité de particules
    for i in range(9):
        f_tab[:,:,i] = f_tab[:,:,i] * rho / np.sum(f_tab,2)