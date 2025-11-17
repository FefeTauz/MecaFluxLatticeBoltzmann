import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
from matplotlib.colors import Normalize

def vitesse_vectorielle_a_couleur(tableau_vitesses_2d, nom_colormap='jet', mode_couleur='RVB'):
    
    
    # Calcul de la Magnitude de la Vitesse ---
    # La magnitude de la vitesse V est donnée par la formule : V = sqrt(Vx² + Vy²)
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

        
        
        
        
        
        
        
# 1. Création d'un champ de vitesse vectorielle simulé (H, L, 2)
H, L = 50, 80
X, Y = np.meshgrid(np.linspace(0, 1, L), np.linspace(0, 1, H))

# Vx : Vitesse de base (constante) + un tourbillon (diminue au centre)
Vx = 0.5 + 0.5 * np.sin(Y * 3 * np.pi) * np.cos(X * np.pi) 

# Vy : Vitesse verticale (simule un déplacement du bas vers le haut)
Vy = 0.2 + 0.3 * np.cos(X * 2 * np.pi) 

# Combinaison des composantes en un tableau 3D (H, L, 2)
tableau_vitesses_2d = np.stack((Vx, Vy), axis=-1)



vitesse_vectorielle_a_couleur(tableau_vitesses_2d)