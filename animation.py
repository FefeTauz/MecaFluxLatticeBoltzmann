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