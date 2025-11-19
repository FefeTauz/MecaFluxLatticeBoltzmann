import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
from matplotlib.colors import Normalize

def vitesse_vectorielle_a_couleur(tableau_vitesses_2d,v_min,v_max, nom_colormap='jet', mode_couleur='RVB'):
    
    '''Vx = tableau_vitesses_2d[:, :, 0] # tableau_vitesses_3d[:, :, 0] est la composante Vx
    Vy = tableau_vitesses_2d[:, :, 1] # tableau_vitesses_3d[:, :, 1] est la composante Vy

    # Calculer la norme de la vitesse
    V_carre = Vx**2 + Vy**2
    normes = np.sqrt(V_carre)'''
    normes=tableau_vitesses_2d
    
   
    if v_max == v_min:
        print("Avertissement : Toutes les vitesses sont identiques. Couleurs uniformes.")
        normalisation = np.full_like(normes, 0.5) 
    else:
        # Échelle linéaire des normes entre 0 et 1 (0 = lent, 1 = rapide)
        normalisation = (normes-v_min) / (v_max-v_min)

    # Application de la Colormap 
    colormap = cm.get_cmap(nom_colormap)
    couleurs_etalon = colormap(normalisation) 
    return couleurs_etalon[:, :, :3]
    

def affichage_vitesse_vectorielle(tableau_vitesses_2d, nom_colormap='jet', mode_couleur='RVB'):

    # Afficher le tableau de couleurs
    plt.figure(figsize=(10, 6))
    plt.title("Visualisation de la vitesse (Rouge = Rapide, Bleu = Lent)")
    plt.imshow(vitesse_vectorielle_a_couleur(tableau_vitesses_2d, nom_colormap, mode_couleur)) 
    plt.axis('off')
    plt.show()

def densite_vectorielle_a_couleur(masse_volumique, nom_colormap='jet', mode_couleur='RVB'):  

    # Normalisation des masses volumiques
    ro_min = np.min(masse_volumique)
    ro_max = np.max(masse_volumique)
    
    if ro_max== ro_min:
        print("Avertissement : Toutes les vitesses sont identiques. Couleurs uniformes.")
        normalisation = np.full_like(masse_volumique, 0.5) 
    else:
        # Échelle linéaire des masses_volumiques entre 0 et 1 (0 = lent, 1 = rapide)
        normalisation = (masse_volumique - ro_min) / (ro_max - ro_min)

    # Application de la Colormap 
    colormap = cm.get_cmap(nom_colormap)
    couleurs_etalon = colormap(normalisation) 
    return couleurs_etalon[:, :, :3]


def affichage_densite_vectorielle(masse_volumique, nom_colormap='jet', mode_couleur='RVB'):

    # Afficher le tableau de couleurs
    plt.figure(figsize=(10, 6))
    plt.title("Visualisation de la vitesse (Rouge = Rapide, Bleu = Lent)")
    plt.imshow(vitesse_vectorielle_a_couleur(masse_volumique, nom_colormap, mode_couleur)) 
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

def Vitesseetalon(tableau_vitesse_2d,p,nom_colormap='jet', mode_couleur='RVB'):
    Vx = tableau_vitesse_2d[:, :, 0] # tableau_vitesses_3d[:, :, 0] est la composante Vx
    Vy = tableau_vitesse_2d[:, :, 1] # tableau_vitesses_3d[:, :, 1] est la composante Vy

    # Calculer la norme de la vitesse
    V_carre = Vx**2 + Vy**2
    normes = np.sqrt(V_carre)
    
    # Normalisation des normes
    v_min = np.min(normes)*(1-p)
    v_max = np.max(normes)*(1+p)

    return v_min,v_max