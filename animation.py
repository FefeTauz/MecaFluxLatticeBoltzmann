from affichage import * 
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
from matplotlib.colors import Normalize
from matplotlib.animation import FuncAnimation

def AnimateWithTab(liste_tab_vitesse2D,dt):
    fig, ax = plt.subplots()
    normes=norme(liste_tab_vitesse2D[0])
    
    v_min,v_max= Vitesseetalon(normes,0.2)


    image1=vitesse_vectorielle_a_couleur(normes,v_min,v_max)
    img =ax.imshow(image1)

    def init():
        img.set_data(image1)
        return (img,)

    def update(frame):
        normes=norme(liste_tab_vitesse2D[frame])
        image_prime= vitesse_vectorielle_a_couleur(normes,v_min,v_max)
        img.set_data(image_prime)
        return (img,)
        
    N=len(liste_tab_vitesse2D)
    ani = FuncAnimation(fig, update, frames=[i for i in range(N)],interval = dt*1000,
                        init_func=init, blit=True) #anime l'écoulement
    plt.show()

def AnimateWithFonctions(tab,FuncForPicture,FuncForUpdate,N,dt):
    fig, ax = plt.subplots()
    
    image1=FuncForPicture(tab)
    v_min,v_max= np.min(image1)*0.8,np.max(image1)*1.2
    image1=vitesse_vectorielle_a_couleur(image1,v_min,v_max)
    img =ax.imshow(image1)

    def init():
        img.set_data(image1)
        return (img,)

    def update(frame):
        FuncForUpdate(tab)
        image_prime= FuncForPicture(tab)
        image_prime=vitesse_vectorielle_a_couleur(image_prime,v_min,v_max)
        img.set_data(image_prime)
        print(tab[100,100,4])
        return (img,)
        
    ani = FuncAnimation(fig, update, frames=[i for i in range(N)],interval = dt*1000,
                        init_func=init, blit=True) #anime l'écoulement
    plt.show()


def tourbillon(
    nb_frames=10000, 
    N=100, 
    amplitude_initiale=50, 
    temps_attenuation=1000
):
    """
    Génère l'évolution d'un tourbillon avec une structure de données spécifique.
    
    RENVOIE :
    Une liste. 
    Chaque élément de la liste [t] est un tableau NumPy 2D de shape (N, N).
    Chaque élément [i, j] de ce tableau 2D est un tuple (Vx, Vy).
    
    Structure de retour : List[ np.ndarray(shape=(N,N), dtype=object) ]
    """
    
    # 1. Créer la grille de coordonnées (constante)
    x_coords = np.linspace(-5, 5, N)
    y_coords = np.linspace(-5, 5, N)
    X, Y = np.meshgrid(x_coords, y_coords)
    
    # Initialiser la liste finale
    evolution_du_champ = []
    
    # 2. Boucle sur le temps (pour chaque frame)
    for t in range(nb_frames):
        
        # 3. Calculer les champs Vx et Vy (comme tableaux de nombres)
        amplitude = amplitude_initiale * np.exp(-t / temps_attenuation)
        Vx_array = -Y * amplitude
        Vy_array = X * amplitude
        
        # 4. Combiner Vx et Vy dans un seul tableau 3D (N, N, 2)
        # C'est une étape intermédiaire pratique
        champ_3d = np.dstack((Vx_array, Vy_array))
        
        '''# 5. Créer le tableau 2D (N, N) qui contiendra les tuples
        #    Il DOIT être de type 'object' pour stocker des objets Python (tuples)
        frame_array_tuples = np.empty((N, N), dtype=object)
        
        # 6. Remplir ce tableau 2D avec les tuples
        #    (C'est l'étape qui crée la structure demandée)
        #    .flat permet d'itérer sur toutes les cellules
        #    reshape(-1, 2) transforme le tableau 3D en une liste de paires [Vx, Vy]
        frame_array_tuples.flat = [tuple(v) for v in champ_3d.reshape(-1, 2)]
            
        # 7. Ajouter ce tableau 2D (rempli de tuples) à notre liste'''
        evolution_du_champ.append(champ_3d)
    return evolution_du_champ



