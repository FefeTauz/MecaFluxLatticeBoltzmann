import affichage.py
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
from matplotlib.colors import Normalize

def animate_pendulum(liste_tab_vitesse2D,dt):
    fig, ax = plt.subplots()


    

    def init():
        return plt.imshow(vitesse_vectorielle_a_couleur(liste_tab_vitesse2D[0]))
    

    def update(frame):
        return plt.imshow(vitesse_vectorielle_a_couleur(liste_tab_vitesse2D[frame]))

    N=len(liste_tab_vitesse2D)
    ani = FuncAnimation(fig, update, frames=[i for i in range(N)],interval = dt,
                        init_func=init, blit=True) #anime l'écoulement
    plt.show()
    ani.save("animation.gif", writer="pillow")


    def ecoulement_tourbillon(H=100, L=150, force=0.5):
    """Génère un champ de vitesse de type tourbillon centré."""
    
    # Créer les coordonnées centrées
    x_center, y_center = L / 2, H / 2
    X, Y = np.meshgrid(np.arange(L), np.arange(H))
    
    R_x = X - x_center
    R_y = Y - y_center
    
    # Calculer la distance radiale
    R = np.sqrt(R_x**2 + R_y**2)
    
    # Éviter la division par zéro au centre
    R[R == 0] = 1e-6
    
    # Vitesse tangentielle (irrotationnel : Vt ∝ 1/R)
    # Vx = -Vy * (R_y/R); Vy = Vx * (R_x/R)
    Vx = -force * R_y / (R**2)
    Vy = force * R_x / (R**2)
    
    # Limiter la vitesse près du centre pour la visualisation
    Vx = np.clip(Vx, -1.5, 1.5)
    Vy = np.clip(Vy, -1.5, 1.5)
    
    return np.stack((Vx, Vy), axis=-1)

# Exemple d'appel :
# tableau_tourbillon = ecoulement_tourbillon()