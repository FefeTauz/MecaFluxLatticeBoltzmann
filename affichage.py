import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
from matplotlib.colors import Normalize

def vitesse_vectorielle_a_couleur(tableau_vitesses_2d, nom_colormap='jet', mode_couleur='RVB'):
    
    
    # Calcul de la norme de la Vitesse ---
    # La norme de la vitesse V est donnée par la formule : V = sqrt(Vx² + Vy²)
    # tableau_vitesses_3d[:, :, 0] est la composante Vx
    # tableau_vitesses_3d[:, :, 1] est la composante Vy
    
    Vx = tableau_vitesses_2d[:, :, 0]
    Vy = tableau_vitesses_2d[:, :, 1]
    
    # Calculer la norme
    V_carre = Vx**2 + Vy**2
    magnitudes = np.sqrt(V_carre)
    
    # --- 2. Normalisation des Magnitudes ---
    v_min = np.min(magnitudes)
    v_max = np.max(magnitudes)
    
    if v_max == v_min:
        print("Avertissement : Toutes les vitesses sont identiques. Couleurs uniformes.")
        normalisation = np.full_like(magnitudes, 0.5) 
    else:
        # Échelle linéaire des magnitudes entre 0 et 1 (0 = lent, 1 = rapide)
        normalisation = (magnitudes - v_min) / (v_max - v_min)

    # Application de la Colormap ---
    colormap = cm.get_cmap(nom_colormap)
    couleurs_etalon = colormap(normalisation) 
    
    
    plt.figure(figsize=(10, 6))
    plt.title("Visualisation de la Magnitude de la Vitesse (Rouge = Rapide, Bleu = Lent)")
    
    # Afficher le tableau de couleurs
    plt.imshow(couleurs_etalon[:, :, :3]) 
    
    
        
    plt.axis('off')
    plt.show()


def densite_vectorielle_a_couleur(masse_volumique, nom_colormap='jet', mode_couleur='RVB'):
    
    
    # Calcul de la Magnitude de la Vitesse ---
    # La magnitude de la vitesse V est donnée par la formule : V = sqrt(Vx² + Vy²)
    # tableau_vitesses_3d[:, :, 0] est la composante Vx
    # tableau_vitesses_3d[:, :, 1] est la composante Vy
    
    
    # --- 2. Normalisation des Magnitudes ---
    ro_min = np.min(masse_volumique)
    ro_max = np.max(masse_volumique)
    
    if ro_max== ro_min:
        print("Avertissement : Toutes les vitesses sont identiques. Couleurs uniformes.")
        normalisation = np.full_like(masse_volumique, 0.5) 
    else:
        # Échelle linéaire des masses_volumiques entre 0 et 1 (0 = lent, 1 = rapide)
        normalisation = (masse_volumique - ro_min) / (ro_max - ro_min)

    # Application de la Colormap ---
    colormap = cm.get_cmap(nom_colormap)
    couleurs_etalon = colormap(normalisation) 
    
    
    plt.figure(figsize=(10, 6))
    plt.title("Visualisation de la masse volumique (Rouge = Rapide, Bleu = Lent)")
    
    # Afficher le tableau de couleurs
    plt.imshow(couleurs_etalon[:, :, :3]) 
    
    
        
    plt.axis('off')
    plt.show()


tableau_masse_volumique = [
    [999.992, 999.953, 999.883, 999.783, 999.655, 999.499, 999.316, 999.109, 998.876, 998.62, 998.341, 998.039, 997.716, 997.372, 997.007, 996.623, 996.219, 995.797, 995.357, 994.899],
    [999.953, 999.883, 999.783, 999.655, 999.499, 999.316, 999.109, 998.876, 998.62, 998.341, 998.039, 997.716, 997.372, 997.007, 996.623, 996.219, 995.797, 995.357, 994.899, 994.424],
    [999.883, 999.783, 999.655, 999.499, 999.316, 999.109, 998.876, 998.62, 998.341, 998.039, 997.716, 997.372, 997.007, 996.623, 996.219, 995.797, 995.357, 994.899, 994.424, 993.932],
    [999.783, 999.655, 999.499, 999.316, 999.109, 998.876, 998.62, 998.341, 998.039, 997.716, 997.372, 997.007, 996.623, 996.219, 995.797, 995.357, 994.899, 994.424, 993.932, 993.424],
    [999.655, 999.499, 999.316, 999.109, 998.876, 998.62, 998.341, 998.039, 997.716, 997.372, 997.007, 996.623, 996.219, 995.797, 995.357, 994.899, 994.424, 993.932, 993.424, 992.9],
    [999.499, 999.316, 999.109, 998.876, 998.62, 998.341, 998.039, 997.716, 997.372, 997.007, 996.623, 996.219, 995.797, 995.357, 994.899, 994.424, 993.932, 993.424, 992.9, 992.361],
    [999.316, 999.109, 998.876, 998.62, 998.341, 998.039, 997.716, 997.372, 997.007, 996.623, 996.219, 995.797, 995.357, 994.899, 994.424, 993.932, 993.424, 992.9, 992.361, 991.808],
    [999.109, 998.876, 998.62, 998.341, 998.039, 997.716, 997.372, 997.007, 996.623, 996.219, 995.797, 995.357, 994.899, 994.424, 993.932, 993.424, 992.9, 992.361, 991.808, 991.241],
    [998.876, 998.62, 998.341, 998.039, 997.716, 997.372, 997.007, 996.623, 996.219, 995.797, 995.357, 994.899, 994.424, 993.932, 993.424, 992.9, 992.361, 991.808, 991.241, 990.661],
    [998.62, 998.341, 998.039, 997.716, 997.372, 997.007, 996.623, 996.219, 995.797, 995.357, 994.899, 994.424, 993.932, 993.424, 992.9, 992.361, 991.808, 991.241, 990.661, 990.068],
    [998.341, 998.039, 997.716, 997.372, 997.007, 996.623, 996.219, 995.797, 995.357, 994.899, 994.424, 993.932, 993.424, 992.9, 992.361, 991.808, 991.241, 990.661, 990.068, 989.462],
    [998.039, 997.716, 997.372, 997.007, 996.623, 996.219, 995.797, 995.357, 994.899, 994.424, 993.932, 993.424, 992.9, 992.361, 991.808, 991.241, 990.661, 990.068, 989.462, 988.843],
    [997.716, 997.372, 997.007, 996.623, 996.219, 995.797, 995.357, 994.899, 994.424, 993.932, 993.424, 992.9, 992.361, 991.808, 991.241, 990.661, 990.068, 989.462, 988.843, 988.211],
    [997.372, 997.007, 996.623, 996.219, 995.797, 995.357, 994.899, 994.424, 993.932, 993.424, 992.9, 992.361, 991.808, 991.241, 990.661, 990.068, 989.462, 988.843, 988.211, 987.567],
    [997.007, 996.623, 996.219, 995.797, 995.357, 994.899, 994.424, 993.932, 993.424, 992.9, 992.361, 991.808, 991.241, 990.661, 990.068, 989.462, 988.843, 988.211, 987.567, 986.912],
    [996.623, 996.219, 995.797, 995.357, 994.899, 994.424, 993.932, 993.424, 992.9, 992.361, 991.808, 991.241, 990.661, 990.068, 989.462, 988.843, 988.211, 987.567, 986.912, 986.245],
    [996.219, 995.797, 995.357, 994.899, 994.424, 993.932, 993.424, 992.9, 992.361, 991.808, 991.241, 990.661, 990.068, 989.462, 988.843, 988.211, 987.567, 986.912, 986.245, 985.566],
    [995.797, 995.357, 994.899, 994.424, 993.932, 993.424, 992.9, 992.361, 991.808, 991.241, 990.661, 990.068, 989.462, 988.843, 988.211, 987.567, 986.912, 986.245, 985.566, 984.875],
    [995.357, 994.899, 994.424, 993.932, 993.424, 992.9, 992.361, 991.808, 991.241, 990.661, 990.068, 989.462, 988.843, 988.211, 987.567, 986.912, 986.245, 985.566, 984.875, 984.173],
    [994.899, 994.424, 993.932, 993.424, 992.9, 992.361, 991.808, 991.241, 990.661, 990.068, 989.462, 988.843, 988.211, 987.567, 986.912, 986.245, 985.566, 984.875, 984.173, 983.459]
]

densite_vectorielle_a_couleur(tableau_masse_volumique)        
        
        
        
        
        
        
'''# 1. Création d'un champ de vitesse vectorielle simulé (H, L, 2)
H, L = 50, 80
X, Y = np.meshgrid(np.linspace(0, 1, L), np.linspace(0, 1, H))

# Vx : Vitesse de base (constante) + un tourbillon (diminue au centre)
Vx = 0.5 + 0.5 * np.sin(Y * 3 * np.pi) * np.cos(X * np.pi) 

# Vy : Vitesse verticale (simule un déplacement du bas vers le haut)
Vy = 0.2 + 0.3 * np.cos(X * 2 * np.pi) 

# Combinaison des composantes en un tableau 3D (H, L, 2)
tableau_vitesses_2d = np.stack((Vx, Vy), axis=-1)



vitesse_vectorielle_a_couleur(tableau_vitesses_2d)'''

